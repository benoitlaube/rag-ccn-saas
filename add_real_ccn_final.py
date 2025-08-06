#!/usr/bin/env python3
"""
Script final pour ajouter la CCN 7012 au système
"""

import json
import sys
import re
from pathlib import Path

# Ajouter le répertoire parent au path pour importer les modules
sys.path.append(str(Path(__file__).parent))

from backend.utils.database import get_db
from backend.utils.simple_vector_db import get_vector_db

def clean_text(text: str) -> str:
    """Nettoie le texte"""
    if not text:
        return ""
    # Supprimer les balises HTML
    text = re.sub(r'<[^>]+>', '', text)
    # Supprimer les caractères de contrôle
    text = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]', '', text)
    # Normaliser les espaces
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def create_chunks_from_articles(articles: list, idcc: str, max_chunk_size: int = 1000) -> list:
    """Crée des chunks à partir des articles"""
    if not articles:
        return []
    
    chunks = []
    chunk_id = 0
    
    for i, article in enumerate(articles):
        content = article.get('content', '')
        if not content:
            continue
            
        # Nettoyer le contenu
        clean_content = clean_text(content)
        if not clean_content:
            continue
        
        # Diviser en paragraphes
        paragraphs = [p.strip() for p in clean_content.split('\n\n') if p.strip()]
        
        for j, paragraph in enumerate(paragraphs):
            if len(paragraph) > max_chunk_size:
                # Diviser les longs paragraphes
                sentences = re.split(r'[.!?]+', paragraph)
                current_chunk = ""
                
                for sentence in sentences:
                    if len(current_chunk + sentence) > max_chunk_size:
                        if current_chunk:
                            chunks.append({
                                "id": f"{idcc}_{chunk_id}",
                                "content": current_chunk.strip(),
                                "source": f"CCN_{idcc}",
                                "article": f"Article_{i+1}_{j+1}",
                                "chunk_type": "paragraph"
                            })
                            chunk_id += 1
                            current_chunk = sentence
                        else:
                            current_chunk = sentence
                    else:
                        current_chunk += sentence
                
                if current_chunk:
                    chunks.append({
                        "id": f"{idcc}_{chunk_id}",
                        "content": current_chunk.strip(),
                        "source": f"CCN_{idcc}",
                        "article": f"Article_{i+1}_{j+1}",
                        "chunk_type": "paragraph"
                    })
                    chunk_id += 1
            else:
                chunks.append({
                    "id": f"{idcc}_{chunk_id}",
                    "content": paragraph,
                    "source": f"CCN_{idcc}",
                    "article": f"Article_{i+1}_{j+1}",
                    "chunk_type": "paragraph"
                })
                chunk_id += 1
    
    return chunks

def add_real_ccn():
    """Ajoute la CCN 7012 au système"""
    try:
        print("🚀 Ajout de la CCN 7012 (centres équestres) au système...")
        
        # Charger le contenu de la CCN
        with open('ccn_7012_content.json', 'r', encoding='utf-8') as f:
            ccn_content = json.load(f)
        
        print(f"✅ Contenu chargé: {len(str(ccn_content))} caractères")
        
        # Extraire les informations
        title = ccn_content.get('title', 'Convention Collective Centres Équestres')
        idcc = "7012"
        articles = ccn_content.get('articles', [])
        
        if not articles:
            print("❌ Aucun article trouvé dans la CCN")
            return False
        
        print(f"✅ {len(articles)} articles trouvés")
        
        # Créer les chunks
        print("📝 Création des chunks...")
        chunks = create_chunks_from_articles(articles, idcc)
        print(f"✅ {len(chunks)} chunks créés")
        
        if not chunks:
            print("❌ Aucun chunk créé")
            return False
        
        # Ajouter à la base de données
        print("💾 Ajout à la base de données...")
        db = get_db()
        ccn_data = {
            "idcc": idcc,
            "title": title,
            "description": "Convention collective nationale des centres équestres",
            "status": "active"
        }
        ccn = db.create_ccn(ccn_data)
        print(f"✅ CCN ajoutée: {ccn['title']}")
        
        # Ajouter à la base vectorielle
        print("🔍 Ajout à la base vectorielle...")
        vector_db = get_vector_db()
        if vector_db.add_chunks(f"ccn_{idcc}", chunks):
            print("✅ Chunks ajoutés à la base vectorielle")
        else:
            print("❌ Erreur lors de l'ajout des chunks")
        
        print("🎉 CCN 7012 ajoutée avec succès !")
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de l'ajout de la CCN: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    add_real_ccn()
