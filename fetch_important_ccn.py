#!/usr/bin/env python3
"""
Script pour récupérer les CCN importantes
"""

import asyncio
import sys
import json
from pathlib import Path

# Ajouter le répertoire parent au path pour importer les modules
sys.path.append(str(Path(__file__).parent))

from backend.utils.legifrance import legifrance_client

# IDCC des CCN importantes
IMPORTANT_CCN = {
    "travaux_publics": ["7001", "7002", "7003"],  # Travaux publics
    "metallurgie": ["6501", "6502", "6503"],      # Métallurgie
    "fehap": ["0051", "0066"]                     # FEHAP 51 et 66
}

async def search_ccn_by_keywords():
    """Recherche des CCN par mots-clés"""
    try:
        print("🔍 Recherche des CCN importantes...")
        
        # Recherche Travaux Publics
        print("\n1. Recherche Travaux Publics:")
        result_tp = await legifrance_client.list_conventions(titre="travaux publics")
        print(f"Résultats: {len(result_tp.get('conventions', []))}")
        
        # Recherche Métallurgie
        print("\n2. Recherche Métallurgie:")
        result_met = await legifrance_client.list_conventions(titre="métallurgie")
        print(f"Résultats: {len(result_met.get('conventions', []))}")
        
        # Recherche FEHAP
        print("\n3. Recherche FEHAP:")
        result_fehap = await legifrance_client.list_conventions(titre="fehap")
        print(f"Résultats: {len(result_fehap.get('conventions', []))}")
        
        return result_tp, result_met, result_fehap
        
    except Exception as e:
        print(f"❌ Erreur lors de la recherche: {e}")
        return None, None, None

async def search_by_idcc():
    """Recherche par IDCC spécifiques"""
    try:
        print("\n🔍 Recherche par IDCC spécifiques...")
        
        all_results = {}
        
        for category, idcc_list in IMPORTANT_CCN.items():
            print(f"\n{category.upper()}:")
            for idcc in idcc_list:
                try:
                    result = await legifrance_client.list_conventions(idcc=idcc)
                    conventions = result.get('conventions', [])
                    if conventions:
                        print(f"  ✅ IDCC {idcc}: {conventions[0].get('titre', 'N/A')}")
                        all_results[f"{category}_{idcc}"] = conventions[0]
                    else:
                        print(f"  ❌ IDCC {idcc}: Non trouvé")
                except Exception as e:
                    print(f"  ❌ IDCC {idcc}: Erreur - {e}")
        
        return all_results
        
    except Exception as e:
        print(f"❌ Erreur lors de la recherche par IDCC: {e}")
        return {}

if __name__ == "__main__":
    print("🚀 Recherche des CCN importantes...")
    asyncio.run(search_by_idcc())
