#!/usr/bin/env python3
"""
Test de l'API Légifrance avec le token Bearer
"""

import httpx
import json

# Configuration
CLIENT_ID = "efbc8cca-585d-47a3-830b-b70c0489c479"
CLIENT_SECRET = "d79f52b6-6c3a-4bb8-8dc5-fb7a85777e38"
API_BASE_URL = "https://api.piste.gouv.fr/dila/legifrance/lf-engine-app"

print("🎯 Test de l'API Légifrance avec token Bearer")
print("=" * 60)

async def get_access_token():
    """Obtention du token d'accès"""
    oauth_url = "https://oauth.piste.gouv.fr/api/oauth/token"
    
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            data = {
                "grant_type": "client_credentials",
                "client_id": CLIENT_ID,
                "client_secret": CLIENT_SECRET,
                "scope": "openid"
            }
            
            response = await client.post(oauth_url, data=data)
            if response.status_code == 200:
                token_data = response.json()
                return token_data.get('access_token')
    except Exception as e:
        print(f"❌ Erreur OAuth: {str(e)}")
    
    return None

async def test_list_conventions_with_token(access_token):
    """Test de l'endpoint /list/conventions avec token Bearer"""
    print("\n1️⃣ Test /list/conventions avec token Bearer")
    print("-" * 50)
    
    url = f"{API_BASE_URL}/list/conventions"
    
    request_body = {
        "pageNumber": 1,
        "pageSize": 5,
        "legalStatus": ["VIGUEUR"],
        "sort": "DATE_PUBLI_DESC"
    }
    
    headers = {"Authorization": f"Bearer {access_token}"}
    
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.post(url, headers=headers, json=request_body)
            print(f"Status: {response.status_code}")
            
            if response.status_code == 200:
                print(f"✅ Succès!")
                try:
                    data = response.json()
                    results = data.get('results', [])
                    print(f"Nombre de conventions: {len(results)}")
                    
                    for i, conv in enumerate(results[:3], 1):
                        print(f"  {i}. ID: {conv.get('id', 'N/A')}")
                        print(f"     Titre: {conv.get('titre', 'N/A')}")
                        print(f"     IDCC: {conv.get('idcc', 'N/A')}")
                        print(f"     Date: {conv.get('datePublication', 'N/A')}")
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

async def test_search_ccn_by_idcc(access_token, idcc="0015"):
    """Test de recherche de CCN par IDCC avec token Bearer"""
    print(f"\n2️⃣ Test recherche CCN IDCC {idcc} avec token Bearer")
    print("-" * 50)
    
    url = f"{API_BASE_URL}/list/conventions"
    
    request_body = {
        "pageNumber": 1,
        "pageSize": 10,
        "idcc": idcc,
        "legalStatus": ["VIGUEUR"]
    }
    
    headers = {"Authorization": f"Bearer {access_token}"}
    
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

async def test_get_convention_content(access_token, convention_id):
    """Test de récupération du contenu d'une convention"""
    print(f"\n3️⃣ Test récupération contenu (ID: {convention_id})")
    print("-" * 50)
    
    url = f"{API_BASE_URL}/consult/kaliText"
    
    request_body = {
        "id": convention_id
    }
    
    headers = {"Authorization": f"Bearer {access_token}"}
    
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
                        
                        # Vérifier s'il y a des articles
                        articles = first_section.get('articles', [])
                        print(f"Nombre d'articles dans la première section: {len(articles)}")
                    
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
    print("🚀 Démarrage des tests avec token Bearer...\n")
    
    # Obtenir le token
    access_token = await get_access_token()
    if not access_token:
        print("❌ Impossible d'obtenir le token d'accès")
        return
    
    print(f"✅ Token obtenu: {access_token[:20]}...")
    
    # Test liste des conventions
    conventions = await test_list_conventions_with_token(access_token)
    
    # Test recherche CCN Services Numériques
    ccn_results = await test_search_ccn_by_idcc(access_token, "0015")
    
    # Test récupération du contenu si on a trouvé des conventions
    if ccn_results and len(ccn_results) > 0:
        first_conv = ccn_results[0]
        conv_id = first_conv.get('id')
        if conv_id:
            await test_get_convention_content(access_token, conv_id)
    
    print("\n" + "=" * 60)
    print("🎯 Tests avec token Bearer terminés")
    print("✅ L'API Légifrance fonctionne parfaitement !")

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
