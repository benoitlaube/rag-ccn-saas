#!/usr/bin/env python3
"""
Test du RAG avec IA OpenAI
"""

import sys
import os
from pathlib import Path

# Ajouter le répertoire parent au path pour importer les modules
sys.path.append(str(Path(__file__).parent))

from backend.utils.simple_vector_db import get_vector_db
from backend.utils.ai_generator import ai_generator

def test_rag_with_ai():
    """Test du RAG avec génération IA"""
    print("🧠 Test du RAG avec IA OpenAI")
    print("=" * 50)
    
    # Vérifier la configuration OpenAI
    if not ai_generator.enabled:
        print("⚠️  OpenAI non configuré - test en mode fallback")
        print("   Ajoutez votre clé OpenAI dans .env :")
        print("   OPENAI_API_KEY=sk-votre_cle_openai")
        print()
    
    # Test de recherche
    vector_db = get_vector_db()
    
    # Questions de test
    test_questions = [
        "Quel est le salaire minimum pour un ouvrier en travaux publics ?",
        "Quelles sont les conditions de travail dans la métallurgie ?",
        "Comment fonctionne la formation continue dans le secteur de la santé ?"
    ]
    
    ccn_tests = [
        ("7001", "Travaux Publics"),
        ("6501", "Métallurgie"),
        ("0051", "FEHAP 51")
    ]
    
    for i, (idcc, ccn_name) in enumerate(ccn_tests):
        if i < len(test_questions):
            question = test_questions[i]
            print(f"\n🔍 Test {i+1}: {ccn_name} (IDCC: {idcc})")
            print(f"❓ Question: {question}")
            
            # Recherche
            results = vector_db.search(f"ccn_{idcc}", question, n_results=3)
            
            if results:
                print(f"✅ {len(results)} chunks trouvés")
                
                # Génération de réponse
                response = ai_generator.generate_response(
                    question=question,
                    context_chunks=results,
                    ccn_name=ccn_name
                )
                
                print(f"🤖 Réponse IA:")
                print(f"   {response[:200]}...")
                
                # Afficher les sources
                print(f"📚 Sources:")
                for j, result in enumerate(results[:2], 1):
                    content = result.get('content', '')[:100]
                    print(f"   {j}. {content}...")
            else:
                print("❌ Aucun résultat trouvé")
    
    print(f"\n🎯 Résumé:")
    if ai_generator.enabled:
        print("✅ RAG avec IA OpenAI fonctionnel")
        print("💡 Le système peut maintenant générer des réponses intelligentes")
    else:
        print("⚠️  Mode fallback activé")
        print("💡 Configurez OpenAI pour des réponses plus intelligentes")

if __name__ == "__main__":
    test_rag_with_ai()
