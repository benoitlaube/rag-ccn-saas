#!/usr/bin/env python3
"""
Script de démarrage du frontend RAG CCN
"""

import http.server
import socketserver
import os
import webbrowser
from pathlib import Path
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Handler HTTP personnalisé pour servir le frontend"""
    
    def end_headers(self):
        # Ajouter les headers CORS
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
        super().end_headers()
    
    def do_OPTIONS(self):
        # Gérer les requêtes OPTIONS pour CORS
        self.send_response(200)
        self.end_headers()

def start_frontend_server():
    """Démarre le serveur frontend"""
    # Configuration
    frontend_port = int(os.getenv("FRONTEND_PORT", "3000"))
    frontend_dir = Path("frontend")
    
    # Vérifier que le dossier frontend existe
    if not frontend_dir.exists():
        print("❌ Dossier frontend non trouvé")
        print("   Création d'un frontend basique...")
        create_basic_frontend()
    
    # Changer vers le dossier frontend
    os.chdir(frontend_dir)
    
    # Créer le serveur
    with socketserver.TCPServer(("", frontend_port), CustomHTTPRequestHandler) as httpd:
        print("🚀 Démarrage du frontend RAG CCN...")
        print(f"   📍 URL: http://localhost:{frontend_port}")
        print(f"   📁 Dossier: {frontend_dir.absolute()}")
        
        # Ouvrir le navigateur
        try:
            webbrowser.open(f"http://localhost:{frontend_port}")
        except:
            pass
        
        print("   ✅ Serveur démarré. Appuyez sur Ctrl+C pour arrêter.")
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 Arrêt du serveur frontend")

def create_basic_frontend():
    """Crée un frontend basique pour le développement"""
    frontend_dir = Path("frontend")
    frontend_dir.mkdir(exist_ok=True)
    
    # Créer le fichier HTML principal
    html_content = """<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>RAG CCN - Conventions Collectives</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        
        .container {
            background: white;
            border-radius: 20px;
            padding: 40px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            text-align: center;
            max-width: 500px;
            width: 90%;
        }
        
        h1 {
            color: #333;
            margin-bottom: 20px;
            font-size: 2.5em;
        }
        
        .subtitle {
            color: #666;
            margin-bottom: 30px;
            font-size: 1.2em;
        }
        
        .status {
            background: #f8f9fa;
            border-radius: 10px;
            padding: 20px;
            margin: 20px 0;
        }
        
        .status h3 {
            color: #28a745;
            margin-bottom: 10px;
        }
        
        .api-link {
            display: inline-block;
            background: #007bff;
            color: white;
            padding: 12px 24px;
            text-decoration: none;
            border-radius: 8px;
            margin: 10px;
            transition: background 0.3s;
        }
        
        .api-link:hover {
            background: #0056b3;
        }
        
        .docs-link {
            background: #28a745;
        }
        
        .docs-link:hover {
            background: #1e7e34;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🎯 RAG CCN</h1>
        <p class="subtitle">Système RAG pour les Conventions Collectives</p>
        
        <div class="status">
            <h3>✅ Frontend opérationnel</h3>
            <p>Le serveur frontend est démarré et fonctionne correctement.</p>
        </div>
        
        <div>
            <a href="http://localhost:8000/docs" class="api-link docs-link" target="_blank">
                📚 Documentation API
            </a>
            <a href="http://localhost:8000/health" class="api-link" target="_blank">
                🔍 Health Check
            </a>
        </div>
        
        <div style="margin-top: 30px; color: #666; font-size: 0.9em;">
            <p>🚧 Frontend en cours de développement</p>
            <p>L'interface utilisateur complète sera bientôt disponible.</p>
        </div>
    </div>
</body>
</html>"""
    
    with open(frontend_dir / "index.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    
    print("✅ Frontend basique créé")

if __name__ == "__main__":
    start_frontend_server() 