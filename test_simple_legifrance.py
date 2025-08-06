#!/usr/bin/env python3
"""
Test simple de l'API Légifrance
"""

import asyncio
import httpx
import json
import os
from dotenv import load_dotenv

load_dotenv()

# Configuration
CLIENT_ID = os.getenv("LEGIFRANCE_CLIENT_ID")
CLIENT_SECRET = os.getenv("LEGIFRANCE_CLIENT_SECRET")
API_BASE_URL = "https://api.piste.gouv.fr/dila/legifrance/lf-engine-app"
OAUTH_URL = "https://oauth.piste.gouv.fr/api/oauth/token"

class SimpleLegifranceClient:
    def __init__(self):
        self.client_id = CLIENT_ID
        self.client_secret = CLIENT_SECRET
        self.access_token = None
    
    async def get_access_token(self):
        """Obtient un token d'accès OAuth 2.0"""
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                data = {
                    "grant_type": "client_credentials",
                    "client_id": self.client_id,
                    "client_secret": self.client_secret,
                    "scope": "openid"
                }
                
                response = await client.post(OAUTH_URL, data=data)
                
                if response.status_code == 200:
                    token_data = response.json()
                    self.access_token = token_data.get('access_token')
                    print("✅ Token d'accès OAuth obtenu avec succès")
                    return self.access_token
                else:
                    print(f"❌ Erreur OAuth: {response.status_code} - {response.text}")
                    return None
                    
        except Exception as e:
            print(f"❌ Erreur lors de l'obtention du token: {str(e)}")
            return None
    
    async def search_conventions(self, idcc=None):
        """Recherche des conventions collectives"""
        if not self.access_token:
            await self.get_access_token()
        
        url = f"{API_BASE_URL}/list/conventions"
        
        request_body = {
            "pageNumber": 1,
            "pageSize": 5,
            "legalStatus": ["VIGUEUR"],
            "sort": "DATE_PUBLI_DESC"
        }
        
        if idcc:
            request_body["idcc"] = idcc
        
        headers = {"Authorization": f"Bearer {self.access_token}"}
        
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(url, headers=headers, json=request_body)
                
                if response.status_code == 200:
                    data = response.json()
                    return data
                else:
                    print(f"❌ Erreur recherche: {response.status_code} - {response.text}")
                    return None
                    
        except Exception as e:
            print(f"❌ Erreur lors de la recherche: {str(e)}")
            return None
    
    async def get_convention_content(self, convention_id):
        """Récupère le contenu complet d'une convention"""
        if not self.access_token:
            await self.get_access_token()
        
        url = f"{API_BASE_URL}/consult/kaliText"
        
        request_body = {
            "id": convention_id
        }
        
        headers = {"Authorization": f"Bearer {self.access_token}"}
        
        try:
            async with httpx.AsyncClient(timeout=60.0) as client:
                response = await client.post(url, headers=headers, json=request_body)
                
                if response.status_code == 200:
                    data = response.json()
                    return data
                else:
                    print(f"❌ Erreur récupération contenu: {response.status_code} - {response.text}")
                    return None
                    
        except Exception as e:
            print(f"❌ Erreur lors de la récupération du contenu: {str(e)}")
            return None

async def test_real_ccn():
    """Test de récupération d'une vraie CCN"""
    print("🎯 Test de récupération d'une vraie CCN")
    print("=" * 60)
    
    client = SimpleLegifranceClient()
    
    # Test avec l'IDCC 7012 (centres équestres)
    idcc = "7012"
    print(f"🔍 Recherche de la CCN IDCC {idcc}...")
    
    try:
        # 1. Rechercher la convention par IDCC
        result = await client.search_conventions(idcc=idcc)
        
        if result and result.get('results'):
            convention = result['results'][0]
            print(f"✅ Convention trouvée!")
            print(f"   ID: {convention.get('id', 'N/A')}")
            print(f"   Titre: {convention.get('titre', 'N/A')}")
            print(f"   IDCC: {convention.get('idcc', 'N/A')}")
            print(f"   Date: {convention.get('datePublication', 'N/A')}")
            
            # 2. Récupérer le contenu complet
            convention_id = convention.get('id')
            if convention_id:
                print(f"\n📄 Récupération du contenu complet...")
                content = await client.get_convention_content(convention_id)
                
                if content:
                    print(f"✅ Contenu récupéré!")
                    print(f"   Titre: {content.get('titre', 'N/A')}")
                    print(f"   Type: {content.get('type', 'N/A')}")
                    print(f"   Date: {content.get('datePublication', 'N/A')}")
                    
                    # Analyser la structure
                    sections = content.get('sections', [])
                    print(f"   Nombre de sections: {len(sections)}")
                    
                    if sections:
                        print(f"\n📋 Structure de la convention:")
                        for i, section in enumerate(sections[:3], 1):  # Afficher les 3 premières sections
                            print(f"   {i}. Section: {section.get('titre', 'N/A')}")
                            
                            articles = section.get('articles', [])
                            if articles:
                                print(f"      Articles: {len(articles)}")
                                for j, article in enumerate(articles[:2], 1):  # Afficher les 2 premiers articles
                                    print(f"        {j}. Article {article.get('num', 'N/A')}: {article.get('titre', 'N/A')[:50]}...")
                    
                    # Sauvegarder le contenu pour analyse
                    with open(f"ccn_{idcc}_content.json", "w", encoding="utf-8") as f:
                        json.dump(content, f, ensure_ascii=False, indent=2)
                    print(f"\n💾 Contenu sauvegardé dans ccn_{idcc}_content.json")
                    
                    return content
                else:
                    print("❌ Impossible de récupérer le contenu")
            else:
                print("❌ Pas d'ID de convention trouvé")
        else:
            print(f"❌ Aucune convention trouvée pour l'IDCC {idcc}")
            
            # Essayer de lister quelques conventions pour voir ce qui est disponible
            print(f"\n🔍 Recherche de conventions disponibles...")
            result = await client.search_conventions()
            
            if result and result.get('results'):
                print(f"✅ {len(result['results'])} conventions trouvées:")
                for conv in result['results']:
                    print(f"   - IDCC: {conv.get('idcc', 'N/A')} | {conv.get('titre', 'N/A')[:60]}...")
    
    except Exception as e:
        print(f"❌ Erreur: {str(e)}")

async def main():
    """Fonction principale"""
    print("🚀 Démarrage des tests de récupération de vraies CCN...\n")
    
    await test_real_ccn()
    
    print("\n" + "=" * 60)
    print("🎯 Tests terminés")

if __name__ == "__main__":
    asyncio.run(main())
