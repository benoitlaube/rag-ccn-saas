#!/usr/bin/env python3
"""
Script simple pour tester la clé API Légifrance
"""

import asyncio
import httpx
import os
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

class LegifranceTester:
    """Testeur simple pour l'API Légifrance"""
    
    def __init__(self):
        self.api_key = os.getenv("LEGIFRANCE_API_KEY")
        if not self.api_key:
            raise ValueError("Clé API Légifrance manquante dans .env")
        
        self.base_url = "https://api.piste.gouv.fr"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
    
    async def test_connection(self):
        """Teste la connexion à l'API Légifrance"""
        try:
            async with httpx.AsyncClient() as client:
                # Test simple avec une recherche
                url = f"{self.base_url}/dila/legifrance/lf-engine-app/consult/ccn"
                params = {"limit": 1}
                
                print(f"🔍 Test de connexion à l'API Légifrance...")
                print(f"   URL: {url}")
                print(f"   Headers: {self.headers}")
                
                response = await client.get(url, headers=self.headers, params=params)
                
                print(f"   Status Code: {response.status_code}")
                
                if response.status_code == 200:
                    data = response.json()
                    print(f"✅ Connexion réussie !")
                    print(f"   Réponse: {len(data)} résultats")
                    if data:
                        print(f"   Premier résultat: {data[0].get('titre', 'N/A')}")
                    return True
                else:
                    print(f"❌ Erreur de connexion: {response.status_code}")
                    print(f"   Réponse: {response.text}")
                    return False
                    
        except Exception as e:
            print(f"❌ Erreur lors du test: {e}")
            return False
    
    async def search_conventions(self, query: str = "", limit: int = 5):
        """Recherche des conventions collectives"""
        try:
            async with httpx.AsyncClient() as client:
                url = f"{self.base_url}/dila/legifrance/lf-engine-app/consult/ccn"
                params = {
                    "text": query,
                    "limit": limit
                }
                
                print(f"🔍 Recherche de conventions collectives...")
                print(f"   Terme: '{query}'")
                print(f"   Limite: {limit}")
                
                response = await client.get(url, headers=self.headers, params=params)
                
                if response.status_code == 200:
                    results = response.json()
                    print(f"✅ Recherche réussie !")
                    print(f"   Résultats trouvés: {len(results)}")
                    
                    for i, ccn in enumerate(results, 1):
                        print(f"   {i}. IDCC: {ccn.get('idcc', 'N/A')} - {ccn.get('titre', 'Sans titre')}")
                    
                    return results
                else:
                    print(f"❌ Erreur de recherche: {response.status_code}")
                    print(f"   Réponse: {response.text}")
                    return []
                    
        except Exception as e:
            print(f"❌ Erreur lors de la recherche: {e}")
            return []
    
    async def get_convention_by_idcc(self, idcc: str):
        """Récupère une convention collective par son IDCC"""
        try:
            async with httpx.AsyncClient() as client:
                url = f"{self.base_url}/dila/legifrance/lf-engine-app/consult/ccn/{idcc}"
                
                print(f"📖 Récupération de la CCN {idcc}...")
                
                response = await client.get(url, headers=self.headers)
                
                if response.status_code == 200:
                    convention = response.json()
                    print(f"✅ CCN {idcc} récupérée !")
                    print(f"   Titre: {convention.get('titre', 'N/A')}")
                    print(f"   Structure: {list(convention.keys())}")
                    return convention
                elif response.status_code == 404:
                    print(f"❌ CCN {idcc} non trouvée")
                    return None
                else:
                    print(f"❌ Erreur: {response.status_code}")
                    print(f"   Réponse: {response.text}")
                    return None
                    
        except Exception as e:
            print(f"❌ Erreur lors de la récupération: {e}")
            return None

async def main():
    """Fonction principale de test"""
    print("🎯 Test de la clé API Légifrance")
    print("=" * 50)
    
    try:
        # Initialiser le testeur
        tester = LegifranceTester()
        print(f"✅ Clé API configurée: {tester.api_key[:8]}...")
        
        # Test 1: Connexion
        print("\n1️⃣ Test de connexion")
        print("-" * 30)
        success = await tester.test_connection()
        
        if not success:
            print("❌ Échec du test de connexion")
            return
        
        # Test 2: Recherche
        print("\n2️⃣ Test de recherche")
        print("-" * 30)
        results = await tester.search_conventions("informatique", 3)
        
        if not results:
            print("❌ Échec de la recherche")
            return
        
        # Test 3: Récupération d'une CCN spécifique
        print("\n3️⃣ Test de récupération CCN")
        print("-" * 30)
        if results:
            first_idcc = results[0].get('idcc')
            if first_idcc:
                convention = await tester.get_convention_by_idcc(first_idcc)
                if convention:
                    print(f"✅ Test complet réussi !")
                    print(f"   La clé API Légifrance fonctionne parfaitement.")
                else:
                    print(f"⚠️ Connexion OK mais récupération CCN échouée")
            else:
                print(f"⚠️ Aucun IDCC trouvé dans les résultats")
        
        print("\n🎉 Tests terminés !")
        
    except Exception as e:
        print(f"❌ Erreur générale: {e}")

if __name__ == "__main__":
    asyncio.run(main()) 