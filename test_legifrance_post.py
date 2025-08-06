#!/usr/bin/env python3
"""
Test de l'API Légifrance avec requêtes POST
"""

import httpx
import json

# Configuration
CLIENT_ID = "efbc8cca-585d-47a3-830b-b70c0489c479"
CLIENT_SECRET = "d79f52b6-6c3a-4bb8-8dc5-fb7a85777e38"
API_BASE_URL = "https://api.piste.gouv.fr/dila/legifrance/lf-engine-app"

print("🎯 Test de l'API Légifrance avec requêtes POST")
print("=" * 60)

async def test_search_post():
    """Test de recherche avec POST"""
    print("\n1️⃣ Test de recherche avec POST")
    print("-" * 40)
    
    search_url = f"{API_BASE_URL}/search"
    
    # Méthodes d'authentification
    auth_methods = [
        {"X-Client-ID": CLIENT_ID, "X-Client-Secret": CLIENT_SECRET},
        {"Client-ID": CLIENT_ID, "Client-Secret": CLIENT_SECRET},
        {"X-API-Key": CLIENT_ID}
    ]
    
    # Corps de requête pour la recherche
    search_body = {
        "text": "convention collective",
        "type": "CCN",
        "limit": 5
    }
    
    for i, headers in enumerate(auth_methods, 1):
        print(f"\n🔍 Test {i}: {list(headers.keys())}")
        
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.post(search_url, headers=headers, json=search_body)
                print(f"   Status: {response.status_code}")
                
                if response.status_code == 200:
                    print(f"   ✅ Succès!")
                    try:
                        data = response.json()
                        print(f"   Résultats: {len(data.get('results', []))} trouvés")
                        if data.get('results'):
                            print(f"   Premier résultat: {data['results'][0].get('title', 'N/A')}")
                    except:
                        print(f"   Réponse: {response.text[:200]}...")
                else:
                    print(f"   ❌ Erreur: {response.text[:100]}")
                    
        except Exception as e:
            print(f"   ❌ Exception: {str(e)}")

async def test_get_texte_post():
    """Test de récupération de texte avec POST"""
    print("\n2️⃣ Test de récupération de texte")
    print("-" * 40)
    
    texte_url = f"{API_BASE_URL}/consult/getTexte"
    
    # Corps de requête pour récupérer un texte
    texte_body = {
        "id": "LEGITEXT000006075116",
        "date": "2024-01-01"
    }
    
    headers = {"X-Client-ID": CLIENT_ID, "X-Client-Secret": CLIENT_SECRET}
    
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.post(texte_url, headers=headers, json=texte_body)
            print(f"Status: {response.status_code}")
            
            if response.status_code == 200:
                print(f"✅ Succès!")
                try:
                    data = response.json()
                    print(f"Titre: {data.get('titre', 'N/A')}")
                    print(f"Type: {data.get('type', 'N/A')}")
                except:
                    print(f"Réponse: {response.text[:200]}...")
            else:
                print(f"❌ Erreur: {response.text[:100]}")
                
    except Exception as e:
        print(f"❌ Exception: {str(e)}")

async def test_get_article_post():
    """Test de récupération d'article avec POST"""
    print("\n3️⃣ Test de récupération d'article")
    print("-" * 40)
    
    article_url = f"{API_BASE_URL}/consult/getArticle"
    
    # Corps de requête pour récupérer un article
    article_body = {
        "id": "LEGIARTI000006075116",
        "date": "2024-01-01"
    }
    
    headers = {"X-Client-ID": CLIENT_ID, "X-Client-Secret": CLIENT_SECRET}
    
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.post(article_url, headers=headers, json=article_body)
            print(f"Status: {response.status_code}")
            
            if response.status_code == 200:
                print(f"✅ Succès!")
                try:
                    data = response.json()
                    print(f"Article: {data.get('num', 'N/A')}")
                    print(f"Contenu: {data.get('texte', 'N/A')[:100]}...")
                except:
                    print(f"Réponse: {response.text[:200]}...")
            else:
                print(f"❌ Erreur: {response.text[:100]}")
                
    except Exception as e:
        print(f"❌ Exception: {str(e)}")

async def main():
    """Fonction principale"""
    print("🚀 Démarrage des tests POST...\n")
    
    await test_search_post()
    await test_get_texte_post()
    await test_get_article_post()
    
    print("\n" + "=" * 60)
    print("🎯 Tests POST terminés")

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
