import chromadb
import os
from typing import List, Dict, Optional
from pathlib import Path
import json
from sentence_transformers import SentenceTransformer
import numpy as np

class VectorDatabase:
    """Gestionnaire de base de données vectorielle avec ChromaDB"""
    
    def __init__(self, db_path: str = "./data/vector_db"):
        self.db_path = Path(db_path)
        self.db_path.mkdir(parents=True, exist_ok=True)
        
        # Initialiser ChromaDB
        self.client = chromadb.PersistentClient(path=str(self.db_path))
        
        # Modèle d'embedding
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        
        # Collection par CCN
        self.collections = {}
    
    def get_or_create_collection(self, idcc: str):
        """Récupère ou crée une collection pour une CCN"""
        collection_name = f"ccn_{idcc}"
        
        if collection_name not in self.collections:
            try:
                self.collections[collection_name] = self.client.get_collection(collection_name)
            except:
                self.collections[collection_name] = self.client.create_collection(
                    name=collection_name,
                    metadata={"idcc": idcc, "type": "convention_collective"}
                )
        
        return self.collections[collection_name]
    
    def add_chunks(self, idcc: str, chunks: List[Dict]):
        """Ajoute des chunks à la base vectorielle"""
        collection = self.get_or_create_collection(idcc)
        
        if not chunks:
            return
        
        # Préparer les données
        ids = []
        documents = []
        metadatas = []
        
        for chunk in chunks:
            chunk_id = f"{idcc}_{chunk['article_id']}_{chunk['chunk_index']}"
            ids.append(chunk_id)
            documents.append(chunk['content'])
            metadatas.append({
                'idcc': idcc,
                'article_id': chunk['article_id'],
                'article_title': chunk['article_title'],
                'chunk_index': chunk['chunk_index'],
                'total_chunks': chunk['total_chunks'],
                **chunk.get('metadata', {})
            })
        
        # Ajouter à la collection
        collection.add(
            ids=ids,
            documents=documents,
            metadatas=metadatas
        )
        
        print(f"Ajouté {len(chunks)} chunks pour la CCN {idcc}")
    
    def search(self, idcc: str, query: str, n_results: int = 5) -> List[Dict]:
        """Recherche dans une CCN spécifique"""
        collection = self.get_or_create_collection(idcc)
        
        results = collection.query(
            query_texts=[query],
            n_results=n_results
        )
        
        # Formater les résultats
        formatted_results = []
        if results['documents'] and results['documents'][0]:
            for i, doc in enumerate(results['documents'][0]):
                formatted_results.append({
                    'content': doc,
                    'metadata': results['metadatas'][0][i],
                    'distance': results['distances'][0][i] if 'distances' in results else None
                })
        
        return formatted_results
    
    def delete_ccn(self, idcc: str):
        """Supprime une CCN de la base vectorielle"""
        collection_name = f"ccn_{idcc}"
        
        if collection_name in self.collections:
            del self.collections[collection_name]
        
        try:
            self.client.delete_collection(collection_name)
            print(f"CCN {idcc} supprimée de la base vectorielle")
        except:
            print(f"CCN {idcc} non trouvée dans la base vectorielle")
    
    def get_collection_stats(self, idcc: str) -> Dict:
        """Récupère les statistiques d'une collection"""
        collection = self.get_or_create_collection(idcc)
        
        try:
            count = collection.count()
            return {
                'idcc': idcc,
                'chunk_count': count,
                'collection_name': f"ccn_{idcc}"
            }
        except:
            return {
                'idcc': idcc,
                'chunk_count': 0,
                'collection_name': f"ccn_{idcc}"
            }
    
    def list_collections(self) -> List[str]:
        """Liste toutes les collections CCN"""
        collections = self.client.list_collections()
        ccn_collections = []
        
        for collection in collections:
            if collection.name.startswith('ccn_'):
                idcc = collection.name.replace('ccn_', '')
                ccn_collections.append(idcc)
        
        return ccn_collections

# Instance globale de la base vectorielle
_vector_db_instance = None

def get_vector_db() -> VectorDatabase:
    """Retourne l'instance de la base vectorielle"""
    global _vector_db_instance
    if _vector_db_instance is None:
        db_path = os.getenv("VECTOR_DB_PATH", "./data/vector_db")
        _vector_db_instance = VectorDatabase(db_path)
    return _vector_db_instance

def init_vector_db():
    """Initialise la base vectorielle"""
    get_vector_db() 