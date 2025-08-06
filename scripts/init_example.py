#!/usr/bin/env python3
"""
Script pour initialiser le système avec l'exemple de CCN
"""

import sys
import os
from pathlib import Path

# Ajouter le répertoire parent au path pour importer les modules
sys.path.append(str(Path(__file__).parent.parent))

from backend.utils.database import get_db
from backend.utils.simple_vector_db import get_vector_db
from scripts.vectorize_ccn import load_chunks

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
            "sector": "Services informatiques et conseil en technologies",
            "is_active": True
        }
        
        print("📝 Création de l'entrée CCN dans la base de données...")
        ccn = db.create_ccn(ccn_data)
        print(f"✅ CCN créée: {ccn['title']}")
        
        # Charger les chunks d'exemple
        chunks_file = Path("data/ccn_example/chunks.jsonl")
        print(f"📖 Chargement des chunks depuis {chunks_file}...")
        chunks = load_chunks(chunks_file)
        
        if not chunks:
            print("❌ Aucun chunk trouvé dans le fichier d'exemple")
            return False
        
        # Ajouter les chunks à la base vectorielle
        print(f"🔍 Ajout de {len(chunks)} chunks à la base vectorielle...")
        vector_db.add_chunks("0015", chunks)
        
        # Mettre à jour les statistiques
        stats = vector_db.get_collection_stats("0015")
        db.update_user(ccn["id"], {
            "chunk_count": stats["chunk_count"],
            "article_count": len(set(chunk["article_id"] for chunk in chunks))
        })
        
        print("✅ Système initialisé avec succès !")
        print(f"   📊 Statistiques:")
        print(f"   - CCN: {ccn['title']}")
        print(f"   - Chunks: {len(chunks)}")
        print(f"   - Articles: {len(set(chunk['article_id'] for chunk in chunks))}")
        
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de l'initialisation: {e}")
        return False

def create_test_user():
    """Crée un utilisateur de test"""
    try:
        from backend.utils.auth import get_password_hash
        
        db = get_db()
        
        # Vérifier si l'utilisateur de test existe déjà
        test_user = db.get_user_by_email("test@example.com")
        if test_user:
            print("👤 Utilisateur de test déjà existant")
            return test_user
        
        # Créer l'utilisateur de test
        user_data = {
            "email": "test@example.com",
            "first_name": "Test",
            "last_name": "User",
            "company": "Entreprise Test",
            "hashed_password": get_password_hash("password123"),
            "subscribed_ccns": ["0015"]  # Abonné à l'exemple CCN
        }
        
        print("👤 Création de l'utilisateur de test...")
        user = db.create_user(user_data)
        
        print("✅ Utilisateur de test créé")
        print(f"   📧 Email: {user['email']}")
        print(f"   🔑 Mot de passe: password123")
        print(f"   📋 CCN abonnées: {user['subscribed_ccns']}")
        
        return user
        
    except Exception as e:
        print(f"❌ Erreur lors de la création de l'utilisateur de test: {e}")
        return None

def main():
    """Fonction principale"""
    print("🎯 Initialisation du système RAG CCN")
    print("=" * 50)
    
    # Initialiser l'exemple CCN
    if not init_example_ccn():
        print("❌ Échec de l'initialisation de l'exemple CCN")
        sys.exit(1)
    
    print()
    
    # Créer l'utilisateur de test
    user = create_test_user()
    
    print()
    print("🎉 Initialisation terminée !")
    print("=" * 50)
    print("📋 Prochaines étapes:")
    print("1. Configurer les variables d'environnement dans .env")
    print("2. Lancer le backend: python start_backend.py")
    print("3. Lancer le frontend: python start_frontend.py")
    print("4. Tester l'API avec l'utilisateur de test")
    print("   - Email: test@example.com")
    print("   - Mot de passe: password123")
    print()
    print("🔗 URLs utiles:")
    print("   - API Docs: http://localhost:8000/docs")
    print("   - Health Check: http://localhost:8000/health")
    print("   - Frontend: http://localhost:3000")

if __name__ == "__main__":
    main() 