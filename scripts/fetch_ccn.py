#!/usr/bin/env python3
"""
Script pour télécharger les conventions collectives via l'API Légifrance (PISTE)
"""

import asyncio
import argparse
import sys
import os
from pathlib import Path

# Ajouter le répertoire parent au path pour importer les modules
sys.path.append(str(Path(__file__).parent.parent))

from backend.utils.legifrance import LegifranceAPI

async def fetch_ccn(idcc: str, output_dir: str = "./data"):
    """Télécharge une convention collective par son IDCC"""
    try:
        # Initialiser l'API Légifrance
        api = LegifranceAPI()
        
        # Tester la connexion
        print(f"🔍 Test de connexion à l'API Légifrance...")
        if not await api.test_connection():
            print("❌ Impossible de se connecter à l'API Légifrance")
            return False
        
        print(f"✅ Connexion réussie")
        
        # Créer le dossier de sortie pour cette CCN
        ccn_output_dir = Path(output_dir) / f"ccn_{idcc}"
        
        # Télécharger la convention
        print(f"📥 Téléchargement de la CCN {idcc}...")
        success = await api.download_convention(idcc, str(ccn_output_dir))
        
        if success:
            print(f"✅ CCN {idcc} téléchargée avec succès dans {ccn_output_dir}")
            return True
        else:
            print(f"❌ Échec du téléchargement de la CCN {idcc}")
            return False
            
    except Exception as e:
        print(f"❌ Erreur lors du téléchargement: {e}")
        return False

async def search_ccn(query: str = "", limit: int = 10):
    """Recherche des conventions collectives"""
    try:
        api = LegifranceAPI()
        
        print(f"🔍 Recherche de conventions collectives avec le terme: '{query}'")
        results = await api.search_conventions(query, limit)
        
        print(f"📋 Résultats trouvés ({len(results)}):")
        for i, ccn in enumerate(results, 1):
            print(f"{i}. IDCC: {ccn.get('idcc', 'N/A')} - {ccn.get('titre', 'Sans titre')}")
        
        return results
        
    except Exception as e:
        print(f"❌ Erreur lors de la recherche: {e}")
        return []

def main():
    parser = argparse.ArgumentParser(description="Télécharger des conventions collectives via l'API Légifrance")
    parser.add_argument("--idcc", help="IDCC de la convention collective à télécharger")
    parser.add_argument("--search", help="Terme de recherche pour trouver des CCN")
    parser.add_argument("--limit", type=int, default=10, help="Limite de résultats pour la recherche")
    parser.add_argument("--output", default="./data", help="Dossier de sortie")
    
    args = parser.parse_args()
    
    if not args.idcc and not args.search:
        print("❌ Veuillez spécifier --idcc ou --search")
        parser.print_help()
        sys.exit(1)
    
    if args.idcc:
        # Télécharger une CCN spécifique
        success = asyncio.run(fetch_ccn(args.idcc, args.output))
        sys.exit(0 if success else 1)
    
    elif args.search:
        # Rechercher des CCN
        results = asyncio.run(search_ccn(args.search, args.limit))
        sys.exit(0 if results else 1)

if __name__ == "__main__":
    main() 