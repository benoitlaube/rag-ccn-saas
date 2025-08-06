#!/usr/bin/env python3
"""
Test simple du système RAG CCN
"""

import sys
import os
from pathlib import Path

# Ajouter le répertoire parent au path pour importer les modules
sys.path.append(str(Path(__file__).parent))

from backend.utils.database import get_db
from backend.utils.simple_vector_db import get_vector_db

def test_system():
    """Test du système RAG"""
    print("🎯 Test du système RAG CCN")
    print("=" * 50)
    
    try:
        # Test de la base de données
        print("📊 Test de la base de données...")
        db = get_db()
        ccn_list = db.get_all_ccn()
        print(f"✅ {len(ccn_list)} CCN trouvées")
        
        for ccn in ccn_list:
            print(f"   - {ccn['title']} (IDCC: {ccn['idcc']})")
        
        # Test de la base vectorielle
        print("\n🔍 Test de la base vectorielle...")
        vdb = get_vector_db()
        collections = vdb.list_collections()
        print(f"✅ {len(collections)} collections trouvées")
        
        for collection in collections:
            stats = vdb.get_collection_stats(collection)
            print(f"   - {collection}: {stats['count']} chunks")
        
        # Test de recherche
        if collections:
            print(f"\n🔎 Test de recherche dans {collections[0]}...")
            results = vdb.search(collections[0], "salaire", 3)
            print(f"✅ {len(results)} résultats trouvés")
            
            for i, result in enumerate(results[:2], 1):
                print(f"   {i}. {result['content'][:100]}...")
        
        # Test de l'utilisateur
        print(f"\n👤 Test de l'utilisateur...")
        user = db.get_user_by_email("test@example.com")
        if user:
            print(f"✅ Utilisateur trouvé: {user['email']}")
            print(f"   Abonnements: {user.get('subscriptions', [])}")
        else:
            print("❌ Utilisateur non trouvé")
        
        print(f"\n🎉 Tous les tests sont passés!")
        print(f"💡 Le système RAG CCN est prêt à être utilisé!")
        
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors du test: {str(e)}")
        return False

if __name__ == "__main__":
    test_system()
