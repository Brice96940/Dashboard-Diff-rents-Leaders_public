# 📊 Dashboard-Différents-Leaders (Version Publique)
**Tableau de bord professionnel multi-sources avec sécurité intégrée**  
© 2025 Brice96940. Tous droits réservés.

## 🌟 Fonctionnalités

### 📊 Dashboard Multi-Sources
- Import **Google Sheets**, **Excel**, **CSV**, **PDF**
- Traitement **d'images** avec OCR
- Visualisations **interactives** avec Plotly
- **Filtrage avancé** et recherche

### 🔒 Sécurité Intégrée
- **Authentification** multi-niveaux (Admin/User/Read-only)
- **Session management** avec timeout
- **Analytics** et monitoring d'usage
- **Protection DMCA** et copyright

### 📱 Mobile-First
- Interface **responsive** optimisée mobile
- **Navigation tactile** intuitive
- **Performance** optimisée pour 3G/4G

### 🚀 Déploiement Cloud
- **Streamlit Cloud** ready
- **HTTPS** sécurisé par défaut
- **Scalabilité** automatique

## 🛠️ Technologies

- **Frontend**: Streamlit + Plotly + CSS responsive
- **Backend**: Python 3.11+ + Pandas + OpenCV
- **Sécurité**: bcrypt + PyJWT + cryptography
- **Cloud**: Streamlit Cloud + GitHub CI/CD

## 📦 Installation

### Pré-requis
- Python 3.11+
- Compte Google Cloud (optionnel pour Google Sheets)
- Compte Streamlit Cloud (pour déploiement)

### Installation locale
```bash
git clone https://github.com/Brice96940/Dashboard-Differents-Leaders-Public.git
cd Dashboard-Differents-Leaders-Public
pip install -r requirements.txt
streamlit run app_demo.py
```

### Configuration
1. Copiez `config_template.toml` vers `config.toml`
2. Configurez vos paramètres dans `config.toml`
3. Pour Google Sheets: ajoutez vos credentials dans `secrets.toml`

## 🚀 Déploiement Streamlit Cloud

1. **Fork** ce repository
2. **Connectez** votre compte Streamlit Cloud
3. **Configurez** les secrets (voir `secrets_template.toml`)
4. **Déployez** automatiquement

## 📚 Documentation

- 📖 [Guide d'installation](docs/INSTALLATION.md)
- 🔧 [Configuration](docs/CONFIGURATION.md)
- 🚀 [Guide de déploiement](docs/DEPLOYMENT.md)
- 🔒 [Sécurité](docs/SECURITY.md)

## 🤝 Contribution

Les contributions sont les bienvenues ! Voir [CONTRIBUTING.md](CONTRIBUTING.md)

### Développement
```bash
# Cloner le repo
git clone https://github.com/Brice96940/Dashboard-Differents-Leaders-Public.git

# Installer les dépendances de dev
pip install -r requirements-dev.txt

# Lancer les tests
pytest tests/

# Lancer en mode développement
streamlit run app_demo.py --server.runOnSave true
```

## 📄 Licence

Ce projet est sous licence **MIT avec restrictions commerciales**.  
Voir [LICENSE](LICENSE) pour les détails complets.

### ✅ Autorisé
- Usage personnel et éducatif
- Contributions au projet
- Fork et modifications (avec attribution)

### ❌ Requiert permission
- Usage commercial
- Redistribution à des fins lucratives
- Suppression des mentions de copyright

## 🔒 Sécurité

Pour signaler une vulnérabilité de sécurité :
- 📧 Email: security@domain.com
- 🔒 Chiffrement: Utilisez notre clé GPG publique

## 📞 Contact

- **Développeur**: Brice96940
- **GitHub**: https://github.com/Brice96940
- **Email**: contact@domain.com

## ⭐ Support

Si ce projet vous aide :
- ⭐ **Star** le repository
- 🐛 **Signalez** les bugs via Issues
- 💡 **Proposez** des améliorations
- 📢 **Partagez** (avec attribution)

---

**Développé avec ❤️ et 🔒 par Brice96940**  
*Dashboard professionnel • Sécurité maximale • Mobile-first*