// Variables globales
let currentUser = null;
let selectedCCNs = [];

// Navigation mobile
const navToggle = document.getElementById('nav-toggle');
const navMenu = document.getElementById('nav-menu');

navToggle.addEventListener('click', () => {
    navMenu.classList.toggle('active');
});

// Fermer le menu mobile en cliquant sur un lien
document.querySelectorAll('.nav-link').forEach(link => {
    link.addEventListener('click', () => {
        navMenu.classList.remove('active');
    });
});

// Smooth scrolling pour les liens de navigation
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Gestion des modals
function showLoginModal() {
    document.getElementById('loginModal').style.display = 'block';
}

function showSignupModal() {
    document.getElementById('signupModal').style.display = 'block';
}

function closeModal(modalId) {
    document.getElementById(modalId).style.display = 'none';
}

// Fermer les modals en cliquant à l'extérieur
window.addEventListener('click', (event) => {
    if (event.target.classList.contains('modal')) {
        event.target.style.display = 'none';
    }
});

// Gestion des formulaires
document.getElementById('loginForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const email = document.getElementById('loginEmail').value;
    const password = document.getElementById('loginPassword').value;

    try {
        const response = await fetch('/api/auth/login', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ email, password })
        });

        if (response.ok) {
            const data = await response.json();
            currentUser = data.user;
            localStorage.setItem('token', data.access_token);
            closeModal('loginModal');
            showDashboard();
        } else {
            const error = await response.json();
            alert('Erreur de connexion: ' + error.detail);
        }
    } catch (error) {
        alert('Erreur de connexion: ' + error.message);
    }
});

document.getElementById('signupForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const name = document.getElementById('signupName').value;
    const email = document.getElementById('signupEmail').value;
    const password = document.getElementById('signupPassword').value;

    try {
        const response = await fetch('/api/auth/signup', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ name, email, password })
        });

        if (response.ok) {
            const data = await response.json();
            currentUser = data.user;
            localStorage.setItem('token', data.access_token);
            closeModal('signupModal');
            showDashboard();
        } else {
            const error = await response.json();
            alert('Erreur d\'inscription: ' + error.detail);
        }
    } catch (error) {
        alert('Erreur d\'inscription: ' + error.message);
    }
});

// Gestion des plans tarifaires
function selectPlan(ccnCount) {
    if (!currentUser) {
        showSignupModal();
        return;
    }

    // Simuler la sélection de CCN
    selectedCCNs = [];
    for (let i = 0; i < ccnCount; i++) {
        const ccnIds = ['7001', '6501', '0051', '0066', '0015', '7012'];
        if (ccnIds[i]) {
            selectedCCNs.push(ccnIds[i]);
        }
    }

    showCCNSelection();
}

// Afficher la sélection de CCN
function showCCNSelection() {
    const ccnData = {
        '7001': 'Travaux Publics',
        '6501': 'Métallurgie',
        '0051': 'FEHAP 51',
        '0066': 'FEHAP 66',
        '0015': 'Services Numériques',
        '7012': 'Centres Équestres'
    };

    const modal = document.createElement('div');
    modal.className = 'modal';
    modal.style.display = 'block';
    modal.innerHTML = `
        <div class="modal-content">
            <span class="close" onclick="this.parentElement.parentElement.remove()">&times;</span>
            <h2>Sélectionnez vos CCN</h2>
            <p>Choisissez ${selectedCCNs.length} convention(s) collective(s) :</p>
            <div class="ccn-selection">
                ${Object.entries(ccnData).map(([id, name]) => `
                    <label class="ccn-option">
                        <input type="checkbox" value="${id}" ${selectedCCNs.includes(id) ? 'checked' : ''}>
                        <span>${name}</span>
                    </label>
                `).join('')}
            </div>
            <div class="modal-buttons">
                <button class="btn-secondary" onclick="this.parentElement.parentElement.parentElement.remove()">Annuler</button>
                <button class="btn-primary" onclick="proceedToPayment()">Continuer vers le paiement</button>
            </div>
        </div>
    `;

    document.body.appendChild(modal);
}

