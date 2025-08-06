#!/usr/bin/env python3
"""
Script pour vectoriser les chunks de conventions collectives et les ajouter à la base vectorielle
"""

import argparse
import json
import sys
import os
from pathlib import Path

# Ajouter le répertoire parent au path pour importer les modules
sys.path.append(str(Path(__file__).parent.parent))

from backend.utils.simple_vector_db import get_vector_db
from backend.utils.database import get_db

def load_chunks(chunks_file: Path) -> list:
    """Charge les chunks depuis un fichier JSONL"""
    chunks = []
    
    if not chunks_file.exists():
        print(f"❌ Fichier de chunks non trouvé: {chunks_file}")
        return chunks
    
    print(f"📖 Chargement des chunks depuis {chunks_file}")
    
    with open(chunks_file, 'r', encoding='utf-8') as f:
        for line_num, line in enumerate(f, 1):
            try:
                chunk = json.loads(line.strip())
                chunks.append(chunk)
            except json.JSONDecodeError as e:
                print(f"⚠️ Erreur JSON ligne {line_num}: {e}")
                continue
    
    print(f"✅ {len(chunks)} chunks chargés")
    return chunks

def vectorize_ccn(idcc: str, chunks_file: str = None, data_dir: str = "./data") -> bool:
    """Vectorise une convention collective"""
    try:
        # Initialiser la base vectorielle
        vector_db = get_vector_db()
        
        # Déterminer le fichier de chunks
        if chunks_file:
            chunks_path = Path(chunks_file)
        else:
            chunks_path = Path(data_dir) / f"ccn_{idcc}" / "chunks.jsonl"
        
        # Charger les chunks
        chunks = load_chunks(chunks_path)
        
        if not chunks:
            print(f"❌ Aucun chunk trouvé pour la CCN {idcc}")
            return False
        
        # Vérifier que la CCN existe dans la base de données
        db = get_db()
        ccn = db.get_ccn_by_idcc(idcc)
        
        if not ccn:
            print(f"⚠️ CCN {idcc} non trouvée dans la base de données")
            print("   Création automatique de l'entrée CCN...")
            
            # Créer une entrée CCN basique
            ccn_data = {
                "idcc": idcc,
                "title": f"Convention Collective {idcc}",
                "description": f"Convention collective avec l'IDCC {idcc}",
                "sector": "Non spécifié",
                "is_active": True
            }
            
            try:
                ccn = db.create_ccn(ccn_data)
                print(f"✅ Entrée CCN créée: {ccn['title']}")
            except Exception as e:
                print(f"❌ Erreur lors de la création de l'entrée CCN: {e}")
                return False
        
        # Ajouter les chunks à la base vectorielle
        print(f"🔍 Ajout de {len(chunks)} chunks à la base vectorielle...")
        vector_db.add_chunks(idcc, chunks)
        
        # Mettre à jour les statistiques dans la base de données
        stats = vector_db.get_collection_stats(idcc)
        db.update_user(ccn["id"], {
            "chunk_count": stats["chunk_count"],
            "article_count": len(set(chunk["article_id"] for chunk in chunks))
        })
        
        print(f"✅ CCN {idcc} vectorisée avec succès")
        print(f"   📊 Statistiques:")
        print(f"   - Chunks vectorisés: {len(chunks)}")
        print(f"   - Articles uniques: {len(set(chunk['article_id'] for chunk in chunks))}")
        print(f"   - Collection: {stats['collection_name']}")
        
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de la vectorisation de la CCN {idcc}: {e}")
        return False

def list_vectorized_ccn():
    """Liste les CCN vectorisées"""
    try:
        vector_db = get_vector_db()
        collections = vector_db.list_collections()
        
        print("📋 CCN vectorisées:")
        if not collections:
            print("   Aucune CCN vectorisée")
        else:
            for i, idcc in enumerate(collections, 1):
                stats = vector_db.get_collection_stats(idcc)
                print(f"   {i}. {idcc} - {stats['chunk_count']} chunks")
        
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de la liste des CCN: {e}")
        return False

def remove_ccn_from_vector_db(idcc: str) -> bool:
    """Supprime une CCN de la base vectorielle"""
    try:
        vector_db = get_vector_db()
        
        print(f"🗑️ Suppression de la CCN {idcc} de la base vectorielle...")
        vector_db.delete_ccn(idcc)
        
        print(f"✅ CCN {idcc} supprimée de la base vectorielle")
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de la suppression de la CCN {idcc}: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description="Vectoriser les conventions collectives")
    parser.add_argument("--idcc", help="IDCC de la convention collective à vectoriser")
    parser.add_argument("--chunks-file", help="Fichier de chunks JSONL (optionnel)")
    parser.add_argument("--data-dir", default="./data", help="Dossier de données")
    parser.add_argument("--list", action="store_true", help="Lister les CCN vectorisées")
    parser.add_argument("--remove", help="Supprimer une CCN de la base vectorielle")
    
    args = parser.parse_args()
    
    if args.list:
        # Lister les CCN vectorisées
        success = list_vectorized_ccn()
        sys.exit(0 if success else 1)
    
    elif args.remove:
        # Supprimer une CCN
        success = remove_ccn_from_vector_db(args.remove)
        sys.exit(0 if success else 1)
    
    elif args.idcc:
        # Vectoriser une CCN
        success = vectorize_ccn(args.idcc, args.chunks_file, args.data_dir)
        sys.exit(0 if success else 1)
    
    else:
        print("❌ Veuillez spécifier --idcc, --list ou --remove")
        parser.print_help()
        sys.exit(1)

if __name__ == "__main__":
    main() 