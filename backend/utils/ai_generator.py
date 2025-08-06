import openai
import os
from typing import List, Dict
from loguru import logger

class AIGenerator:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        if self.api_key:
            openai.api_key = self.api_key
            self.enabled = True
            logger.info("OpenAI API configurée")
        else:
            self.enabled = False
            logger.warning("OpenAI API non configurée - mode recherche simple")

    def generate_response(self, question: str, context_chunks: List[Dict], ccn_name: str) -> str:
        """Génère une réponse basée sur les chunks de contexte"""
        
        if not self.enabled:
            return self._fallback_response(question, context_chunks, ccn_name)
        
        try:
            # Préparer le contexte
            context_text = self._prepare_context(context_chunks)
            
            # Prompt pour l'IA
            system_prompt = f"""Tu es un expert en conventions collectives françaises, spécialement pour la {ccn_name}.
            
            Tu dois répondre aux questions des utilisateurs en te basant UNIQUEMENT sur les informations fournies dans le contexte.
            
            Règles importantes :
            1. Réponds UNIQUEMENT avec les informations du contexte fourni
            2. Si l'information n'est pas dans le contexte, dis-le clairement
            3. Sois précis et cite les articles pertinents
            4. Réponds en français de manière professionnelle
            5. Structure ta réponse de manière claire
            6. N'invente JAMAIS d'informations
            
            Contexte de la {ccn_name} :
            {context_text}"""
            
            user_prompt = f"Question de l'utilisateur : {question}"
            
            # Appel à l'API OpenAI
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                max_tokens=500,
                temperature=0.3
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            logger.error(f"Erreur OpenAI: {e}")
            return self._fallback_response(question, context_chunks, ccn_name)
    
    def _prepare_context(self, chunks: List[Dict]) -> str:
        """Prépare le contexte à partir des chunks"""
        context_parts = []
        for i, chunk in enumerate(chunks, 1):
            content = chunk.get('content', '')
            article_id = chunk.get('id', f'Chunk {i}')
            context_parts.append(f"Article {article_id}:\n{content}\n")
        
        return "\n".join(context_parts)
    
    def _fallback_response(self, question: str, chunks: List[Dict], ccn_name: str) -> str:
        """Réponse de fallback sans OpenAI"""
        if not chunks:
            return f"Désolé, je n'ai pas trouvé d'informations pertinentes dans la {ccn_name} pour répondre à votre question : '{question}'. Veuillez reformuler votre question ou contacter le support."
        
        # Réponse simple basée sur le premier chunk
        first_chunk = chunks[0]
        content = first_chunk.get('content', '')
        
        return f"""Basé sur la {ccn_name}, voici les informations pertinentes :

{content[:300]}...

Pour une réponse plus précise et détaillée, veuillez configurer l'API OpenAI dans les variables d'environnement."""

# Instance globale
ai_generator = AIGenerator()
