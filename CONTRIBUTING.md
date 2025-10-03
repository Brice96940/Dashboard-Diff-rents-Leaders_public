# 🤝 Guide de Contribution

Merci de votre intérêt pour contribuer au Dashboard-Différents-Leaders !

## 📋 Types de Contributions

### ✅ Contributions Bienvenues
- 🐛 **Bug reports** : Signalement de problèmes
- 💡 **Feature requests** : Suggestions d'améliorations
- 📖 **Documentation** : Améliorations de la doc
- 🎨 **UI/UX** : Améliorations d'interface
- 🧪 **Tests** : Ajout de tests unitaires

### ⚠️ Restrictions
- Le code source complet n'est pas disponible publiquement
- Cette version démo a des fonctionnalités limitées
- Les contributions commerciales nécessitent un accord séparé

## 🚀 Comment Contribuer

### 1. Signaler un Bug
1. Vérifiez que le bug n'a pas déjà été signalé
2. Créez une nouvelle Issue avec :
   - Description claire du problème
   - Étapes pour reproduire
   - Environnement (OS, navigateur, version Python)
   - Screenshots si applicable

### 2. Proposer une Fonctionnalité
1. Ouvrez une Issue avec le tag "enhancement"
2. Décrivez clairement :
   - Le besoin / problème à résoudre
   - La solution proposée
   - Les alternatives considérées

### 3. Améliorer la Documentation
1. Fork le repository
2. Créez une branche : `git checkout -b improve-docs`
3. Effectuez vos modifications
4. Soumettez une Pull Request

## 📝 Standards de Code

### Pour la Version Démo
- **Python** : PEP 8 compliance
- **Docstrings** : Format Google
- **Type hints** : Obligatoires
- **Tests** : pytest pour toute nouvelle fonctionnalité

### Exemple de Code
```python
def process_demo_data(data: pd.DataFrame) -> pd.DataFrame:
    """
    Traite les données pour la démonstration.
    
    Args:
        data: DataFrame contenant les données brutes
        
    Returns:
        DataFrame traité pour affichage
        
    Raises:
        ValueError: Si les données sont vides
    """
    if data.empty:
        raise ValueError("Les données ne peuvent pas être vides")
    
    return data.head(100)  # Limitation démo
```

## 🔄 Processus de Pull Request

1. **Fork** le repository
2. **Créez** une branche pour votre fonctionnalité
3. **Commitez** vos changements avec des messages clairs
4. **Testez** vos modifications
5. **Soumettez** une Pull Request

### Template de PR
```markdown
## Description
Brève description des changements

## Type de changement
- [ ] Bug fix
- [ ] Nouvelle fonctionnalité
- [ ] Amélioration documentation
- [ ] Refactoring

## Tests
- [ ] Tests ajoutés/modifiés
- [ ] Tous les tests passent
- [ ] Testé manuellement

## Checklist
- [ ] Code respecte PEP 8
- [ ] Documentation mise à jour
- [ ] Pas de breaking changes
```

## 🏷️ Conventions de Nommage

### Branches
- `feature/nom-fonctionnalite`
- `bugfix/description-bug`
- `docs/amelioration-doc`
- `hotfix/correction-urgente`

### Commits
- `feat: ajouter nouvelle fonctionnalité`
- `fix: corriger bug dans l'import`
- `docs: mettre à jour README`
- `style: corriger formatage`
- `refactor: restructurer code`
- `test: ajouter tests unitaires`

## 🛡️ Code de Conduite

### Nos Engagements
- Environnement accueillant et inclusif
- Respect des différences d'opinion
- Focus sur ce qui est meilleur pour la communauté
- Empathie envers les autres membres

### Comportements Encouragés
- Utiliser un langage accueillant et inclusif
- Respecter les points de vue différents
- Accepter les critiques constructives
- Se concentrer sur ce qui est bon pour la communauté

### Comportements Inacceptables
- Langage ou imagerie sexualisés
- Trolling, commentaires insultants
- Harcèlement public ou privé
- Publication d'informations privées sans permission

## 📞 Contact

### Questions sur les Contributions
- 📧 **Email** : contribute@domain.com
- 💬 **Discussions** : GitHub Discussions
- 🐛 **Issues** : GitHub Issues

### Accès Version Complète
Pour contribuer à la version complète :
- 📧 **Email** : dev@domain.com
- 📋 **Inclure** : Expérience, motivations, disponibilité

## 🎁 Reconnaissance

### Contributeurs
Tous les contributeurs seront listés dans :
- README principal
- Section "Thanks" de l'application
- Release notes

### Récompenses
- Badge "Contributor" sur GitHub
- Accès early access aux nouvelles versions
- Mention dans la documentation officielle

## 📄 Licence des Contributions

En contribuant, vous acceptez que :
- Vos contributions soient sous licence MIT
- Brice96940 conserve les droits sur la version complète
- Attribution appropriée sera donnée

---

**Merci de contribuer au Dashboard-Différents-Leaders !** 🚀

© 2025 Brice96940. Tous droits réservés.