# TP GameForge - Document de Livraison

**Nom :** [Votre Nom]  
**Prénom :** [Votre Prénom]  
**Date :** [Date de soumission]

---

## 1. Traçabilité des fichiers modifiés

### Backend - Configuration

#### `gameforge/settings.py`
- **Rôle** : Configuration principale du projet Django
- **Modifications effectuées** :
  - Ajout des apps `accounts` et `games` dans `INSTALLED_APPS`
  - Configuration des templates avec répertoire `templates/`
  - Configuration des fichiers statiques et media
  - Ajout de la configuration Hugging Face API token
  - Configuration des URLs de login/logout
- **Justification** : Nécessaire pour intégrer les nouvelles applications et configurer l'environnement
- **Commit** : [Référence commit]

#### `gameforge/urls.py`
- **Rôle** : Routage principal de l'application
- **Modifications effectuées** :
  - Inclusion des URLs de l'app `accounts`
  - Inclusion des URLs de l'app `games`
  - Configuration du serving des fichiers media en développement
- **Justification** : Organiser le routage par application
- **Commit** : [Référence commit]

---

### App Accounts - Authentification

#### `accounts/models.py`
- **Rôle** : Modèles de données pour l'authentification
- **Modifications effectuées** : Utilisation du modèle User de Django (pas de modification nécessaire)
- **Justification** : Le modèle User intégré suffit pour nos besoins

#### `accounts/forms.py`
- **Rôle** : Formulaires d'authentification
- **Modifications effectuées** :
  - Création de `SignUpForm` avec champs personnalisés
  - Création de `LoginForm` avec styling Bootstrap
- **Justification** : Personnaliser l'apparence des formulaires d'authentification
- **Commit** : [Référence commit]

#### `accounts/views.py`
- **Rôle** : Vues d'authentification
- **Modifications effectuées** :
  - `signup_view` : Inscription des utilisateurs
  - `login_view` : Connexion des utilisateurs
  - `logout_view` : Déconnexion des utilisateurs
- **Justification** : Gérer le cycle de vie d'authentification
- **Commit** : [Référence commit]

#### `accounts/urls.py`
- **Rôle** : Routage de l'app accounts
- **Modifications effectuées** :
  - Routes pour signup, login, logout
- **Justification** : Organiser les URLs d'authentification
- **Commit** : [Référence commit]

---

### App Games - Fonctionnalité principale

#### `games/models.py`
- **Rôle** : Modèles de données pour les jeux
- **Modifications effectuées** :
  - Modèle `Game` : Stocke les informations complètes du jeu
  - Modèle `Character` : Personnages liés à un jeu
  - Modèle `Location` : Lieux liés à un jeu
  - Modèle `Favorite` : Relation many-to-many entre User et Game
- **Justification** : Structure de données pour stocker les jeux générés
- **Commit** : [Référence commit]

#### `games/utils.py`
- **Rôle** : Fonctions utilitaires pour l'API Hugging Face
- **Modifications effectuées** :
  - `query_text_generation` : Appel API pour Mistral-7B-Instruct
  - `query_image_generation` : Appel API pour Stable Diffusion XL
  - `generate_with_retry` : Gestion des retry en cas d'échec
- **Justification** : Abstraire les appels API Hugging Face
- **Commit** : [Référence commit]

#### `games/services.py`
- **Rôle** : Logique métier de génération de jeux par IA
- **Modifications effectuées** :
  - `generate_universe` : Génère la description de l'univers
  - `generate_story` : Génère le scénario en 3 actes
  - `generate_characters` : Génère 2-4 personnages
  - `generate_locations` : Génère 3-5 lieux
  - `generate_presentation` : Génère le pitch deck
  - `generate_character_image` : Génère l'image d'un personnage
  - `generate_environment_image` : Génère l'image d'un environnement
  - `create_complete_game` : Orchestre toute la génération
- **Justification** : Centraliser la logique de génération IA
- **Commit** : [Référence commit]

