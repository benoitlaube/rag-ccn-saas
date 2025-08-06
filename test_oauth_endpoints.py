#!/usr/bin/env python3
"""
Script pour tester différents endpoints OAuth de l'API PISTE
"""

import asyncio
import httpx
import os
import base64
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

class OAuthEndpointTester:
    """Testeur d'endpoints OAuth"""
    
    def __init__(self):
        self.client_id = os.getenv("LEGIFRANCE_CLIENT_ID")
        self.client_secret = os.getenv("LEGIFRANCE_CLIENT_SECRET")
        self.base_url = "https://api.piste.gouv.fr"
        
        print(f"🔧 Configuration:")
        print(f"   Client ID: {self.client_id}")
        print(f"   Client Secret: {self.client_secret[:8]}...")
    
    async def test_oauth_endpoints(self):
        """Teste différents endpoints OAuth possibles"""
        oauth_endpoints = [
            "/oauth/token",
            "/oauth2/token",
            "/auth/token",
            "/token",
            "/api/oauth/token",
            "/api/v1/oauth/token",
            "/api/auth/token"
        ]
        
        credentials = f"{self.client_id}:{self.client_secret}"
        encoded_credentials = base64.b64encode(credentials.encode()).decode()
        
        headers = {
            "Authorization": f"Basic {encoded_credentials}",
            "Content-Type": "application/x-www-form-urlencoded"
        }
        
        data = {
            "grant_type": "client_credentials"
        }
        
        print(f"\n🔍 Test des endpoints OAuth:")
        print("=" * 50)
        
        async with httpx.AsyncClient() as client:
            for endpoint in oauth_endpoints:
                url = f"{self.base_url}{endpoint}"
                print(f"\n📡 Test: {endpoint}")
                
                try:
                    response = await client.post(url, headers=headers, data=data, timeout=10.0)
                    print(f"   Status: {response.status_code}")
                    
                    if response.status_code == 200:
                        token_data = response.json()
                        print(f"   ✅ Endpoint OAuth trouvé !")
                        print(f"   Token: {token_data.get('access_token', 'N/A')[:20]}...")
                        print(f"   Type: {token_data.get('token_type', 'N/A')}")
                        print(f"   Expire: {token_data.get('expires_in', 'N/A')}s")
                        return endpoint, token_data
                    elif response.status_code == 404:
                        print(f"   ❌ Endpoint non trouvé")
                    elif response.status_code == 401:
                        print(f"   ❌ Non autorisé")
                        print(f"   Réponse: {response.text[:100]}")
                    else:
                        print(f"   ⚠️ Autre erreur: {response.status_code}")
                        print(f"   Réponse: {response.text[:100]}")
                        
                except Exception as e:
                    print(f"   ❌ Erreur: {e}")
        
        return None, None
    
    async def test_direct_api_access(self):
        """Teste l'accès direct à l'API sans OAuth"""
        print(f"\n🔓 Test d'accès direct à l'API:")
        print("=" * 50)
        
        # Test avec Client ID et Secret dans les headers
        headers_variants = [
            {"X-Client-ID": self.client_id, "X-Client-Secret": self.client_secret},
            {"Client-ID": self.client_id, "Client-Secret": self.client_secret},
            {"X-API-Key": self.client_id},
            {"Authorization": f"Basic {base64.b64encode(f'{self.client_id}:{self.client_secret}'.encode()).decode()}"}
        ]
        
        url = f"{self.base_url}/dila/legifrance/lf-engine-app/consult/ccn"
        
        async with httpx.AsyncClient() as client:
            for i, headers in enumerate(headers_variants, 1):
                print(f"\n   Test {i}: {list(headers.keys())}")
                
                try:
                    response = await client.get(url, headers=headers, timeout=10.0)
                    print(f"   Status: {response.status_code}")
                    
                    if response.status_code == 200:
                        print(f"   ✅ Méthode d'authentification trouvée !")
                        return headers
                    elif response.status_code == 401:
                        print(f"   ❌ Non autorisé")
                    else:
                        print(f"   ⚠️ Autre: {response.status_code}")
                        
                except Exception as e:
                    print(f"   ❌ Erreur: {e}")
        
        return None

async def main():
    """Fonction principale"""
    print("🔧 Test des endpoints OAuth de l'API PISTE")
    print("=" * 60)
    
    tester = OAuthEndpointTester()
    
    # Test 1: Endpoints OAuth
    oauth_endpoint, token_data = await tester.test_oauth_endpoints()
    
    if oauth_endpoint:
        print(f"\n🎉 Endpoint OAuth trouvé: {oauth_endpoint}")
        print(f"   Token d'accès obtenu avec succès !")
    else:
        print(f"\n⚠️ Aucun endpoint OAuth trouvé")
        
        # Test 2: Accès direct
        auth_method = await tester.test_direct_api_access()
        
        if auth_method:
            print(f"\n🎉 Méthode d'authentification trouvée !")
            print(f"   Headers: {auth_method}")
        else:
            print(f"\n❌ Aucune méthode d'authentification trouvée")
            print(f"   Consultez la documentation de l'API PISTE")
            print(f"   URL: https://api.piste.gouv.fr/docs")

if __name__ == "__main__":
    asyncio.run(main()) 