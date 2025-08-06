#!/usr/bin/env python3
"""
Test de l'API Légifrance basé sur la documentation Swagger officielle
"""

import httpx
import json

# Configuration
CLIENT_ID = "efbc8cca-585d-47a3-830b-b70c0489c479"
CLIENT_SECRET = "d79f52b6-6c3a-4bb8-8dc5-fb7a85777e38"
API_BASE_URL = "https://api.piste.gouv.fr/dila/legifrance/lf-engine-app"

print("🎯 Test de l'API Légifrance basé sur la documentation officielle")
print("=" * 70)
print(f"🔧 Configuration:")
print(f"   Client ID: {CLIENT_ID}")
print(f"   Client Secret: {CLIENT_SECRET[:8]}...")
print(f"   URL API: {API_BASE_URL}")
print()

async def test_oauth_token():
    """Test d'obtention du token OAuth avec le bon endpoint"""
    print("1️⃣ Obtention du token OAuth")
    print("-" * 40)
    
    # Endpoint OAuth correct selon la documentation
    oauth_url = "https://oauth.piste.gouv.fr/api/oauth/token"
    print(f"🔐 Test: {oauth_url}")
    
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            data = {
                "grant_type": "client_credentials",
                "client_id": CLIENT_ID,
                "client_secret": CLIENT_SECRET,
                "scope": "openid"
            }
            
            response = await client.post(oauth_url, data=data)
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

async def test_list_conventions():
    """Test de l'endpoint /list/conventions"""
    print("\n2️⃣ Test de l'endpoint /list/conventions")
    print("-" * 40)
    
    url = f"{API_BASE_URL}/list/conventions"
    
    # Corps de requête selon la documentation
    request_body = {
        "pageNumber": 1,
        "pageSize": 5,
        "legalStatus": ["VIGUEUR"],
        "sort": "DATE_PUBLI_DESC"
    }
    
    # Méthodes d'authentification à tester
    auth_methods = [
        {"X-Client-ID": CLIENT_ID, "X-Client-Secret": CLIENT_SECRET},
        {"Client-ID": CLIENT_ID, "Client-Secret": CLIENT_SECRET},
        {"X-API-Key": CLIENT_ID}
    ]
    
    for i, headers in enumerate(auth_methods, 1):
        print(f"\n🔍 Test {i}: {list(headers.keys())}")
        
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.post(url, headers=headers, json=request_body)
                print(f"   Status: {response.status_code}")
                
                if response.status_code == 200:
                    print(f"   ✅ Succès!")
                    try:
                        data = response.json()
                        results = data.get('results', [])
                        print(f"   Nombre de conventions: {len(results)}")
                        if results:
                            first_conv = results[0]
                            print(f"   Première convention:")
                            print(f"     ID: {first_conv.get('id', 'N/A')}")
                            print(f"     Titre: {first_conv.get('titre', 'N/A')}")
                            print(f"     IDCC: {first_conv.get('idcc', 'N/A')}")
                            return results
                    except Exception as e:
                        print(f"   Erreur parsing JSON: {str(e)}")
                        print(f"   Réponse: {response.text[:200]}...")
                else:
                    print(f"   ❌ Erreur: {response.text[:100]}")
                    
        except Exception as e:
            print(f"   ❌ Exception: {str(e)}")
    
    return None

async def test_search_conventions():
    """Test de recherche de conventions par IDCC"""
    print("\n3️⃣ Test de recherche par IDCC")
    print("-" * 40)
    
    url = f"{API_BASE_URL}/list/conventions"
    
    # Recherche de la CCN Services Numériques (IDCC 0015)
    request_body = {
        "pageNumber": 1,
        "pageSize": 10,
        "idcc": "0015",
        "legalStatus": ["VIGUEUR"]
    }
    
    headers = {"X-Client-ID": CLIENT_ID, "X-Client-Secret": CLIENT_SECRET}
    
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.post(url, headers=headers, json=request_body)
            print(f"Status: {response.status_code}")
            
            if response.status_code == 200:
                print(f"✅ Succès!")
                try:
                    data = response.json()
                    results = data.get('results', [])
                    print(f"Conventions trouvées: {len(results)}")
                    
                    for conv in results:
                        print(f"  - ID: {conv.get('id', 'N/A')}")
                        print(f"    Titre: {conv.get('titre', 'N/A')}")
                        print(f"    IDCC: {conv.get('idcc', 'N/A')}")
                        print(f"    Date: {conv.get('datePublication', 'N/A')}")
                        print()
                    
                    return results
                except Exception as e:
                    print(f"Erreur parsing JSON: {str(e)}")
                    print(f"Réponse: {response.text[:200]}...")
            else:
                print(f"❌ Erreur: {response.text[:100]}")
                
    except Exception as e:
        print(f"❌ Exception: {str(e)}")
    
    return None

async def test_get_convention_content(convention_id):
    """Test de récupération du contenu d'une convention"""
    print(f"\n4️⃣ Test de récupération du contenu (ID: {convention_id})")
    print("-" * 40)
    
    url = f"{API_BASE_URL}/consult/kaliText"
    
    request_body = {
        "id": convention_id
    }
    
    headers = {"X-Client-ID": CLIENT_ID, "X-Client-Secret": CLIENT_SECRET}
    
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.post(url, headers=headers, json=request_body)
            print(f"Status: {response.status_code}")
            
            if response.status_code == 200:
                print(f"✅ Succès!")
                try:
                    data = response.json()
                    print(f"Titre: {data.get('titre', 'N/A')}")
                    print(f"Type: {data.get('type', 'N/A')}")
                    print(f"Date: {data.get('datePublication', 'N/A')}")
                    
                    # Vérifier s'il y a du contenu
                    sections = data.get('sections', [])
                    print(f"Nombre de sections: {len(sections)}")
                    
                    if sections:
                        first_section = sections[0]
                        print(f"Première section: {first_section.get('titre', 'N/A')}")
                    
                    return data
                except Exception as e:
                    print(f"Erreur parsing JSON: {str(e)}")
                    print(f"Réponse: {response.text[:200]}...")
            else:
                print(f"❌ Erreur: {response.text[:100]}")
                
    except Exception as e:
        print(f"❌ Exception: {str(e)}")
    
    return None

async def main():
    """Fonction principale"""
    print("🚀 Démarrage des tests basés sur la documentation...\n")
    
    # Test OAuth
    access_token = await test_oauth_token()
    
    # Test liste des conventions
    conventions = await test_list_conventions()
    
    # Test recherche par IDCC
    ccn_results = await test_search_conventions()
    
    # Test récupération du contenu si on a trouvé des conventions
    if ccn_results and len(ccn_results) > 0:
        first_conv = ccn_results[0]
        conv_id = first_conv.get('id')
        if conv_id:
            await test_get_convention_content(conv_id)
    
    print("\n" + "=" * 70)
    print("🎯 Tests basés sur la documentation terminés")
    if access_token:
        print("✅ OAuth fonctionne!")
    if conventions:
        print("✅ Liste des conventions fonctionne!")
    if ccn_results:
        print("✅ Recherche par IDCC fonctionne!")

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