#### `games/forms.py`
- **Rôle** : Formulaires de l'app games
- **Modifications effectuées** :
  - `GameCreationForm` : Formulaire de création de jeu
  - `GameVisibilityForm` : Formulaire pour toggle public/privé
- **Justification** : Valider et styliser les entrées utilisateur
- **Commit** : [Référence commit]

#### `games/views.py`
- **Rôle** : Vues de l'application games
- **Modifications effectuées** :
  - `home` : Liste des jeux publics avec recherche
  - `dashboard` : Tableau de bord utilisateur
  - `create_game` : Création guidée de jeu
  - `explore` : Mode exploration aléatoire
  - `game_detail` : Détail complet d'un jeu
  - `toggle_favorite` : AJAX pour ajouter/retirer des favoris
  - `favorites` : Liste des jeux favoris
  - `toggle_visibility` : Changer public/privé
  - `delete_game` : Supprimer un jeu
- **Justification** : Gérer toutes les interactions utilisateur
- **Commit** : [Référence commit]

#### `games/urls.py`
- **Rôle** : Routage de l'app games
- **Modifications effectuées** :
  - Routes pour toutes les vues games
- **Justification** : Organiser les URLs de l'app
- **Commit** : [Référence commit]

#### `games/admin.py`
- **Rôle** : Configuration de l'interface admin Django
- **Modifications effectuées** :
  - Enregistrement des modèles Game, Character, Location, Favorite
  - Configuration de l'affichage dans l'admin
- **Justification** : Faciliter la gestion via l'admin Django
- **Commit** : [Référence commit]

---

### Templates

#### `templates/base.html`
- **Rôle** : Template de base avec navigation
- **Modifications effectuées** :
  - Intégration de Bootstrap 5
  - Barre de navigation responsive
  - Gestion des messages Django
  - Footer
- **Justification** : Layout cohérent pour toute l'application
- **Commit** : [Référence commit]

#### `accounts/templates/accounts/login.html`
- **Rôle** : Page de connexion
- **Modifications effectuées** : Formulaire de login stylisé
- **Commit** : [Référence commit]

#### `accounts/templates/accounts/signup.html`
- **Rôle** : Page d'inscription
- **Modifications effectuées** : Formulaire d'inscription stylisé
- **Commit** : [Référence commit]

#### `games/templates/games/home.html`
- **Rôle** : Page d'accueil
- **Modifications effectuées** : Liste des jeux publics avec recherche
- **Commit** : [Référence commit]

#### `games/templates/games/dashboard.html`
- **Rôle** : Tableau de bord utilisateur
- **Modifications effectuées** : Liste des jeux de l'utilisateur avec actions
- **Commit** : [Référence commit]

#### `games/templates/games/create.html`
- **Rôle** : Page de création de jeu
- **Modifications effectuées** : Formulaire de création guidée
- **Commit** : [Référence commit]

#### `games/templates/games/explore.html`
- **Rôle** : Mode exploration
- **Modifications effectuées** : Page de génération aléatoire
- **Commit** : [Référence commit]

#### `games/templates/games/detail.html`
- **Rôle** : Page de détail d'un jeu
- **Modifications effectuées** : Affichage complet du jeu (univers, scénario, personnages, lieux, images)
- **Commit** : [Référence commit]

#### `games/templates/games/favorites.html`
- **Rôle** : Page des favoris
- **Modifications effectuées** : Liste des jeux favoris de l'utilisateur
- **Commit** : [Référence commit]

---

### Fichiers statiques

#### `static/css/style.css`
- **Rôle** : Styles CSS personnalisés
- **Modifications effectuées** :
  - Styles pour les cards de jeux
  - Animations et transitions
  - Styles pour le loading modal
  - Responsive design
- **Justification** : Améliorer l'apparence de l'application
- **Commit** : [Référence commit]

