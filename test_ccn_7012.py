#!/usr/bin/env python3
"""
Script pour récupérer la CCN 7012 (centres équestres)
"""

import asyncio
import sys
import json
from pathlib import Path

# Ajouter le répertoire parent au path pour importer les modules
sys.path.append(str(Path(__file__).parent))

from backend.utils.legifrance import legifrance_client

async def get_ccn_7012():
    """Récupère la CCN 7012"""
    try:
        print("🔍 Récupération de la CCN 7012 (centres équestres)...")
        
        # Recherche par IDCC
        result = await legifrance_client.list_conventions(idcc="7012")
        print(f"Résultats trouvés: {len(result.get('conventions', []))}")
        
        if result.get('conventions'):
            convention = result['conventions'][0]
            print(f"✅ CCN trouvée: {convention.get('titre', 'N/A')}")
            print(f"   IDCC: {convention.get('idcc', 'N/A')}")
            print(f"   ID: {convention.get('id', 'N/A')}")
            
            # Récupérer le contenu
            if convention.get('id'):
                print(f"\n📖 Récupération du contenu...")
                content = await legifrance_client.get_kali_text(convention['id'])
                print(f"✅ Contenu récupéré: {len(str(content))} caractères")
                
                # Sauvegarder le contenu
                with open('ccn_7012_content.json', 'w', encoding='utf-8') as f:
                    json.dump(content, f, indent=2, ensure_ascii=False)
                print("💾 Contenu sauvegardé dans ccn_7012_content.json")
                
                return content
        else:
            print("❌ Aucune CCN trouvée")
            return None
        
    except Exception as e:
        print(f"❌ Erreur lors de la récupération: {e}")
        return None

if __name__ == "__main__":
    asyncio.run(get_ccn_7012())
