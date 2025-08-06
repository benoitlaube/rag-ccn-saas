#!/usr/bin/env python3
"""
Script pour ajouter une vraie CCN au système
"""

import json
import sys
from pathlib import Path

# Ajouter le répertoire parent au path pour importer les modules
sys.path.append(str(Path(__file__).parent))

from backend.utils.database import get_db
from backend.utils.simple_vector_db import get_vector_db
from scripts.process_ccn import process_ccn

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
        
        # Traiter le contenu
        print("📝 Traitement du contenu...")
        chunks = process_ccn_content(ccn_content.get('text', ''), idcc)
        print(f"✅ {len(chunks)} chunks créés")
        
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
        return False

if __name__ == "__main__":
    add_real_ccn()