#### `static/js/main.js`
- **Rôle** : JavaScript pour interactions
- **Modifications effectuées** :
  - Fonction `showLoadingModal` pour afficher le loader
  - Fonction `toggleFavorite` pour AJAX favoris
  - Gestion CSRF token
  - Confirmation de suppression
- **Justification** : Améliorer l'expérience utilisateur
- **Commit** : [Référence commit]

---

### Fichiers de configuration

#### `requirements.txt`
- **Rôle** : Liste des dépendances Python
- **Modifications effectuées** : Ajout de toutes les librairies nécessaires
- **Justification** : Faciliter l'installation

#### `env.example`
- **Rôle** : Template pour variables d'environnement
- **Modifications effectuées** : Ajout du token Hugging Face
- **Justification** : Guider la configuration

#### `.gitignore`
- **Rôle** : Fichiers à ignorer par Git
- **Modifications effectuées** : Ignorer `.env`, `db.sqlite3`, `__pycache__`, etc.
- **Justification** : Ne pas commiter les fichiers sensibles

#### `README.md`
- **Rôle** : Documentation du projet
- **Modifications effectuées** : Documentation complète du projet
- **Justification** : Faciliter la prise en main

---

## 2. Ma contribution au projet

### Objectifs pris en charge

- [x] Système d'authentification complet
- [x] Création de jeux par formulaire guidé
- [x] Génération IA complète (texte + images)
- [x] Mode exploration aléatoire
- [x] Tableau de bord utilisateur
- [x] Système de favoris
- [x] Toggle public/privé
- [x] Barre de recherche
- [x] Interface responsive
- [x] Loading modals

### Tâches réalisées

1. **Configuration Django** : Setup complet du projet avec 2 apps
2. **Modèles de données** : 4 modèles (Game, Character, Location, Favorite)
3. **Intégration IA** : Connexion à Hugging Face avec 2 modèles différents
4. **Interface utilisateur** : 8 templates HTML + CSS/JS
5. **Logique métier** : Services de génération IA complexes
6. **AJAX** : Système de favoris sans rechargement de page

### Résultat obtenu

Application fonctionnelle permettant de :
- Créer un compte et se connecter
- Générer des concepts de jeux complets par IA
- Gérer ses créations (public/privé, suppression)
- Favoriser des jeux
- Rechercher parmi les jeux publics
- Explorer des générations aléatoires

---

## 3. Intégration avec le reste du projet

### Connexions entre composantes

```
User (Django Auth)
    ↓
accounts app ← authentification → games app
    ↓                                  ↓
templates/                         templates/
    ↓                                  ↓
static/ (CSS/JS communs)
    ↓
API Hugging Face
```

### Dépendances principales

- **accounts → games** : Les vues games nécessitent l'authentification
- **games.models → Django User** : ForeignKey sur Game et Favorite
- **games.services → games.utils** : Services utilisent les utils API
- **templates → static** : Templates chargent les CSS/JS
- **views → services** : Views appellent les services pour la génération

### Tables de base de données

- `auth_user` (Django built-in)
- `games_game` (avec FK vers auth_user)
- `games_character` (avec FK vers games_game)
- `games_location` (avec FK vers games_game)
- `games_favorite` (avec FK vers auth_user et games_game)

### Étapes pour faire fonctionner le projet

1. **Installation** :
```bash
pip install -r requirements.txt
```

2. **Configuration** :
```bash
cp env.example .env
# Éditer .env et ajouter HUGGINGFACE_API_TOKEN
```

3. **Base de données** :
```bash
python manage.py makemigrations
python manage.py migrate
```

4. **Superuser (optionnel)** :
```bash
python manage.py createsuperuser
```

5. **Lancement** :
```bash
python manage.py runserver
```

---

## 4. Validation

### Cas de test réalisés

#### Test 1 : Inscription
- **Étapes** : Aller sur /accounts/signup/, remplir le formulaire, soumettre
- **Résultat attendu** : Compte créé, redirection vers home
- **Résultat obtenu** : ✅ OK

