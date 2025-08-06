#!/usr/bin/env python3
"""
Script de test OAuth 2.0 pour l'API Légifrance
"""

import asyncio
import httpx
import os
import base64
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

class LegifranceOAuthClient:
    """Client OAuth 2.0 pour l'API Légifrance"""
    
    def __init__(self):
        self.client_id = os.getenv("LEGIFRANCE_CLIENT_ID")
        self.client_secret = os.getenv("LEGIFRANCE_CLIENT_SECRET")
        self.base_url = "https://api.piste.gouv.fr"
        self.token_url = "https://api.piste.gouv.fr/oauth/token"
        self.access_token = None
        
        if not self.client_id or not self.client_secret:
            raise ValueError("Client ID et Client Secret manquants dans .env")
        
        print(f"🔧 Configuration OAuth:")
        print(f"   Client ID: {self.client_id}")
        print(f"   Client Secret: {self.client_secret[:8]}...")
    
    async def get_access_token(self):
        """Obtient un token d'accès via OAuth 2.0"""
        try:
            # Encoder les credentials en base64
            credentials = f"{self.client_id}:{self.client_secret}"
            encoded_credentials = base64.b64encode(credentials.encode()).decode()
            
            headers = {
                "Authorization": f"Basic {encoded_credentials}",
                "Content-Type": "application/x-www-form-urlencoded"
            }
            
            data = {
                "grant_type": "client_credentials"
            }
            
            print(f"🔐 Obtention du token d'accès...")
            print(f"   URL: {self.token_url}")
            
            async with httpx.AsyncClient() as client:
                response = await client.post(self.token_url, headers=headers, data=data)
                
                print(f"   Status: {response.status_code}")
                
                if response.status_code == 200:
                    token_data = response.json()
                    self.access_token = token_data.get("access_token")
                    expires_in = token_data.get("expires_in", "N/A")
                    
                    print(f"✅ Token obtenu avec succès !")
                    print(f"   Token: {self.access_token[:20]}...")
                    print(f"   Expire dans: {expires_in} secondes")
                    return True
                else:
                    print(f"❌ Erreur lors de l'obtention du token: {response.status_code}")
                    print(f"   Réponse: {response.text}")
                    return False
                    
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return False
    
    async def test_api_with_token(self):
        """Teste l'API avec le token d'accès"""
        if not self.access_token:
            print("❌ Aucun token d'accès disponible")
            return False
        
        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json"
        }
        
        # Test de différents endpoints
        endpoints = [
            "/dila/legifrance/lf-engine-app/consult/ccn",
            "/dila/legifrance/lf-engine-app/consult/ccn?limit=3"
        ]
        
        print(f"\n🔍 Test de l'API avec le token:")
        print("=" * 50)
        
        async with httpx.AsyncClient() as client:
            for endpoint in endpoints:
                url = f"{self.base_url}{endpoint}"
                print(f"\n📡 Test: {endpoint}")
                
                try:
                    response = await client.get(url, headers=headers)
                    print(f"   Status: {response.status_code}")
                    
                    if response.status_code == 200:
                        data = response.json()
                        print(f"   ✅ Succès !")
                        print(f"   Résultats: {len(data) if isinstance(data, list) else 'dict'}")
                        
                        if isinstance(data, list) and data:
                            print(f"   Premier résultat:")
                            first_item = data[0]
                            print(f"     - IDCC: {first_item.get('idcc', 'N/A')}")
                            print(f"     - Titre: {first_item.get('titre', 'N/A')}")
                            print(f"     - Clés disponibles: {list(first_item.keys())}")
                        
                        return True
                    else:
                        print(f"   ❌ Erreur: {response.status_code}")
                        print(f"   Réponse: {response.text[:200]}")
                        
                except Exception as e:
                    print(f"   ❌ Erreur: {e}")
        
        return False
    
    async def search_conventions(self, query: str = "", limit: int = 5):
        """Recherche des conventions collectives"""
        if not self.access_token:
            print("❌ Aucun token d'accès disponible")
            return []
        
        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json"
        }
        
        params = {
            "text": query,
            "limit": limit
        }
        
        url = f"{self.base_url}/dila/legifrance/lf-engine-app/consult/ccn"
        
        print(f"\n🔍 Recherche de conventions collectives:")
        print(f"   Terme: '{query}'")
        print(f"   Limite: {limit}")
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(url, headers=headers, params=params)
                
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

async def main():
    """Fonction principale de test OAuth"""
    print("🎯 Test OAuth 2.0 de l'API Légifrance")
    print("=" * 60)
    
    try:
        # Initialiser le client OAuth
        client = LegifranceOAuthClient()
        
        # Étape 1: Obtenir le token d'accès
        print("\n1️⃣ Obtention du token d'accès")
        print("-" * 40)
        success = await client.get_access_token()
        
        if not success:
            print("❌ Échec de l'obtention du token")
            return
        
        # Étape 2: Tester l'API avec le token
        print("\n2️⃣ Test de l'API avec le token")
        print("-" * 40)
        api_success = await client.test_api_with_token()
        
        if not api_success:
            print("❌ Échec du test de l'API")
            return
        
        # Étape 3: Recherche de conventions
        print("\n3️⃣ Test de recherche")
        print("-" * 40)
        results = await client.search_conventions("informatique", 3)
        
        if results:
            print(f"\n🎉 Test OAuth 2.0 réussi !")
            print(f"   L'authentification OAuth fonctionne parfaitement.")
            print(f"   Vous pouvez maintenant utiliser l'API Légifrance.")
        else:
            print(f"\n⚠️ Token OK mais recherche échouée")
        
    except Exception as e:
        print(f"❌ Erreur générale: {e}")

if __name__ == "__main__":
    asyncio.run(main()) 