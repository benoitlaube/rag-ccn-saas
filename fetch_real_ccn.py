#!/usr/bin/env python3
"""
Script pour récupérer les vraies CCN importantes
"""

import asyncio
import sys
import json
from pathlib import Path

# Ajouter le répertoire parent au path pour importer les modules
sys.path.append(str(Path(__file__).parent))

from backend.utils.legifrance import legifrance_client

# Vrais IDCC des CCN importantes
REAL_CCN = {
    "travaux_publics": ["7001"],      # Travaux publics
    "metallurgie": ["6501"],          # Métallurgie
    "fehap_51": ["0051"],             # FEHAP 51
    "fehap_66": ["0066"]              # FEHAP 66
}

async def search_real_ccn():
    """Recherche des vraies CCN"""
    try:
        print("🔍 Recherche des vraies CCN importantes...")
        
        all_results = {}
        
        # Test avec des IDCC plus courants
        test_idccs = ["7001", "6501", "0051", "0066", "7000", "6500", "0050", "0065"]
        
        for idcc in test_idccs:
            try:
                print(f"\n🔍 Test IDCC {idcc}:")
                result = await legifrance_client.list_conventions(idcc=idcc)
                conventions = result.get('conventions', [])
                if conventions:
                    print(f"  ✅ Trouvé: {conventions[0].get('titre', 'N/A')}")
                    all_results[idcc] = conventions[0]
                else:
                    print(f"  ❌ Non trouvé")
            except Exception as e:
                print(f"  ❌ Erreur: {e}")
        
        return all_results
        
    except Exception as e:
        print(f"❌ Erreur lors de la recherche: {e}")
        return {}

async def search_by_keywords():
    """Recherche par mots-clés"""
    try:
        print("\n🔍 Recherche par mots-clés...")
        
        keywords = ["travaux publics", "métallurgie", "fehap", "hôpital", "clinique"]
        
        for keyword in keywords:
            try:
                print(f"\n🔍 Recherche '{keyword}':")
                result = await legifrance_client.list_conventions(titre=keyword)
                conventions = result.get('conventions', [])
                if conventions:
                    print(f"  ✅ {len(conventions)} résultats trouvés")
                    for i, conv in enumerate(conventions[:3], 1):
                        print(f"    {i}. {conv.get('titre', 'N/A')} (IDCC: {conv.get('idcc', 'N/A')})")
                else:
                    print(f"  ❌ Aucun résultat")
            except Exception as e:
                print(f"  ❌ Erreur: {e}")
        
    except Exception as e:
        print(f"❌ Erreur lors de la recherche par mots-clés: {e}")

if __name__ == "__main__":
    print("🚀 Recherche des CCN importantes...")
    asyncio.run(search_real_ccn())
    asyncio.run(search_by_keywords())
