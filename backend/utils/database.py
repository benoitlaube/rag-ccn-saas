import json
import os
from typing import Dict, List, Optional
from datetime import datetime
import uuid
from pathlib import Path

class JSONDatabase:
    """Base de données simple basée sur JSON pour le développement"""
    
    def __init__(self, db_path: str = "./data/db"):
        self.db_path = Path(db_path)
        self.db_path.mkdir(parents=True, exist_ok=True)
        
        # Fichiers de base de données
        self.users_file = self.db_path / "users.json"
        self.ccn_file = self.db_path / "ccn.json"
        self.subscriptions_file = self.db_path / "subscriptions.json"
        self.conversations_file = self.db_path / "conversations.json"
        self.messages_file = self.db_path / "messages.json"
        
        # Initialiser les fichiers s'ils n'existent pas
        self._init_files()
    
    def _init_files(self):
        """Initialise les fichiers JSON s'ils n'existent pas"""
        files = [
            (self.users_file, []),
            (self.ccn_file, []),
            (self.subscriptions_file, []),
            (self.conversations_file, []),
            (self.messages_file, [])
        ]
        
        for file_path, default_data in files:
            if not file_path.exists():
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(default_data, f, indent=2, default=str)
    
    def _read_json(self, file_path: Path) -> List[Dict]:
        """Lit un fichier JSON"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []
    
    def _write_json(self, file_path: Path, data: List[Dict]):
        """Écrit dans un fichier JSON"""
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, default=str)
    
    # Méthodes pour les utilisateurs
    def create_user(self, user_data: Dict) -> Dict:
        """Crée un nouvel utilisateur"""
        users = self._read_json(self.users_file)
        
        # Vérifier si l'email existe déjà
        if any(user["email"] == user_data["email"] for user in users):
            raise ValueError("Email déjà utilisé")
        
        user_data["id"] = str(uuid.uuid4())
        user_data["created_at"] = datetime.utcnow().isoformat()
        user_data["updated_at"] = datetime.utcnow().isoformat()
        user_data["is_active"] = True
        user_data["subscribed_ccns"] = []
        
        users.append(user_data)
        self._write_json(self.users_file, users)
        return user_data
    
    def get_user_by_email(self, email: str) -> Optional[Dict]:
        """Récupère un utilisateur par email"""
        users = self._read_json(self.users_file)
        for user in users:
            if user["email"] == email:
                return user
        return None
    
    def get_user_by_id(self, user_id: str) -> Optional[Dict]:
        """Récupère un utilisateur par ID"""
        users = self._read_json(self.users_file)
        for user in users:
            if user["id"] == user_id:
                return user
        return None
    
    def update_user(self, user_id: str, update_data: Dict) -> Optional[Dict]:
        """Met à jour un utilisateur"""
        users = self._read_json(self.users_file)
        for i, user in enumerate(users):
            if user["id"] == user_id:
                users[i].update(update_data)
                users[i]["updated_at"] = datetime.utcnow().isoformat()
                self._write_json(self.users_file, users)
                return users[i]
        return None
    
    # Méthodes pour les CCN
    def create_ccn(self, ccn_data: Dict) -> Dict:
        """Crée une nouvelle CCN"""
        ccn_list = self._read_json(self.ccn_file)
        
        # Vérifier si l'IDCC existe déjà
        if any(ccn["idcc"] == ccn_data["idcc"] for ccn in ccn_list):
            raise ValueError("IDCC déjà utilisé")
        
        ccn_data["id"] = str(uuid.uuid4())
        ccn_data["created_at"] = datetime.utcnow().isoformat()
        ccn_data["updated_at"] = datetime.utcnow().isoformat()
        
        ccn_list.append(ccn_data)
        self._write_json(self.ccn_file, ccn_list)
        return ccn_data
    
    def get_ccn_by_idcc(self, idcc: str) -> Optional[Dict]:
        """Récupère une CCN par IDCC"""
        ccn_list = self._read_json(self.ccn_file)
        for ccn in ccn_list:
            if ccn["idcc"] == idcc:
                return ccn
        return None
    
    def get_all_ccn(self) -> List[Dict]:
        """Récupère toutes les CCN"""
        return self._read_json(self.ccn_file)
    
    def delete_ccn(self, idcc: str) -> bool:
        """Supprime une CCN"""
        ccn_list = self._read_json(self.ccn_file)
        for i, ccn in enumerate(ccn_list):
            if ccn["idcc"] == idcc:
                del ccn_list[i]
                self._write_json(self.ccn_file, ccn_list)
                return True
        return False

# Instance globale de la base de données
_db_instance = None

def get_db() -> JSONDatabase:
    """Retourne l'instance de la base de données"""
    global _db_instance
    if _db_instance is None:
        db_path = os.getenv("DB_PATH", "./data/db")
        _db_instance = JSONDatabase(db_path)
    return _db_instance

def init_db():
    """Initialise la base de données"""
    get_db() 