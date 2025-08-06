#!/usr/bin/env python3
"""
Script d'initialisation simplifié du système RAG CCN
"""

import sys
import os
import json
import shutil
from pathlib import Path

# Ajouter le répertoire parent au path pour importer les modules
sys.path.append(str(Path(__file__).parent))

from backend.utils.database import get_db
from backend.utils.simple_vector_db import get_vector_db

def clean_system():
    """Nettoie le système en supprimant toutes les données existantes"""
    print("🧹 Nettoyage du système...")
    
    # Supprimer les bases de données
    if os.path.exists("data/database.json"):
        os.remove("data/database.json")
        print("✅ Base de données supprimée")
    
    if os.path.exists("data/vector_db"):
        shutil.rmtree("data/vector_db")
        print("✅ Base vectorielle supprimée")
    
    # Recréer les dossiers
    os.makedirs("data/vector_db/collections", exist_ok=True)
    os.makedirs("data/vector_db/embeddings", exist_ok=True)
    print("✅ Dossiers recréés")

def init_example_ccn():
    """Initialise le système avec l'exemple de CCN"""
    try:
        print("🚀 Initialisation du système avec l'exemple de CCN...")
        
        # Initialiser les bases de données
        db = get_db()
        vector_db = get_vector_db()
        
        # Créer l'entrée CCN dans la base de données
        ccn_data = {
            "idcc": "0015",
            "title": "Convention Collective Nationale des Services Numériques",
            "description": "Convention collective nationale des services numériques et de conseil en technologies",
            "status": "active",
            "created_at": "2024-01-01T00:00:00Z"
        }
        
        print("📝 Création de l'entrée CCN dans la base de données...")
        db.create_ccn(ccn_data)
        print("✅ CCN créée:", ccn_data["title"])
        
        # Charger les chunks d'exemple
        chunks_file = "data/ccn_example/chunks.jsonl"
        if os.path.exists(chunks_file):
            print(f"📖 Chargement des chunks depuis {chunks_file}...")
            chunks = []
            
            with open(chunks_file, 'r', encoding='utf-8') as f:
                for line in f:
                    if line.strip():
                        chunk = json.loads(line)
                        chunks.append(chunk)
            
            print(f"✅ {len(chunks)} chunks chargés")
            
            # Créer la collection vectorielle
            collection_name = f"ccn_{ccn_data['idcc']}"
            print(f"🔍 Création de la collection vectorielle '{collection_name}'...")
            vector_db.create_collection(collection_name)
            
            # Ajouter les chunks à la base vectorielle
            print(f"🔍 Ajout de {len(chunks)} chunks à la base vectorielle...")
            success = vector_db.add_chunks(collection_name, chunks)
            
            if success:
                print("✅ Chunks ajoutés avec succès")
            else:
                print("❌ Erreur lors de l'ajout des chunks")
                return False
        else:
            print(f"❌ Fichier de chunks non trouvé: {chunks_file}")
            return False
        
        # Créer un utilisateur de test
        print("👤 Création de l'utilisateur de test...")
        user_data = {
            "email": "test@example.com",
            "password": "password123",
            "name": "Utilisateur Test",
            "subscriptions": [ccn_data["idcc"]]
        }
        
        db.create_user(user_data)
        print("✅ Utilisateur de test créé: test@example.com / password123")
        
        print("\n🎉 Initialisation terminée avec succès!")
        print("📋 Résumé:")
        print(f"   - CCN: {ccn_data['title']} (IDCC: {ccn_data['idcc']})")
        print(f"   - Chunks: {len(chunks)} articles")
        print(f"   - Utilisateur: test@example.com")
        print(f"   - Collection vectorielle: {collection_name}")
        
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de l'initialisation: {str(e)}")
        return False

def main():
    """Fonction principale"""
    print("🎯 Initialisation du système RAG CCN")
    print("=" * 50)
    
    # Nettoyer le système
    clean_system()
    
    # Initialiser avec l'exemple
    success = init_example_ccn()
    
    if success:
        print("\n🚀 Le système est prêt!")
        print("💡 Vous pouvez maintenant:")
        print("   - Lancer le backend: python3 start_backend.py")
        print("   - Lancer le frontend: python3 start_frontend.py")
        print("   - Tester le chat RAG avec l'utilisateur test@example.com")
    else:
        print("\n❌ Échec de l'initialisation")

if __name__ == "__main__":
    main()
