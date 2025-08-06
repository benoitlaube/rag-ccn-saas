import time
"""
Base de données vectorielle simplifiée (sans ChromaDB)
Pour le développement et les tests
"""

import json
import os
from typing import List, Dict, Any, Optional
from loguru import logger
import hashlib

class SimpleVectorDB:
    """Base de données vectorielle simplifiée pour le développement"""
    
    def __init__(self, db_path: str = "./data/vector_db"):
        self.db_path = db_path
        self.collections_path = os.path.join(db_path, "collections")
        self.embeddings_path = os.path.join(db_path, "embeddings")
        
        # Créer les dossiers s'ils n'existent pas
        os.makedirs(self.collections_path, exist_ok=True)
        os.makedirs(self.embeddings_path, exist_ok=True)
    
    def _get_collection_file(self, collection_name: str) -> str:
        """Retourne le chemin du fichier de collection"""
        return os.path.join(self.collections_path, f"{collection_name}.json")
    
    def _get_embeddings_file(self, collection_name: str) -> str:
        """Retourne le chemin du fichier d'embeddings"""
        return os.path.join(self.embeddings_path, f"{collection_name}_embeddings.json")
    
    def create_collection(self, collection_name: str) -> bool:
        """Crée une nouvelle collection"""
        try:
            collection_file = self._get_collection_file(collection_name)
            
            if not os.path.exists(collection_file):
                collection_data = {
                    "name": collection_name,
                    "metadata": {},
                    "count": 0,
                    "created_at": str(os.path.getctime(collection_file) if os.path.exists(collection_file) else time.time())
                }
                
                with open(collection_file, 'w', encoding='utf-8') as f:
                    json.dump(collection_data, f, ensure_ascii=False, indent=2)
                
                # Créer le fichier d'embeddings vide
                embeddings_file = self._get_embeddings_file(collection_name)
                with open(embeddings_file, 'w', encoding='utf-8') as f:
                    json.dump([], f, ensure_ascii=False, indent=2)
                
                logger.info(f"Collection '{collection_name}' créée avec succès")
                return True
            else:
                logger.info(f"Collection '{collection_name}' existe déjà")
                return True
                
        except Exception as e:
            logger.error(f"Erreur lors de la création de la collection: {str(e)}")
            return False
    
    def get_collection(self, collection_name: str) -> Optional[Dict[str, Any]]:
        """Récupère une collection"""
        try:
            collection_file = self._get_collection_file(collection_name)
            
            if os.path.exists(collection_file):
                with open(collection_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                return None
                
        except Exception as e:
            logger.error(f"Erreur lors de la récupération de la collection: {str(e)}")
            return None
    
    def add_chunks(self, collection_name: str, chunks: List[Dict[str, Any]]) -> bool:
        """Ajoute des chunks à une collection"""
        try:
            collection_file = self._get_collection_file(collection_name)
            embeddings_file = self._get_embeddings_file(collection_name)
            
            # Charger la collection
            if os.path.exists(collection_file):
                with open(collection_file, 'r', encoding='utf-8') as f:
                    collection_data = json.load(f)
            else:
                collection_data = {
                    "name": collection_name,
                    "metadata": {},
                    "count": 0,
                    "created_at": str(time.time())
                }
            
            # Charger les embeddings existants
            if os.path.exists(embeddings_file):
                with open(embeddings_file, 'r', encoding='utf-8') as f:
                    embeddings_data = json.load(f)
            else:
                embeddings_data = []
            
            # Ajouter les nouveaux chunks
            for chunk in chunks:
                # Générer un ID unique basé sur le contenu
                content_hash = hashlib.md5(chunk.get('content', '').encode()).hexdigest()
                chunk_id = f"{collection_name}_{content_hash}"
                
                # Créer l'embedding simplifié (simulation)
                embedding = {
                    "id": chunk_id,
                    "content": chunk.get('content', ''),
                    "metadata": chunk.get('metadata', {}),
                    "embedding": [0.1] * 384,  # Embedding simulé de 384 dimensions
                    "created_at": str(time.time())
                }
                
                embeddings_data.append(embedding)
            
            # Mettre à jour la collection
            collection_data["count"] = len(embeddings_data)
            collection_data["updated_at"] = str(time.time())
            
            # Sauvegarder
            with open(collection_file, 'w', encoding='utf-8') as f:
                json.dump(collection_data, f, ensure_ascii=False, indent=2)
            
            with open(embeddings_file, 'w', encoding='utf-8') as f:
                json.dump(embeddings_data, f, ensure_ascii=False, indent=2)
            
            logger.info(f"{len(chunks)} chunks ajoutés à la collection '{collection_name}'")
            return True
            
        except Exception as e:
            logger.error(f"Erreur lors de l'ajout des chunks: {str(e)}")
            return False
    
    def search(self, collection_name: str, query: str, n_results: int = 5) -> List[Dict[str, Any]]:
        """Recherche dans une collection (simulation simple)"""
        try:
            embeddings_file = self._get_embeddings_file(collection_name)
            
            if not os.path.exists(embeddings_file):
                return []
            
            with open(embeddings_file, 'r', encoding='utf-8') as f:
                embeddings_data = json.load(f)
            
            # Recherche simple basée sur les mots-clés
            query_lower = query.lower()
            results = []
            
            for embedding in embeddings_data:
                content = embedding.get('content', '').lower()
                if query_lower in content:
                    results.append({
                        "id": embedding.get('id'),
                        "content": embedding.get('content'),
                        "metadata": embedding.get('metadata'),
                        "distance": 0.1  # Distance simulée
                    })
            
            # Trier par pertinence (simulation)
            results.sort(key=lambda x: len(x['content']))
            
            return results[:n_results]
            
        except Exception as e:
            logger.error(f"Erreur lors de la recherche: {str(e)}")
            return []
    
    def delete_collection(self, collection_name: str) -> bool:
        """Supprime une collection"""
        try:
            collection_file = self._get_collection_file(collection_name)
            embeddings_file = self._get_embeddings_file(collection_name)
            
            if os.path.exists(collection_file):
                os.remove(collection_file)
            
            if os.path.exists(embeddings_file):
                os.remove(embeddings_file)
            
            logger.info(f"Collection '{collection_name}' supprimée")
            return True
            
        except Exception as e:
            logger.error(f"Erreur lors de la suppression de la collection: {str(e)}")
            return False
    
    def list_collections(self) -> List[str]:
        """Liste toutes les collections"""
        try:
            collections = []
            for filename in os.listdir(self.collections_path):
                if filename.endswith('.json'):
                    collection_name = filename[:-5]  # Enlever .json
                    collections.append(collection_name)
            return collections
            
        except Exception as e:
            logger.error(f"Erreur lors de la liste des collections: {str(e)}")
            return []
    
    def get_collection_stats(self, collection_name: str) -> Optional[Dict[str, Any]]:
        """Récupère les statistiques d'une collection"""
        try:
            collection = self.get_collection(collection_name)
            if collection:
                return {
                    "name": collection.get('name'),
                    "count": collection.get('count', 0),
                    "created_at": collection.get('created_at'),
                    "updated_at": collection.get('updated_at')
                }
            return None
            
        except Exception as e:
            logger.error(f"Erreur lors de la récupération des stats: {str(e)}")
            return None

# Instance globale
simple_vector_db = SimpleVectorDB()

# Fonctions de compatibilité avec l'ancienne API
def get_vector_db():
    """Retourne l'instance de la base vectorielle"""
    return simple_vector_db

def init_vector_db():
    """Initialise la base vectorielle"""
    return simple_vector_db

def create_collection(collection_name: str) -> bool:
    """Crée une collection"""
    return simple_vector_db.create_collection(collection_name)

def add_chunks(collection_name: str, chunks: List[Dict[str, Any]]) -> bool:
    """Ajoute des chunks à une collection"""
    return simple_vector_db.add_chunks(collection_name, chunks)

def search(collection_name: str, query: str, n_results: int = 5) -> List[Dict[str, Any]]:
    """Recherche dans une collection"""
    return simple_vector_db.search(collection_name, query, n_results)

def delete_collection(collection_name: str) -> bool:
    """Supprime une collection"""
    return simple_vector_db.delete_collection(collection_name)

def list_collections() -> List[str]:
    """Liste toutes les collections"""
    return simple_vector_db.list_collections()

def get_collection_stats(collection_name: str) -> Optional[Dict[str, Any]]:
    """Récupère les statistiques d'une collection"""
    return simple_vector_db.get_collection_stats(collection_name)
