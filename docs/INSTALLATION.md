# 📦 Installation Guide

## Version de Démonstration Publique

Cette version de démonstration présente les fonctionnalités de base du Dashboard-Différents-Leaders.

### Pré-requis
- Python 3.11 ou supérieur
- pip (gestionnaire de packages Python)
- Navigateur web moderne

### Installation Rapide

1. **Cloner le repository**
```bash
git clone https://github.com/Brice96940/Dashboard-Differents-Leaders-Public.git
cd Dashboard-Differents-Leaders-Public
```

2. **Créer un environnement virtuel (recommandé)**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Lancer l'application**
```bash
streamlit run app_demo.py
```

5. **Ouvrir dans le navigateur**
L'application s'ouvrira automatiquement sur `http://localhost:8501`

## Fonctionnalités de la Version Démo

### ✅ Inclus dans la démo
- Dashboard avec données factices
- Import de fichiers CSV et Excel basique
- Visualisations Plotly interactives
- Interface responsive mobile
- Navigation par onglets

### 🔒 Nécessite la version complète
- Authentification et sécurité
- Import Google Sheets avec API
- Traitement PDF et OCR
- Import d'images avec reconnaissance de texte
- Analytics et monitoring utilisateur
- Gestion de projets avancée
- Export multi-format avancé
- Déploiement sécurisé en production

## Accès à la Version Complète

Pour accéder à la version complète avec toutes les fonctionnalités :

📧 **Contact** : contact@domain.com  
🏢 **Indiquez** : Nom, organisation, usage prévu  
⚡ **Réponse** : Sous 24-48h

### Licences Disponibles

1. **Licence Éducative** : Gratuite pour usage académique
2. **Licence Entreprise** : Usage commercial avec support
3. **Licence Développeur** : Accès au code source complet

## Problèmes Courants

### Erreur d'installation
```bash
# Mettre à jour pip
pip install --upgrade pip

# Installer avec cache disabled si problème
pip install --no-cache-dir -r requirements.txt
```

### Port déjà utilisé
```bash
# Lancer sur un autre port
streamlit run app_demo.py --server.port 8502
```

### Dépendances manquantes
```bash
# Installation manuelle des packages principaux
pip install streamlit pandas plotly
```

## Support

- 📖 Documentation : [docs/](docs/)
- 🐛 Issues : GitHub Issues
- 💬 Discussions : GitHub Discussions
- 📧 Support direct : support@domain.com

© 2025 Brice96940. Tous droits réservés.