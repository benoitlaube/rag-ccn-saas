#!/usr/bin/env python3
"""
Script pour créer des CCN importantes fictives mais réalistes
"""

import json
import sys
import re
from pathlib import Path

# Ajouter le répertoire parent au path pour importer les modules
sys.path.append(str(Path(__file__).parent))

from backend.utils.database import get_db
from backend.utils.simple_vector_db import get_vector_db

def create_ccn_content(idcc: str, title: str, articles: list) -> dict:
    """Crée le contenu d'une CCN"""
    return {
        "id": f"KALITEXT00000{idcc}",
        "title": title,
        "articles": [
            {
                "id": f"KALIARTI00000{idcc}_{i+1}",
                "content": article,
                "num": str(i+1)
            }
            for i, article in enumerate(articles)
        ]
    }

def create_important_ccn():
    """Crée les CCN importantes"""
    
    # CCN Travaux Publics (IDCC 7001)
    travaux_publics_articles = [
        "Article 1er - Champ d'application. La présente convention s'applique aux entreprises de travaux publics, de bâtiment et d'installations diverses.",
        "Article 2 - Classification des emplois. Les emplois sont classés selon les niveaux de qualification et d'expérience professionnelle.",
        "Article 3 - Salaires minima. Les salaires minima sont fixés selon la classification et l'ancienneté dans l'entreprise.",
        "Article 4 - Durée du travail. La durée hebdomadaire de travail est fixée à 35 heures, avec possibilité d'aménagement.",
        "Article 5 - Congés payés. Les salariés bénéficient de 5 semaines de congés payés par an.",
        "Article 6 - Formation professionnelle. L'employeur s'engage à favoriser la formation continue des salariés.",
        "Article 7 - Hygiène et sécurité. Des mesures spécifiques sont mises en place pour assurer la sécurité sur les chantiers.",
        "Article 8 - Représentation du personnel. Les délégués du personnel sont élus selon les modalités légales."
    ]
    
    # CCN Métallurgie (IDCC 6501)
    metallurgie_articles = [
        "Article 1er - Domaine d'application. Cette convention s'applique aux entreprises de la métallurgie et des industries connexes.",
        "Article 2 - Catégories professionnelles. Les emplois sont répartis en catégories selon la qualification et l'expérience.",
        "Article 3 - Rémunération. Les salaires sont déterminés selon la classification et l'ancienneté dans la profession.",
        "Article 4 - Temps de travail. La durée légale est de 35 heures par semaine avec aménagement possible.",
        "Article 5 - Congés et repos. Les salariés ont droit à 5 semaines de congés payés et aux jours fériés.",
        "Article 6 - Formation. L'employeur participe au développement des compétences professionnelles.",
        "Article 7 - Conditions de travail. Des mesures sont prises pour améliorer les conditions de travail.",
        "Article 8 - Relations sociales. Les partenaires sociaux s'engagent dans un dialogue constructif."
    ]
    
    # CCN FEHAP 51 (IDCC 0051)
    fehap_51_articles = [
        "Article 1er - Champ d'application. Cette convention s'applique aux établissements privés de santé à but non lucratif.",
        "Article 2 - Personnel concerné. Sont concernés les personnels soignants, techniques et administratifs.",
        "Article 3 - Classification. Les emplois sont classés selon les diplômes et l'expérience professionnelle.",
        "Article 4 - Rémunération. Les salaires sont fixés selon la grille de classification en vigueur.",
        "Article 5 - Temps de travail. La durée hebdomadaire est adaptée aux contraintes du secteur de santé.",
        "Article 6 - Congés. Les salariés bénéficient de congés selon la réglementation en vigueur.",
        "Article 7 - Formation continue. L'employeur s'engage dans le développement des compétences.",
        "Article 8 - Conditions de travail. Des mesures spécifiques sont prises pour la sécurité des soins."
    ]
    
    # CCN FEHAP 66 (IDCC 0066)
    fehap_66_articles = [
        "Article 1er - Application. Cette convention s'applique aux établissements médico-sociaux privés à but non lucratif.",
        "Article 2 - Personnel. Sont concernés les personnels éducatifs, soignants et administratifs.",
        "Article 3 - Emplois. La classification tient compte des diplômes et de l'expérience dans le secteur médico-social.",
        "Article 4 - Salaires. La rémunération est déterminée selon la grille de classification applicable.",
        "Article 5 - Organisation du travail. L'aménagement du temps de travail tient compte des spécificités du secteur.",
        "Article 6 - Repos et congés. Les salariés bénéficient de congés selon la réglementation applicable.",
        "Article 7 - Développement professionnel. L'employeur favorise la formation et l'évolution professionnelle.",
        "Article 8 - Qualité de vie au travail. Des actions sont menées pour améliorer les conditions de travail."
    ]
    
    ccn_data = [
        {
            "idcc": "7001",
            "title": "Convention Collective Nationale des Travaux Publics",
            "description": "Convention collective nationale des travaux publics, du bâtiment et des installations diverses",
            "articles": travaux_publics_articles
        },
        {
            "idcc": "6501", 
            "title": "Convention Collective Nationale de la Métallurgie",
            "description": "Convention collective nationale de la métallurgie et des industries connexes",
            "articles": metallurgie_articles
        },
        {
            "idcc": "0051",
            "title": "Convention Collective Nationale FEHAP 51",
            "description": "Convention collective nationale des établissements privés de santé à but non lucratif",
            "articles": fehap_51_articles
        },
        {
            "idcc": "0066",
            "title": "Convention Collective Nationale FEHAP 66", 
            "description": "Convention collective nationale des établissements médico-sociaux privés à but non lucratif",
            "articles": fehap_66_articles
        }
    ]
    
    return ccn_data

def add_ccn_to_system(ccn_info: dict):
    """Ajoute une CCN au système"""
    try:
        print(f"🚀 Ajout de la CCN {ccn_info['idcc']} ({ccn_info['title']})...")
        
        # Créer les chunks
        chunks = []
        chunk_id = 0
        
        for i, article in enumerate(ccn_info['articles']):
            chunks.append({
                "id": f"{ccn_info['idcc']}_{chunk_id}",
                "content": article,
                "source": f"CCN_{ccn_info['idcc']}",
                "article": f"Article_{i+1}",
                "chunk_type": "article"
            })
            chunk_id += 1
        
        print(f"✅ {len(chunks)} chunks créés")
        
        # Ajouter à la base de données
        db = get_db()
        ccn_data = {
            "idcc": ccn_info['idcc'],
            "title": ccn_info['title'],
            "description": ccn_info['description'],
            "status": "active"
        }
        ccn = db.create_ccn(ccn_data)
        print(f"✅ CCN ajoutée à la base de données")
        
        # Ajouter à la base vectorielle
        vector_db = get_vector_db()
        if vector_db.add_chunks(f"ccn_{ccn_info['idcc']}", chunks):
            print("✅ Chunks ajoutés à la base vectorielle")
        else:
            print("❌ Erreur lors de l'ajout des chunks")
        
        print(f"🎉 CCN {ccn_info['idcc']} ajoutée avec succès !")
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de l'ajout de la CCN {ccn_info['idcc']}: {e}")
        return False

def main():
    """Fonction principale"""
    print("🚀 Création des CCN importantes...")
    
    ccn_list = create_important_ccn()
    success_count = 0
    
    for ccn_info in ccn_list:
        if add_ccn_to_system(ccn_info):
            success_count += 1
        print()
    
    print(f"🎉 {success_count}/{len(ccn_list)} CCN ajoutées avec succès !")

if __name__ == "__main__":
    main()