#### Test 2 : Connexion
- **Étapes** : Aller sur /accounts/login/, entrer identifiants, soumettre
- **Résultat attendu** : Connecté, redirection vers home
- **Résultat obtenu** : ✅ OK

#### Test 3 : Création de jeu guidée
- **Étapes** : Aller sur /create/, remplir formulaire, générer
- **Résultat attendu** : Jeu créé avec tous les éléments (univers, story, personnages, lieux, images)
- **Résultat obtenu** : ✅ OK (prend 2-5 minutes)

#### Test 4 : Mode exploration
- **Étapes** : Aller sur /explore/, cliquer sur "Générer"
- **Résultat attendu** : Jeu aléatoire créé
- **Résultat obtenu** : ✅ OK

#### Test 5 : Favoris
- **Étapes** : Sur la page détail, cliquer sur "Ajouter aux favoris"
- **Résultat attendu** : Favori ajouté sans rechargement
- **Résultat obtenu** : ✅ OK

#### Test 6 : Toggle visibilité
- **Étapes** : Sur dashboard, cliquer sur bouton lock/unlock
- **Résultat attendu** : Jeu passe de public à privé ou vice-versa
- **Résultat obtenu** : ✅ OK

#### Test 7 : Recherche
- **Étapes** : Sur home, entrer un terme de recherche
- **Résultat attendu** : Filtrage des jeux
- **Résultat obtenu** : ✅ OK

#### Test 8 : Suppression
- **Étapes** : Sur dashboard, cliquer sur supprimer
- **Résultat attendu** : Confirmation puis suppression
- **Résultat obtenu** : ✅ OK

---

## 5. Retours et améliorations

### Difficultés rencontrées

1. **API Hugging Face** :
   - Problème : Temps de réponse variable (parfois timeout)
   - Solution : Augmentation du timeout à 120s pour les images

2. **Parsing des réponses IA** :
   - Problème : Format de réponse parfois incohérent
   - Solution : Fallbacks avec valeurs par défaut

3. **Génération d'images** :
   - Problème : Images parfois de qualité variable
   - Solution : Prompts très détaillés avec style artistique

### Limites actuelles

1. **Performance** : La génération complète prend 2-5 minutes
2. **Pas de rate limiting** : Un utilisateur peut générer autant de jeux qu'il veut
3. **Pas de cache** : Chaque génération appelle l'API (coût)
4. **Images stockées localement** : Pas de CDN

### Pistes d'amélioration

1. **Performance** :
   - Utiliser Celery pour génération asynchrone
   - Progress bar en temps réel avec WebSockets
   - Cache des résultats similaires

2. **Fonctionnalités** :
   - Export PDF des fiches de jeu
   - Système de likes/commentaires
   - Tags et catégories avancées
   - Partage sur réseaux sociaux

3. **Technique** :
   - Migration vers PostgreSQL pour production
   - Déploiement sur Heroku/Railway
   - Tests unitaires et d'intégration
   - CI/CD avec GitHub Actions

4. **UI/UX** :
   - Animations plus fluides
   - Mode sombre
   - Tutoriel interactif
   - Prévisualisation avant génération

---

## 6. Conclusion

Le projet GameForge a été implémenté avec succès, répondant à tous les critères obligatoires du TP et intégrant le bonus "favoris". L'application permet de générer des concepts de jeux complets grâce à l'IA de manière intuitive et ergonomique.

Les principales réussites :
- Intégration complète de 2 modèles IA différents
- Interface utilisateur moderne et responsive
- Système complet de gestion de projets
- Code organisé et maintenable

Points d'apprentissage :
- Intégration d'APIs externes dans Django
- Gestion de processus longs avec feedback utilisateur
- Organisation d'un projet Django multi-apps
- Utilisation avancée de Bootstrap et JavaScript

---

**Signature** : [Votre signature]  
**Date** : [Date]

