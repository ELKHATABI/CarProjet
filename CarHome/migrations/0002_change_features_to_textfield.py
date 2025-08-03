# Generated manually to convert features field from JSONField to TextField

from django.db import migrations, models
import json

def convert_features_json_to_text(apps, schema_editor):
    """Convertit les données JSON en texte séparé par des virgules"""
    Vehicle = apps.get_model('CarHome', 'Vehicle')
    
    for vehicle in Vehicle.objects.all():
        if vehicle.features:
            # Si features contient du JSON, le convertir en texte
            try:
                if isinstance(vehicle.features, list):
                    # Si c'est déjà une liste, la convertir en texte
                    vehicle.features = ', '.join(vehicle.features)
                elif isinstance(vehicle.features, str):
                    # Si c'est une chaîne JSON, la parser puis convertir
                    try:
                        features_list = json.loads(vehicle.features)
                        if isinstance(features_list, list):
                            vehicle.features = ', '.join(features_list)
                    except json.JSONDecodeError:
                        # Si ce n'est pas du JSON valide, garder tel quel
                        pass
                vehicle.save()
            except Exception as e:
                print(f"Erreur lors de la conversion des features pour le véhicule {vehicle.id}: {e}")

def convert_features_text_to_json(apps, schema_editor):
    """Convertit le texte en JSON (pour rollback)"""
    Vehicle = apps.get_model('CarHome', 'Vehicle')
    
    for vehicle in Vehicle.objects.all():
        if vehicle.features:
            # Convertir le texte en liste JSON
            features_list = [feature.strip() for feature in vehicle.features.split(',') if feature.strip()]
            vehicle.features = json.dumps(features_list)
            vehicle.save()

class Migration(migrations.Migration):

    dependencies = [
        ('CarHome', '0001_initial'),
    ]

    operations = [
        # Étape 1: Ajouter un nouveau champ TextField temporaire
        migrations.AddField(
            model_name='vehicle',
            name='features_text',
            field=models.TextField(blank=True, help_text='Entrez les fonctionnalités séparées par des virgules (ex: Climatisation, GPS, Bluetooth)'),
        ),
        
        # Étape 2: Convertir les données
        migrations.RunPython(convert_features_json_to_text, convert_features_text_to_json),
        
        # Étape 3: Supprimer l'ancien champ JSONField
        migrations.RemoveField(
            model_name='vehicle',
            name='features',
        ),
        
        # Étape 4: Renommer le nouveau champ
        migrations.RenameField(
            model_name='vehicle',
            old_name='features_text',
            new_name='features',
        ),
    ] 