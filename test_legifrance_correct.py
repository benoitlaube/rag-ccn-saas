#!/usr/bin/env python3
"""
Test de l'API Légifrance avec les bonnes URLs
Basé sur les informations de l'API PISTE
"""

import httpx
import json
from urllib.parse import urlencode

# Configuration
CLIENT_ID = "efbc8cca-585d-47a3-830b-b70c0489c479"
CLIENT_SECRET = "d79f52b6-6c3a-4bb8-8dc5-fb7a85777e38"

# URLs correctes basées sur les infos PISTE
OAUTH_URL = "https://oauth.piste.gouv.fr"
API_BASE_URL = "https://api.piste.gouv.fr/dila/legifrance/lf-engine-app"

print("🎯 Test de l'API Légifrance avec les bonnes URLs")
print("=" * 60)
print(f"🔧 Configuration:")
print(f"   Client ID: {CLIENT_ID}")
print(f"   Client Secret: {CLIENT_SECRET[:8]}...")
print(f"   URL OAuth: {OAUTH_URL}")
print(f"   URL API: {API_BASE_URL}")
print()

async def test_oauth_token():
    """Test d'obtention du token OAuth"""
    print("1️⃣ Obtention du token d'accès")
    print("-" * 40)
    
    # Test des endpoints OAuth possibles
    oauth_endpoints = [
        "/oauth/token",
        "/token",
        "/oauth2/token",
        "/auth/token"
    ]
    
    for endpoint in oauth_endpoints:
        url = f"{OAUTH_URL}{endpoint}"
        print(f"🔐 Test: {url}")
        
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                data = {
                    "grant_type": "client_credentials",
                    "client_id": CLIENT_ID,
                    "client_secret": CLIENT_SECRET
                }
                
                response = await client.post(url, data=data)
                print(f"   Status: {response.status_code}")
                
                if response.status_code == 200:
                    token_data = response.json()
                    print(f"   ✅ Token obtenu!")
                    print(f"   Access Token: {token_data.get('access_token', '')[:20]}...")
                    return token_data.get('access_token')
                else:
                    print(f"   ❌ Erreur: {response.text[:100]}")
                    
        except Exception as e:
            print(f"   ❌ Exception: {str(e)}")
    
    return None

async def test_api_access(access_token=None):
    """Test d'accès à l'API avec différentes méthodes"""
    print("\n2️⃣ Test d'accès à l'API")
    print("-" * 40)
    
    # Endpoints de test pour les CCN
    test_endpoints = [
        "/consult/getArticle",
        "/consult/getTexte",
        "/consult/getSection",
        "/search"
    ]
    
    # Méthodes d'authentification à tester
    auth_methods = []
    
    if access_token:
        auth_methods.append(("Bearer Token", {"Authorization": f"Bearer {access_token}"}))
    
    auth_methods.extend([
        ("Client ID Header", {"X-Client-ID": CLIENT_ID, "X-Client-Secret": CLIENT_SECRET}),
        ("Client ID Header Alt", {"Client-ID": CLIENT_ID, "Client-Secret": CLIENT_SECRET}),
        ("API Key", {"X-API-Key": CLIENT_ID}),
        ("Authorization Basic", {"Authorization": f"Basic {CLIENT_ID}"})
    ])
    
    for method_name, headers in auth_methods:
        print(f"\n🔐 Méthode: {method_name}")
        
        for endpoint in test_endpoints:
            url = f"{API_BASE_URL}{endpoint}"
            print(f"   📡 Test: {endpoint}")
            
            try:
                async with httpx.AsyncClient(timeout=10.0) as client:
                    # Test avec GET
                    response = await client.get(url, headers=headers)
                    print(f"      GET - Status: {response.status_code}")
                    
                    if response.status_code == 200:
                        print(f"      ✅ Succès!")
                        try:
                            data = response.json()
                            print(f"      Réponse: {str(data)[:100]}...")
                        except:
                            print(f"      Réponse: {response.text[:100]}...")
                        return True
                    elif response.status_code == 401:
                        print(f"      ❌ Non autorisé")
                    elif response.status_code == 400:
                        print(f"      ⚠️ Mauvaise requête")
                    else:
                        print(f"      ⚠️ Autre: {response.status_code}")
                        
            except Exception as e:
                print(f"      ❌ Exception: {str(e)}")
    
    return False

async def test_search_ccn():
    """Test spécifique de recherche de CCN"""
    print("\n3️⃣ Test de recherche de CCN")
    print("-" * 40)
    
    # Test avec différentes méthodes d'authentification
    auth_methods = [
        {"X-Client-ID": CLIENT_ID, "X-Client-Secret": CLIENT_SECRET},
        {"Client-ID": CLIENT_ID, "Client-Secret": CLIENT_SECRET},
        {"X-API-Key": CLIENT_ID},
        {"Authorization": f"Bearer {CLIENT_ID}"}
    ]
    
    search_url = f"{API_BASE_URL}/search"
    
    for i, headers in enumerate(auth_methods, 1):
        print(f"\n🔍 Test {i}: {list(headers.keys())}")
        
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                # Test avec paramètres de recherche CCN
                params = {
                    "text": "convention collective",
                    "type": "CCN",
                    "limit": 5
                }
                
                response = await client.get(search_url, headers=headers, params=params)
                print(f"   Status: {response.status_code}")
                
                if response.status_code == 200:
                    print(f"   ✅ Succès!")
                    try:
                        data = response.json()
                        print(f"   Résultats: {len(data.get('results', []))} trouvés")
                    except:
                        print(f"   Réponse: {response.text[:100]}...")
                else:
                    print(f"   ❌ Erreur: {response.text[:100]}")
                    
        except Exception as e:
            print(f"   ❌ Exception: {str(e)}")

async def main():
    """Fonction principale"""
    print("🚀 Démarrage des tests...\n")
    
    # Test OAuth
    access_token = await test_oauth_token()
    
    # Test API avec token si obtenu
    if access_token:
        await test_api_access(access_token)
    else:
        await test_api_access()
    
    # Test spécifique CCN
    await test_search_ccn()
    
    print("\n" + "=" * 60)
    print("🎯 Résumé des tests terminés")
    print("📖 Consultez la documentation Swagger 2.0 de votre compte PISTE")
    print("📧 Contactez le support si nécessaire")

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
