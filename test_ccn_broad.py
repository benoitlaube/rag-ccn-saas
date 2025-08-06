#!/usr/bin/env python3
"""
Script pour une recherche large de CCN
"""

import asyncio
import sys
from pathlib import Path

# Ajouter le répertoire parent au path pour importer les modules
sys.path.append(str(Path(__file__).parent))

from backend.utils.legifrance import legifrance_client

async def broad_search():
    """Recherche large de CCN"""
    try:
        print("🔍 Recherche large de CCN...")
        
        # Test sans filtres
        result = await legifrance_client.list_conventions(page_size=20)
        print(f"Résultats totaux: {result.get('totalCount', 0)}")
        print(f"Résultats dans cette page: {len(result.get('conventions', []))}")
        
        conventions = result.get('conventions', [])
        if conventions:
            print("\n�� CCN trouvées:")
            for i, conv in enumerate(conventions[:10], 1):
                print(f"{i}. {conv.get('titre', 'N/A')} (IDCC: {conv.get('idcc', 'N/A')})")
        else:
            print("❌ Aucune CCN trouvée")
            
        return result
        
    except Exception as e:
        print(f"❌ Erreur lors de la recherche: {e}")
        return None

if __name__ == "__main__":
    asyncio.run(broad_search())
