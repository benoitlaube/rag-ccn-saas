#!/usr/bin/env python3
"""
Script pour traiter et chunker les conventions collectives téléchargées
"""

import argparse
import json
import sys
import os
from pathlib import Path
from typing import List, Dict, Any
import re

# Ajouter le répertoire parent au path pour importer les modules
sys.path.append(str(Path(__file__).parent.parent))

def clean_text(text: str) -> str:
    """Nettoie le texte en supprimant les caractères indésirables"""
    # Supprimer les caractères de contrôle
    text = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]', '', text)
    
    # Normaliser les espaces
    text = re.sub(r'\s+', ' ', text)
    
    # Supprimer les lignes vides multiples
    text = re.sub(r'\n\s*\n', '\n\n', text)
    
    return text.strip()

def extract_articles_from_json(data: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Extrait les articles d'une structure JSON de CCN"""
    articles = []
    
    if isinstance(data, dict):
        # Chercher les articles dans la structure
        if "articles" in data:
            articles.extend(data["articles"])
        elif "article" in data:
            articles.append(data["article"])
        else:
            # Parcourir récursivement
            for key, value in data.items():
                if key.lower() in ["articles", "article", "sections", "section"]:
                    if isinstance(value, list):
                        articles.extend(value)
                    else:
                        articles.append(value)
                elif isinstance(value, (dict, list)):
                    articles.extend(extract_articles_from_json(value))
    
    elif isinstance(data, list):
        for item in data:
            articles.extend(extract_articles_from_json(item))
    
    return articles

def chunk_article(article: Dict[str, Any], max_chunk_size: int = 1000) -> List[Dict[str, Any]]:
    """Découpe un article en chunks"""
    chunks = []
    
    # Extraire le contenu de l'article
    content = ""
    article_id = ""
    article_title = ""
    
    if isinstance(article, dict):
        article_id = str(article.get("id", article.get("numero", "")))
        article_title = str(article.get("titre", article.get("title", "")))
        content = str(article.get("contenu", article.get("content", article.get("texte", ""))))
    else:
        content = str(article)
    
    # Nettoyer le contenu
    content = clean_text(content)
    
    if not content:
        return chunks
    
    # Découper en paragraphes
    paragraphs = re.split(r'\n\s*\n', content)
    
    current_chunk = ""
    chunk_index = 0
    
    for paragraph in paragraphs:
        paragraph = paragraph.strip()
        if not paragraph:
            continue
        
        # Si l'ajout de ce paragraphe dépasserait la taille limite
        if len(current_chunk) + len(paragraph) > max_chunk_size and current_chunk:
            # Sauvegarder le chunk actuel
            chunks.append({
                "id": f"{article_id}_{chunk_index}",
                "article_id": article_id,
                "article_title": article_title,
                "content": current_chunk.strip(),
                "chunk_index": chunk_index,
                "total_chunks": 0,  # Sera mis à jour après
                "metadata": {
                    "type": "article_chunk",
                    "source": "legifrance"
                }
            })
            chunk_index += 1
            current_chunk = paragraph
        else:
            # Ajouter le paragraphe au chunk actuel
            if current_chunk:
                current_chunk += "\n\n" + paragraph
            else:
                current_chunk = paragraph
    
    # Ajouter le dernier chunk s'il y en a un
    if current_chunk:
        chunks.append({
            "id": f"{article_id}_{chunk_index}",
            "article_id": article_id,
            "article_title": article_title,
            "content": current_chunk.strip(),
            "chunk_index": chunk_index,
            "total_chunks": 0,  # Sera mis à jour après
            "metadata": {
                "type": "article_chunk",
                "source": "legifrance"
            }
        })
    
    # Mettre à jour le nombre total de chunks
    for chunk in chunks:
        chunk["total_chunks"] = len(chunks)
    
    return chunks

def process_ccn(idcc: str, input_dir: str = "./data", output_dir: str = "./data") -> bool:
    """Traite une convention collective"""
    try:
        # Chemins des fichiers
        ccn_dir = Path(input_dir) / f"ccn_{idcc}"
        raw_file = ccn_dir / f"{idcc}_raw.json"
        output_file = Path(output_dir) / f"ccn_{idcc}" / "chunks.jsonl"
        
        # Créer le dossier de sortie
        output_file.parent.mkdir(parents=True, exist_ok=True)
        
        # Vérifier que le fichier brut existe
        if not raw_file.exists():
            print(f"❌ Fichier brut non trouvé: {raw_file}")
            return False
        
        print(f"📖 Lecture du fichier brut: {raw_file}")
        
        # Lire le fichier JSON
        with open(raw_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Extraire les articles
        print("🔍 Extraction des articles...")
        articles = extract_articles_from_json(data)
        
        if not articles:
            print("⚠️ Aucun article trouvé dans la structure JSON")
            # Essayer de traiter le contenu comme un seul article
            articles = [{"contenu": json.dumps(data, ensure_ascii=False)}]
        
        print(f"📋 {len(articles)} articles trouvés")
        
        # Traiter chaque article
        all_chunks = []
        for i, article in enumerate(articles):
            print(f"🔧 Traitement de l'article {i+1}/{len(articles)}...")
            chunks = chunk_article(article)
            all_chunks.extend(chunks)
            print(f"   → {len(chunks)} chunks créés")
        
        # Sauvegarder les chunks au format JSONL
        print(f"💾 Sauvegarde de {len(all_chunks)} chunks dans {output_file}")
        with open(output_file, 'w', encoding='utf-8') as f:
            for chunk in all_chunks:
                f.write(json.dumps(chunk, ensure_ascii=False) + '\n')
        
        print(f"✅ CCN {idcc} traitée avec succès")
        print(f"   📊 Statistiques:")
        print(f"   - Articles traités: {len(articles)}")
        print(f"   - Chunks créés: {len(all_chunks)}")
        print(f"   - Fichier de sortie: {output_file}")
        
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors du traitement de la CCN {idcc}: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description="Traiter et chunker les conventions collectives")
    parser.add_argument("--idcc", required=True, help="IDCC de la convention collective à traiter")
    parser.add_argument("--input", default="./data", help="Dossier d'entrée contenant les fichiers bruts")
    parser.add_argument("--output", default="./data", help="Dossier de sortie pour les chunks")
    parser.add_argument("--chunk-size", type=int, default=1000, help="Taille maximale des chunks")
    
    args = parser.parse_args()
    
    success = process_ccn(args.idcc, args.input, args.output)
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main() 