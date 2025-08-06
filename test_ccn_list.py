#!/usr/bin/env python3
"""
Script pour lister les CCN disponibles via l'API Légifrance
"""

import asyncio
import sys
from pathlib import Path

# Ajouter le répertoire parent au path pour importer les modules
sys.path.append(str(Path(__file__).parent))

from backend.utils.legifrance import legifrance_client

async def list_ccn():
    """Liste les CCN disponibles"""
    try:
        print("🔍 Recherche des CCN disponibles...")
        result = await legifrance_client.list_conventions(page_size=10)
        
        conventions = result.get('conventions', [])
        print(f"✅ {len(conventions)} CCN trouvées :\n")
        
        for i, convention in enumerate(conventions, 1):
            titre = convention.get('titre', 'N/A')
            idcc = convention.get('idcc', 'N/A')
            print(f"{i}. {titre}")
            print(f"   IDCC: {idcc}")
            print()
        
        return conventions
        
    except Exception as e:
        print(f"❌ Erreur lors de la recherche des CCN: {e}")
        return []

if __name__ == "__main__":
    asyncio.run(list_ccn())
