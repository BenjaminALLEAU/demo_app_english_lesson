# 🎓 English Training Platform

Application Streamlit pour l'entraînement à l'anglais avec 3 types d'exercices.

## 📁 Structure des fichiers

```
├── app.py                      # Application Streamlit principale
├── exercises_database.json     # Base de données des exercices
└── README.md                   # Ce fichier
```

## 🚀 Installation et lancement

### 1. Installer Streamlit (si ce n'est pas déjà fait)

```bash
pip install streamlit
```

### 2. Lancer l'application

```bash
streamlit run app.py
```

L'application s'ouvrira automatiquement dans votre navigateur à l'adresse : `http://localhost:8501`

## 📚 Structure de la base de données JSON

Le fichier `exercises_database.json` est organisé comme suit :

```json
{
  "automatization": {
    "category_key": {
      "name": "Nom de la catégorie",
      "level": "beginner|intermediate|advanced",
      "items": [
        {"start": "phrase de départ", "end": "phrase transformée"}
      ]
    }
  },
  "vocabulary": {
    "category_key": {
      "name": "Nom de la catégorie",
      "level": "beginner|intermediate|advanced",
      "items": [
        {"english": "mot anglais", "french": "mot français"}
      ]
    }
  },
  "sharp_smart": {
    "category_key": {
      "name": "Nom de la catégorie",
      "level": "beginner|intermediate|advanced",
      "items": [
        {"instruction": "instruction", "answer": "réponse attendue"}
      ]
    }
  }
}
```

## ➕ Ajouter de nouveaux exercices

Pour ajouter de nouveaux exercices, modifiez simplement le fichier `exercises_database.json` :

### Exemple : Ajouter une nouvelle catégorie de vocabulaire

```json
"beginner_weather": {
  "name": "Weather & Seasons",
  "level": "beginner",
  "items": [
    {"english": "Rain", "french": "Pluie"},
    {"english": "Sun", "french": "Soleil"},
    {"english": "Cloud", "french": "Nuage"}
  ]
}
```

### Exemple : Ajouter une nouvelle transformation grammaticale

```json
"advanced_passive": {
  "name": "Active → Passive Voice",
  "level": "advanced",
  "items": [
    {"start": "I write letters", "end": "Letters are written by me"},
    {"start": "She teaches English", "end": "English is taught by her"}
  ]
}
```

## ⚙️ Configuration

### Modifier le temps de réponse

Dans le fichier `app.py`, ligne 25 :

```python
TIMEOUT_SECONDS = 10  # Changez cette valeur (en secondes)
```

### Modifier le nombre de questions

- **Automatization** : 10 questions (modifiable ligne 62)
- **Vocabulary** : 10 questions (modifiable ligne 62)
- **Sharp'n'Smart** : 5 questions (modifiable ligne 60)

## 🎯 Types d'exercices disponibles

### 1. 🔄 AUTOMATIZATION (6 catégories)
- Present → Simple Past (Regular) - Beginner
- Present → Present Continuous - Beginner
- Present → Simple Past (Irregular) - Intermediate
- Present → Present Perfect - Intermediate
- Simple Past → Past Perfect - Intermediate
- Present → Future Perfect - Advanced

### 2. 📚 VOCABULARY (9 catégories)
- Family & Relations - Beginner
- Colors - Beginner
- Animals - Beginner
- Food - Beginner
- Body Parts - Beginner
- Emotions & Feelings - Intermediate
- Work & Professions - Intermediate
- Business & Economy - Advanced
- Science & Technology - Advanced

### 3. ⚡ SHARP'N'SMART (8 catégories)
- Ask if... (Direct Questions) - Beginner
- Tell me... (Direct Repetition) - Beginner
- Tell him... (Person Change) - Beginner
- Questions with Varied Tenses - Intermediate
- Negations & Transformations - Intermediate
- Indirect Questions - Intermediate
- Complex Reported Speech - Advanced
- Conditionals & Hypotheticals - Advanced

## 🔧 Fonctionnalités

✅ Timer de 10 secondes par question
✅ Barre de progression visuelle
✅ Feedback immédiat avec score
✅ Correction détaillée à la fin
✅ Navigation intuitive
✅ 3 niveaux de difficulté (Beginner, Intermediate, Advanced)
✅ Base de données facilement extensible

## 📝 Notes

- L'application utilise `@st.cache_data` pour charger efficacement la base de données
- Les exercices sont sélectionnés aléatoirement à chaque session
- Les réponses ne sont pas sensibles à la casse (majuscules/minuscules)
- Le timer se rafraîchit automatiquement toutes les 0.1 secondes

## 🐛 Dépannage

### L'application ne se lance pas
- Vérifiez que Streamlit est installé : `pip install streamlit`
- Vérifiez que le fichier `exercises_database.json` est dans le même dossier que `app.py`

### Le fichier JSON ne charge pas
- Vérifiez la syntaxe JSON (virgules, accolades, guillemets)
- Utilisez un validateur JSON en ligne pour vérifier le fichier

### Le timer ne fonctionne pas correctement
- Le timer utilise `time.sleep(0.1)` et `st.rerun()` pour se rafraîchir
- Cela peut être intensif en ressources sur des machines lentes

## 📧 Support

Pour toute question ou problème, contactez votre formateur IA !

---

**Version** : 1.0
**Dernière mise à jour** : Octobre 2025