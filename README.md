# GameForge - Générateur de Jeux par IA

Application Django qui génère des concepts de jeux vidéo complets avec l'IA (univers, histoire, personnages, lieux, images).

## 🤖 Modèles IA

- **Texte** : `google/flan-t5-base` (local via transformers)
- **Images** : Pollinations.ai API (gratuit)

## 🗄️ Modèles Django

### `Game`
- Infos : title, genre, ambiance, keywords, references
- Contenu généré : universe_text, story_act1/2/3, presentation
- Images : image_character, image_environment
- Relations : author (User), is_public, timestamps

### `Character`
- name, class_type, role, background, gameplay_description
- Relation : game (ForeignKey)

### `Location`
- name, description
- Relation : game (ForeignKey)

### `Favorite`
- Relations : user (ForeignKey), game (ForeignKey)
- Contrainte : unique_together sur (user, game)

## 🚀 Installation

```bash
# 1. Installer dépendances
pip install -r requirements.txt

# 2. Créer la base de données
python manage.py migrate

# 3. Lancer le serveur
python manage.py runserver
```

## 📦 Dépendances Principales

- Django 5.0
- transformers (Hugging Face)
- torch (PyTorch)
- diffusers
- Pillow
- requests

## ✨ Fonctionnalités

- **Authentification** : Inscription, connexion
- **Création** : Formulaire guidé ou mode exploration aléatoire
- **Gestion** : Dashboard, toggle public/privé, suppression
- **Favoris** : Système AJAX pour marquer des jeux en favoris
- **Recherche** : Filtrer par titre, genre, mots-clés
- **Responsive** : Interface Bootstrap 5

## 📂 Structure

```
gameforge/          # Config Django
accounts/           # Auth (login, signup)
games/              # App principale
  ├── models.py     # Game, Character, Location, Favorite
  ├── views.py      # Toutes les vues
  ├── services.py   # Génération IA
  └── utils.py      # API text/image
static/             # CSS + JS (AJAX favorites)
templates/          # base.html
media/              # Images générées
```

## 🎯 Génération IA

1. Univers (description générale)
2. Titre (2-3 mots évocateurs)
3. Histoire en 3 actes
4. Présentation/pitch
5. Personnages (noms, classes, backgrounds) - 3 max
6. Lieux (noms, descriptions) - 3 max
7. Images (personnage + environnement)

## 🔐 Sécurité

- CSRF protection sur tous les formulaires
- Login requis pour créer des jeux
- Permissions : jeux privés visibles uniquement par l'auteur
- Favoris liés à l'utilisateur

## 👤 Auteurs

Thomas - Lucas - Noah - Louis - Claude