# Système d'Authentification - CarHome

## Description

Système d'authentification complet et professionnel pour la plateforme de location de véhicules, incluant login, register, profile et gestion des sessions.

## Fonctionnalités

### 🔐 Authentification
- **Connexion** : Interface moderne avec validation en temps réel
- **Inscription** : Formulaire complet avec validation des données
- **Déconnexion** : Sécurisée avec redirection automatique
- **Sessions** : Gestion automatique des sessions utilisateur

### 👤 Profil Utilisateur
- **Informations personnelles** : Prénom, nom, email, téléphone
- **Adresse** : Adresse complète, ville, code postal
- **Permis de conduire** : Numéro de permis pour les réservations
- **Photo de profil** : Upload et gestion d'images
- **Historique** : Réservations récentes de l'utilisateur

### 🚗 Intégration avec les Réservations
- **Vérification d'authentification** : Boutons de réservation adaptatifs
- **Redirection intelligente** : Retour à la page après connexion
- **Messages contextuels** : Notifications appropriées selon le statut

## Pages Créées

### 1. Login (`/login/`)
**Template** : `login.html`
- Design moderne avec Bootstrap
- Validation en temps réel
- Toggle de visibilité du mot de passe
- Messages d'erreur/succès
- Redirection intelligente avec paramètre `next`

**Fonctionnalités** :
- Authentification sécurisée
- Gestion des erreurs de connexion
- Interface responsive
- Effets visuels professionnels

### 2. Register (`/register/`)
**Template** : `register.html`
- Formulaire d'inscription complet
- Validation côté client et serveur
- Champs personnalisés pour la location
- Conditions d'utilisation
- Design en deux colonnes

**Champs inclus** :
- Informations de base (nom, prénom, email)
- Informations de contact (téléphone)
- Adresse complète
- Permis de conduire
- Sécurité (mots de passe)

### 3. Profile (`/profile/`)
**Template** : `profile.html`
- Interface en deux colonnes
- Sidebar avec informations utilisateur
- Formulaire de modification
- Historique des réservations
- Statistiques utilisateur

**Fonctionnalités** :
- Modification des informations personnelles
- Upload de photo de profil
- Affichage des réservations récentes
- Statistiques d'utilisation

## Modèles et Formulaires

### Modèle User Personnalisé
```python
class User(AbstractUser):
    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES, default='client')
    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    postal_code = models.CharField(max_length=10, blank=True, null=True)
    driving_license_number = models.CharField(max_length=50, blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
```

### Formulaires Personnalisés
- **UserRegistrationForm** : Inscription avec champs étendus
- **UserProfileForm** : Modification du profil
- Validation personnalisée
- Widgets Bootstrap intégrés

## URLs Configurées

```python
urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('profile/', views.profile_view, name='profile'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
]
```

## Sécurité

### 🔒 Mesures Implémentées
- **CSRF Protection** : Tous les formulaires protégés
- **Validation** : Côté client et serveur
- **Sessions sécurisées** : Gestion automatique
- **Redirection sécurisée** : Paramètre `next` validé
- **Mots de passe** : Hachage automatique par Django

### 🛡️ Bonnes Pratiques
- Validation des données d'entrée
- Protection contre les injections
- Gestion des erreurs appropriée
- Messages d'erreur informatifs
- Interface utilisateur sécurisée

## Intégration avec les Véhicules

### Boutons de Réservation Adaptatifs
```html
{% if user.is_authenticated %}
  <a href="#" class="btn btn-primary">Réserver maintenant</a>
{% else %}
  <a href="{% url 'login' %}?next={{ request.path }}" class="btn btn-outline-primary">
    Se connecter pour réserver
  </a>
{% endif %}
```

### Vérification de Disponibilité
- Statut du véhicule vérifié
- Messages appropriés selon le statut
- Interface adaptée à l'état de connexion

## Design et UX

### 🎨 Interface Moderne
- **Bootstrap 5** : Design responsive
- **Animations** : Effets hover et transitions
- **Icônes FontAwesome** : Interface intuitive
- **Couleurs cohérentes** : Palette professionnelle

### 📱 Responsive Design
- Adaptation mobile/tablette/desktop
- Formulaires optimisés pour tous les écrans
- Navigation intuitive
- Chargement rapide

### 🎯 Expérience Utilisateur
- **Feedback visuel** : Messages de succès/erreur
- **Validation en temps réel** : Erreurs immédiates
- **Navigation fluide** : Redirections intelligentes
- **Accessibilité** : Labels et ARIA appropriés

## Messages et Notifications

### Types de Messages
- **Succès** : Connexion, inscription, modification
- **Erreur** : Données invalides, échec de connexion
- **Information** : Instructions, conseils
- **Avertissement** : Champs requis, validations

### Gestion des Messages
```python
messages.success(request, 'Compte créé avec succès!')
messages.error(request, 'Nom d\'utilisateur ou mot de passe incorrect.')
```

## Configuration Requise

### 1. Settings Django
```python
# Ajouter dans settings.py
AUTH_USER_MODEL = 'CarHome.User'
LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'home'
LOGOUT_REDIRECT_URL = 'home'
```

### 2. Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Media Files
```python
# Configuration pour les images de profil
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
```

## Utilisation

### Pour les Utilisateurs
1. **Inscription** : Remplir le formulaire complet
2. **Connexion** : Utiliser nom d'utilisateur/mot de passe
3. **Profil** : Modifier les informations personnelles
4. **Réservation** : Accès automatique après connexion

### Pour les Développeurs
1. **Vérification d'authentification** : `@login_required`
2. **Messages** : `messages.success/error/info`
3. **Redirection** : `redirect('url_name')`
4. **Formulaires** : Utiliser les formulaires personnalisés

## Maintenance

### Ajout de Champs
1. Modifier le modèle `User`
2. Mettre à jour les formulaires
3. Créer une migration
4. Tester les templates

### Personnalisation
- Modifier les templates dans `templates/`
- Ajuster les styles CSS
- Personnaliser les messages
- Ajouter des validations

## Support

Pour toute question ou problème :
1. Vérifier les logs Django
2. Consulter la documentation Django Auth
3. Tester les formulaires manuellement
4. Vérifier les permissions de fichiers media 