// Procéder au paiement
async function proceedToPayment() {
    const selectedCCNs = Array.from(document.querySelectorAll('.ccn-selection input:checked')).map(input => input.value);
    
    if (selectedCCNs.length === 0) {
        alert('Veuillez sélectionner au moins une CCN');
        return;
    }

    try {
        const response = await fetch('/api/billing/create-checkout-session', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${localStorage.getItem('token')}`
            },
            body: JSON.stringify({
                ccn_ids: selectedCCNs,
                base_url: window.location.origin
            })
        });

        if (response.ok) {
            const data = await response.json();
            // Rediriger vers Stripe Checkout
            window.location.href = data.checkout_url;
        } else {
            const error = await response.json();
            alert('Erreur lors de la création de la session de paiement: ' + error.detail);
        }
    } catch (error) {
        alert('Erreur lors de la création de la session de paiement: ' + error.message);
    }
}

// Afficher le dashboard
function showDashboard() {
    // Masquer la page d'accueil
    document.getElementById('home').style.display = 'none';
    document.getElementById('features').style.display = 'none';
    document.getElementById('pricing').style.display = 'none';

    // Créer le dashboard
    const dashboard = document.createElement('div');
    dashboard.id = 'dashboard';
    dashboard.innerHTML = `
        <div class="dashboard-container">
            <div class="dashboard-header">
                <h1>Dashboard RAG CCN</h1>
                <div class="user-info">
                    <span>Bonjour, ${currentUser.name}</span>
                    <button onclick="logout()" class="btn-logout">Déconnexion</button>
                </div>
            </div>
            
            <div class="dashboard-content">
                <div class="dashboard-sidebar">
                    <div class="ccn-list">
                        <h3>Vos CCN</h3>
                        <div id="userCCNs">
                            <p>Chargement...</p>
                        </div>
                        <button onclick="showCCNSelection()" class="btn-add-ccn">Ajouter une CCN</button>
                    </div>
                </div>
                
                <div class="dashboard-main">
                    <div class="chat-container">
                        <div class="chat-header">
                            <h3>Assistant CCN</h3>
                            <select id="selectedCCN" onchange="updateChat()">
                                <option value="">Sélectionnez une CCN</option>
                            </select>
                        </div>
                        <div class="chat-messages" id="chatMessages">
                            <div class="message bot">
                                <i class="fas fa-robot"></i>
                                <div class="message-content">
                                    Bonjour ! Sélectionnez une convention collective pour commencer à poser vos questions.
                                </div>
                            </div>
                        </div>
                        <div class="chat-input">
                            <input type="text" id="chatInput" placeholder="Posez votre question..." onkeypress="handleChatKeyPress(event)">
                            <button onclick="sendMessage()" class="btn-send">
                                <i class="fas fa-paper-plane"></i>
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    `;

    document.body.appendChild(dashboard);
    loadUserCCNs();
}

// Charger les CCN de l'utilisateur
async function loadUserCCNs() {
    try {
        const response = await fetch('/api/user/ccns', {
            headers: {
                'Authorization': `Bearer ${localStorage.getItem('token')}`
            }
        });

        if (response.ok) {
            const data = await response.json();
            updateCCNList(data.ccns);
        }
    } catch (error) {
        console.error('Erreur lors du chargement des CCN:', error);
    }
}

// Mettre à jour la liste des CCN
function updateCCNList(ccns) {
    const ccnList = document.getElementById('userCCNs');
    const ccnSelect = document.getElementById('selectedCCN');
    
    const ccnData = {
        '7001': 'Travaux Publics',
        '6501': 'Métallurgie',
        '0051': 'FEHAP 51',
        '0066': 'FEHAP 66',
        '0015': 'Services Numériques',
        '7012': 'Centres Équestres'
    };

    ccnList.innerHTML = ccns.length > 0 ? 
        ccns.map(ccn => `<div class="ccn-item">${ccnData[ccn] || ccn}</div>`).join('') :
        '<p>Aucune CCN souscrite</p>';

    ccnSelect.innerHTML = '<option value="">Sélectionnez une CCN</option>' +
        ccns.map(ccn => `<option value="${ccn}">${ccnData[ccn] || ccn}</option>`).join('');
}

// Envoyer un message
async function sendMessage() {
    const input = document.getElementById('chatInput');
    const message = input.value.trim();
    const selectedCCN = document.getElementById('selectedCCN').value;

    if (!message) return;
    if (!selectedCCN) {
        alert('Veuillez sélectionner une CCN');
        return;
    }

    // Ajouter le message utilisateur
    addMessage(message, 'user');
    input.value = '';

    try {
        const response = await fetch('/api/chat/ask', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${localStorage.getItem('token')}`
            },
            body: JSON.stringify({
                idcc: selectedCCN,
                message: message
            })
        });

        if (response.ok) {
            const data = await response.json();
            addMessage(data.response, 'bot');
        } else {
            const error = await response.json();
            addMessage('Erreur: ' + error.detail, 'bot');
        }
    } catch (error) {
        addMessage('Erreur de connexion', 'bot');
    }
}

// Ajouter un message au chat
function addMessage(content, type) {
    const chatMessages = document.getElementById('chatMessages');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${type}`;
    
    messageDiv.innerHTML = type === 'user' ? 
        `<div class="message-content">${content}</div><i class="fas fa-user"></i>` :
        `<i class="fas fa-robot"></i><div class="message-content">${content}</div>`;

    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Gestion des touches du chat
function handleChatKeyPress(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
}

// Déconnexion
function logout() {
    localStorage.removeItem('token');
    currentUser = null;
    location.reload();
}

// Démo
function showDemo() {
    alert('Démo disponible après inscription !');
}

// Vérifier l'authentification au chargement
document.addEventListener('DOMContentLoaded', () => {
    const token = localStorage.getItem('token');
    if (token) {
        // Vérifier la validité du token
        fetch('/api/auth/me', {
            headers: {
                'Authorization': `Bearer ${token}`
            }
        })
        .then(response => {
            if (response.ok) {
                return response.json();
            }
            throw new Error('Token invalide');
        })
        .then(data => {
            currentUser = data;
            showDashboard();
        })
        .catch(() => {
            localStorage.removeItem('token');
        });
    }
});
