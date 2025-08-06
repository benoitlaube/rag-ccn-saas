#!/usr/bin/env python3
"""
Script pour rechercher des CCN via l'API Légifrance
"""

import asyncio
import sys
from pathlib import Path

# Ajouter le répertoire parent au path pour importer les modules
sys.path.append(str(Path(__file__).parent))

from backend.utils.legifrance import legifrance_client

async def search_ccn():
    """Recherche des CCN"""
    try:
        print("🔍 Recherche de CCN avec différents critères...")
        
        # Test 1: Recherche générale
        print("\n1. Recherche générale 'convention':")
        result1 = await legifrance_client.search_ccn("convention", page_size=5)
        print(f"Résultats: {len(result1.get('results', []))}")
        
        # Test 2: Recherche par IDCC spécifique
        print("\n2. Recherche par IDCC 7012 (centres équestres):")
        result2 = await legifrance_client.list_conventions(idcc="7012")
        print(f"Résultats: {len(result2.get('conventions', []))}")
        
        # Test 3: Recherche par titre
        print("\n3. Recherche par titre 'numérique':")
        result3 = await legifrance_client.list_conventions(titre="numérique")
        print(f"Résultats: {len(result3.get('conventions', []))}")
        
        return result1, result2, result3
        
    except Exception as e:
        print(f"❌ Erreur lors de la recherche: {e}")
        return None, None, None

if __name__ == "__main__":
    asyncio.run(search_ccn())
