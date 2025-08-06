#!/usr/bin/env python3
"""
Test de récupération d'une vraie CCN avec l'API Légifrance
"""

import asyncio
import json
from backend.utils.legifrance import legifrance_client

async def test_real_ccn():
    """Test de récupération d'une vraie CCN"""
    print("🎯 Test de récupération d'une vraie CCN")
    print("=" * 60)
    
    # Test avec l'IDCC 7012 (centres équestres) que nous avons vu dans les tests précédents
    idcc = "7012"
    print(f"🔍 Recherche de la CCN IDCC {idcc}...")
    
    try:
        # 1. Rechercher la convention par IDCC
        convention = await legifrance_client.get_convention_by_idcc(idcc)
        
        if convention:
            print(f"✅ Convention trouvée!")
            print(f"   ID: {convention.get('id', 'N/A')}")
            print(f"   Titre: {convention.get('titre', 'N/A')}")
            print(f"   IDCC: {convention.get('idcc', 'N/A')}")
            print(f"   Date: {convention.get('datePublication', 'N/A')}")
            
            # 2. Récupérer le contenu complet
            convention_id = convention.get('id')
            if convention_id:
                print(f"\n📄 Récupération du contenu complet...")
                content = await legifrance_client.get_convention_content(convention_id)
                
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
                        for i, section in enumerate(sections[:5], 1):  # Afficher les 5 premières sections
                            print(f"   {i}. Section: {section.get('titre', 'N/A')}")
                            
                            articles = section.get('articles', [])
                            if articles:
                                print(f"      Articles: {len(articles)}")
                                for j, article in enumerate(articles[:3], 1):  # Afficher les 3 premiers articles
                                    print(f"        {j}. Article {article.get('num', 'N/A')}: {article.get('titre', 'N/A')[:50]}...")
                            
                            if i >= 5:  # Limiter l'affichage
                                print(f"   ... et {len(sections) - 5} autres sections")
                                break
                    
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
            result = await legifrance_client.search_conventions(page_size=5)
            
            if result and result.get('results'):
                print(f"✅ {len(result['results'])} conventions trouvées:")
                for conv in result['results']:
                    print(f"   - IDCC: {conv.get('idcc', 'N/A')} | {conv.get('titre', 'N/A')[:60]}...")
    
    except Exception as e:
        print(f"❌ Erreur: {str(e)}")

async def test_multiple_idcc():
    """Test avec plusieurs IDCC connus"""
    print("\n" + "=" * 60)
    print("🔍 Test avec plusieurs IDCC")
    print("=" * 60)
    
    # IDCC connus à tester
    idcc_list = ["7012", "184", "0016", "0015", "0001"]
    
    for idcc in idcc_list:
        print(f"\n🔍 Test IDCC {idcc}...")
        try:
            convention = await legifrance_client.get_convention_by_idcc(idcc)
            if convention:
                print(f"   ✅ Trouvé: {convention.get('titre', 'N/A')[:50]}...")
            else:
                print(f"   ❌ Non trouvé")
        except Exception as e:
            print(f"   ❌ Erreur: {str(e)}")

async def main():
    """Fonction principale"""
    print("🚀 Démarrage des tests de récupération de vraies CCN...\n")
    
    # Test principal
    await test_real_ccn()
    
    # Test multiple IDCC
    await test_multiple_idcc()
    
    print("\n" + "=" * 60)
    print("🎯 Tests terminés")

if __name__ == "__main__":
    asyncio.run(main())
