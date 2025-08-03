# Système de Gestion des Voitures - CarHome

## Description

Ce système permet de gérer une flotte de véhicules de location avec un système de filtrage avancé et des pages de détails dynamiques.

## Fonctionnalités

### Page de Liste des Voitures (`car.html`)
- **Barre de recherche** : Recherche par nom de modèle, marque ou description
- **Filtres avancés** :
  - Par marque
  - Par catégorie
  - Par prix (min/max)
  - Par type de carburant
  - Par transmission
- **Affichage dynamique** des véhicules avec leurs caractéristiques
- **Pagination** (12 véhicules par page)
- **Badges** pour les véhicules vedettes

### Page de Détails (`car-single.html`)
- **Informations complètes** du véhicule
- **Caractéristiques techniques** détaillées
- **Équipements** listés
- **Tarifs** (jour/semaine/mois)
- **Statut de disponibilité**
- **Véhicules similaires** recommandés

## Installation et Configuration

### 1. Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 2. Création des données de test
```bash
python manage.py populate_test_data
```

### 3. Création d'un superutilisateur (optionnel)
```bash
python manage.py createsuperuser
```

### 4. Lancement du serveur
```bash
python manage.py runserver
```

## Structure des Modèles

### Vehicle (Véhicule)
- **Informations de base** : marque, modèle, année, plaque
- **Caractéristiques techniques** : carburant, transmission, puissance
- **Tarifs** : prix journalier, hebdomadaire, mensuel
- **Équipements** : climatisation, GPS, Bluetooth, etc.
- **Statut** : disponible, loué, maintenance, etc.

### Brand (Marque)
- Nom de la marque
- Pays d'origine
- Logo (optionnel)

### Category (Catégorie)
- Nom de la catégorie
- Description
- Icône (optionnel)

## URLs

- `/` : Page d'accueil
- `/cars/` : Liste des véhicules avec filtres
- `/cars/<id>/` : Détails d'un véhicule spécifique

## Filtres Disponibles

### Filtres Principaux
- **Recherche textuelle** : modèle, marque, description
- **Marque** : sélection par marque
- **Catégorie** : sélection par type de véhicule
- **Prix** : fourchette de prix min/max

### Filtres Avancés
- **Type de carburant** : essence, diesel, hybride, électrique, GPL
- **Transmission** : manuelle, automatique, semi-automatique

## Fonctionnalités Avancées

### Système de Pagination
- 12 véhicules par page
- Navigation intuitive
- Conservation des filtres lors de la navigation

### Véhicules Similaires
- Recommandations basées sur la catégorie et la marque
- Affichage sur la page de détails

### Gestion des Images
- Images principales pour chaque véhicule
- Génération automatique d'images de test
- Support des images multiples

## Personnalisation

### Ajout de nouveaux filtres
1. Modifier la vue `car_list` dans `views.py`
2. Ajouter le paramètre dans le template `car.html`
3. Mettre à jour la logique de filtrage

### Modification de l'affichage
- Templates dans `templates/`
- Styles CSS dans `static/`
- JavaScript pour les interactions

## Maintenance

### Ajout de véhicules
- Via l'interface d'administration Django
- Via la commande de gestion `populate_test_data`

### Mise à jour des données
- Interface d'administration Django
- Commandes de gestion personnalisées

## Support

Pour toute question ou problème :
1. Vérifier les logs Django
2. Consulter la documentation Django
3. Contacter l'équipe de développement 