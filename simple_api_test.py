#!/usr/bin/env python3
"""
Test simple pour comprendre l'authentification de l'API PISTE
"""

import asyncio
import httpx
import os
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

async def test_api_documentation():
    """Teste l'accès à la documentation de l'API"""
    print("📚 Test de la documentation de l'API PISTE")
    print("=" * 50)
    
    urls = [
        "https://api.piste.gouv.fr/docs",
        "https://api.piste.gouv.fr/swagger",
        "https://api.piste.gouv.fr/openapi.json",
        "https://api.piste.gouv.fr/api-docs"
    ]
    
    async with httpx.AsyncClient() as client:
        for url in urls:
            try:
                response = await client.get(url, timeout=10.0)
                print(f"📡 {url}: {response.status_code}")
                if response.status_code == 200:
                    print(f"   ✅ Documentation accessible !")
                    print(f"   Contenu: {response.text[:200]}...")
                    return url
            except Exception as e:
                print(f"   ❌ Erreur: {e}")
    
    return None

async def test_simple_ccn_access():
    """Teste l'accès simple à l'API CCN"""
    print(f"\n🔍 Test d'accès simple à l'API CCN")
    print("=" * 50)
    
    client_id = os.getenv("LEGIFRANCE_CLIENT_ID")
    client_secret = os.getenv("LEGIFRANCE_CLIENT_SECRET")
    
    # Test avec juste le Client ID comme clé API
    headers_variants = [
        {"Authorization": f"Bearer {client_id}"},
        {"X-API-Key": client_id},
        {"api-key": client_id},
        {"Authorization": client_id},
        {"Client-ID": client_id}
    ]
    
    url = "https://api.piste.gouv.fr/dila/legifrance/lf-engine-app/consult/ccn"
    
    async with httpx.AsyncClient() as client:
        for i, headers in enumerate(headers_variants, 1):
            print(f"\n   Test {i}: {list(headers.keys())}")
            
            try:
                response = await client.get(url, headers=headers, timeout=10.0)
                print(f"   Status: {response.status_code}")
                
                if response.status_code == 200:
                    data = response.json()
                    print(f"   ✅ Succès ! {len(data)} résultats")
                    return headers
                elif response.status_code == 401:
                    print(f"   ❌ Non autorisé")
                elif response.status_code == 400:
                    print(f"   ⚠️ Mauvaise requête")
                else:
                    print(f"   ⚠️ Autre: {response.status_code}")
                    
            except Exception as e:
                print(f"   ❌ Erreur: {e}")
    
    return None

async def test_with_query_params():
    """Teste avec les credentials en paramètres de requête"""
    print(f"\n🔍 Test avec paramètres de requête")
    print("=" * 50)
    
    client_id = os.getenv("LEGIFRANCE_CLIENT_ID")
    client_secret = os.getenv("LEGIFRANCE_CLIENT_SECRET")
    
    base_url = "https://api.piste.gouv.fr/dila/legifrance/lf-engine-app/consult/ccn"
    
    # Différentes combinaisons de paramètres
    param_variants = [
        {"api_key": client_id},
        {"client_id": client_id, "client_secret": client_secret},
        {"key": client_id},
        {"token": client_id}
    ]
    
    async with httpx.AsyncClient() as client:
        for i, params in enumerate(param_variants, 1):
            print(f"\n   Test {i}: {list(params.keys())}")
            
            try:
                response = await client.get(base_url, params=params, timeout=10.0)
                print(f"   Status: {response.status_code}")
                
                if response.status_code == 200:
                    data = response.json()
                    print(f"   ✅ Succès ! {len(data)} résultats")
                    return params
                elif response.status_code == 401:
                    print(f"   ❌ Non autorisé")
                else:
                    print(f"   ⚠️ Autre: {response.status_code}")
                    
            except Exception as e:
                print(f"   ❌ Erreur: {e}")
    
    return None

async def main():
    """Fonction principale"""
    print("🔧 Test simple de l'API PISTE")
    print("=" * 60)
    
    # Test 1: Documentation
    doc_url = await test_api_documentation()
    
    # Test 2: Accès simple
    auth_headers = await test_simple_ccn_access()
    
    # Test 3: Paramètres de requête
    auth_params = await test_with_query_params()
    
    print(f"\n🎯 Résumé:")
    if doc_url:
        print(f"   ✅ Documentation trouvée: {doc_url}")
    if auth_headers:
        print(f"   ✅ Authentification par headers: {auth_headers}")
    if auth_params:
        print(f"   ✅ Authentification par paramètres: {auth_params}")
    
    if not (auth_headers or auth_params):
        print(f"   ❌ Aucune méthode d'authentification trouvée")
        print(f"   📖 Consultez la documentation: https://api.piste.gouv.fr/docs")
        print(f"   📧 Contactez le support: support@api.piste.gouv.fr")

if __name__ == "__main__":
    asyncio.run(main()) 