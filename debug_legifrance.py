#!/usr/bin/env python3
"""
Script de débogage pour l'API Légifrance
"""

import asyncio
import httpx
import os
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

class LegifranceDebugger:
    """Débogueur pour l'API Légifrance"""
    
    def __init__(self):
        self.api_key = os.getenv("LEGIFRANCE_API_KEY")
        self.base_url = "https://api.piste.gouv.fr"
        
        print(f"🔧 Configuration:")
        print(f"   Clé API: {self.api_key}")
        print(f"   Longueur clé: {len(self.api_key) if self.api_key else 0}")
        print(f"   Format UUID: {self.is_uuid_format(self.api_key)}")
    
    def is_uuid_format(self, key):
        """Vérifie si la clé est au format UUID"""
        if not key:
            return False
        import re
        uuid_pattern = r'^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$'
        return bool(re.match(uuid_pattern, key.lower()))
    
    async def test_different_endpoints(self):
        """Teste différents endpoints de l'API"""
        endpoints = [
            "/dila/legifrance/lf-engine-app/consult/ccn",
            "/dila/legifrance/lf-engine-app/consult/ccn?limit=1",
            "/dila/legifrance/lf-engine-app/consult/ccn/search",
            "/api/v1/ccn",
            "/ccn"
        ]
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        print(f"\n🔍 Test de différents endpoints:")
        print("=" * 50)
        
        async with httpx.AsyncClient() as client:
            for endpoint in endpoints:
                url = f"{self.base_url}{endpoint}"
                print(f"\n📡 Test: {endpoint}")
                
                try:
                    response = await client.get(url, headers=headers, timeout=10.0)
                    print(f"   Status: {response.status_code}")
                    print(f"   Headers: {dict(response.headers)}")
                    
                    if response.status_code == 200:
                        print(f"   ✅ Succès !")
                        data = response.json()
                        print(f"   Données: {len(data) if isinstance(data, list) else 'dict'}")
                    elif response.status_code == 401:
                        print(f"   ❌ Non autorisé")
                        print(f"   Réponse: {response.text[:200]}")
                    elif response.status_code == 404:
                        print(f"   ❌ Endpoint non trouvé")
                    else:
                        print(f"   ⚠️ Autre erreur: {response.text[:200]}")
                        
                except Exception as e:
                    print(f"   ❌ Erreur: {e}")
    
    async def test_without_auth(self):
        """Teste sans authentification pour voir la réponse par défaut"""
        print(f"\n🔓 Test sans authentification:")
        print("=" * 50)
        
        async with httpx.AsyncClient() as client:
            url = f"{self.base_url}/dila/legifrance/lf-engine-app/consult/ccn"
            
            try:
                # Test sans headers
                response = await client.get(url, timeout=10.0)
                print(f"   Sans headers - Status: {response.status_code}")
                print(f"   Réponse: {response.text[:200]}")
                
                # Test avec header vide
                response2 = await client.get(url, headers={"Authorization": ""}, timeout=10.0)
                print(f"   Header vide - Status: {response2.status_code}")
                print(f"   Réponse: {response2.text[:200]}")
                
            except Exception as e:
                print(f"   ❌ Erreur: {e}")
    
    async def test_different_auth_formats(self):
        """Teste différents formats d'authentification"""
        print(f"\n🔐 Test de différents formats d'authentification:")
        print("=" * 50)
        
        auth_formats = [
            f"Bearer {self.api_key}",
            f"bearer {self.api_key}",
            f"BEARER {self.api_key}",
            f"Token {self.api_key}",
            f"token {self.api_key}",
            self.api_key
        ]
        
        async with httpx.AsyncClient() as client:
            url = f"{self.base_url}/dila/legifrance/lf-engine-app/consult/ccn"
            
            for auth_format in auth_formats:
                headers = {"Authorization": auth_format, "Content-Type": "application/json"}
                print(f"\n   Test: {auth_format[:20]}...")
                
                try:
                    response = await client.get(url, headers=headers, timeout=10.0)
                    print(f"   Status: {response.status_code}")
                    
                    if response.status_code == 200:
                        print(f"   ✅ Format correct trouvé !")
                        break
                    elif response.status_code == 401:
                        print(f"   ❌ Non autorisé")
                    else:
                        print(f"   ⚠️ Autre: {response.status_code}")
                        
                except Exception as e:
                    print(f"   ❌ Erreur: {e}")

async def main():
    """Fonction principale de débogage"""
    print("🔧 Débogage de l'API Légifrance")
    print("=" * 60)
    
    debugger = LegifranceDebugger()
    
    # Test 1: Endpoints différents
    await debugger.test_different_endpoints()
    
    # Test 2: Sans authentification
    await debugger.test_without_auth()
    
    # Test 3: Formats d'authentification
    await debugger.test_different_auth_formats()
    
    print(f"\n🎯 Recommandations:")
    print("1. Vérifiez que votre demande d'accès à l'API Légifrance est approuvée")
    print("2. Vérifiez que la clé API est complète et correcte")
    print("3. Consultez la documentation officielle: https://api.piste.gouv.fr/docs")
    print("4. Contactez le support: support@api.piste.gouv.fr")

if __name__ == "__main__":
    asyncio.run(main()) 