from django.core.management.base import BaseCommand
from django.core.files.images import ImageFile
from CarHome.models import Brand, Category, Vehicle
import os

class Command(BaseCommand):
    help = 'Peuple la base de données avec des données de test pour les véhicules'

    def handle(self, *args, **options):
        self.stdout.write('Création des données de test...')
        
        # Création des marques
        brands_data = [
            {'name': 'Mercedes-Benz', 'country': 'Allemagne'},
            {'name': 'BMW', 'country': 'Allemagne'},
            {'name': 'Audi', 'country': 'Allemagne'},
            {'name': 'Volkswagen', 'country': 'Allemagne'},
            {'name': 'Renault', 'country': 'France'},
            {'name': 'Peugeot', 'country': 'France'},
            {'name': 'Citroën', 'country': 'France'},
            {'name': 'Toyota', 'country': 'Japon'},
            {'name': 'Honda', 'country': 'Japon'},
            {'name': 'Nissan', 'country': 'Japon'},
        ]
        
        brands = {}
        for brand_data in brands_data:
            brand, created = Brand.objects.get_or_create(
                name=brand_data['name'],
                defaults={'country': brand_data['country']}
            )
            brands[brand.name] = brand
            if created:
                self.stdout.write(f'Marque créée: {brand.name}')
        
        # Création des catégories
        categories_data = [
            {'name': 'Berline', 'description': 'Voitures de tourisme confortables'},
            {'name': 'SUV', 'description': 'Véhicules utilitaires sport'},
            {'name': 'Break', 'description': 'Voitures avec grand coffre'},
            {'name': 'Citadine', 'description': 'Petites voitures urbaines'},
            {'name': 'Cabriolet', 'description': 'Voitures décapotables'},
            {'name': 'Monospace', 'description': 'Véhicules familiaux spacieux'},
        ]
        
        categories = {}
        for category_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=category_data['name'],
                defaults={'description': category_data['description']}
            )
            categories[category.name] = category
            if created:
                self.stdout.write(f'Catégorie créée: {category.name}')
        
        # Création des véhicules
        vehicles_data = [
            {
                'brand': 'Mercedes-Benz',
                'category': 'Berline',
                'model_name': 'Classe C',
                'year': 2022,
                'license_plate': 'ABC-123',
                'fuel_type': 'essence',
                'transmission': 'automatique',
                'engine_size': 2.0,
                'power': 184,
                'seats': 5,
                'doors': 4,
                'daily_rate': 800,
                'weekly_rate': 5000,
                'monthly_rate': 18000,
                'description': 'Berline luxueuse avec toutes les options de confort modernes.',
                'features': ['Climatisation', 'GPS', 'Bluetooth', 'Sièges cuir'],
                'is_featured': True,
            },
            {
                'brand': 'BMW',
                'category': 'Berline',
                'model_name': 'Série 3',
                'year': 2021,
                'license_plate': 'DEF-456',
                'fuel_type': 'diesel',
                'transmission': 'automatique',
                'engine_size': 2.0,
                'power': 190,
                'seats': 5,
                'doors': 4,
                'daily_rate': 750,
                'weekly_rate': 4800,
                'monthly_rate': 17000,
                'description': 'Sportive et élégante, parfaite pour les trajets professionnels.',
                'features': ['Climatisation', 'GPS', 'Bluetooth'],
                'is_featured': False,
            },
            {
                'brand': 'Audi',
                'category': 'SUV',
                'model_name': 'Q5',
                'year': 2023,
                'license_plate': 'GHI-789',
                'fuel_type': 'hybride',
                'transmission': 'automatique',
                'engine_size': 2.0,
                'power': 204,
                'seats': 5,
                'doors': 5,
                'daily_rate': 900,
                'weekly_rate': 5800,
                'monthly_rate': 20000,
                'description': 'SUV premium avec technologie hybride pour une conduite écologique.',
                'features': ['Climatisation', 'GPS', 'Bluetooth', '4x4'],
                'is_featured': True,
            },
            {
                'brand': 'Toyota',
                'category': 'SUV',
                'model_name': 'RAV4',
                'year': 2022,
                'license_plate': 'JKL-012',
                'fuel_type': 'hybride',
                'transmission': 'automatique',
                'engine_size': 2.5,
                'power': 218,
                'seats': 5,
                'doors': 5,
                'daily_rate': 700,
                'weekly_rate': 4500,
                'monthly_rate': 16000,
                'description': 'SUV fiable et économique, idéal pour la famille.',
                'features': ['Climatisation', 'GPS', 'Bluetooth'],
                'is_featured': False,
            },
            {
                'brand': 'Renault',
                'category': 'Citadine',
                'model_name': 'Clio',
                'year': 2021,
                'license_plate': 'MNO-345',
                'fuel_type': 'essence',
                'transmission': 'manuelle',
                'engine_size': 1.0,
                'power': 90,
                'seats': 5,
                'doors': 5,
                'daily_rate': 300,
                'weekly_rate': 1800,
                'monthly_rate': 6500,
                'description': 'Citadine économique parfaite pour la ville.',
                'features': ['Climatisation', 'Bluetooth'],
                'is_featured': False,
            },
            {
                'brand': 'Peugeot',
                'category': 'Break',
                'model_name': '308 SW',
                'year': 2022,
                'license_plate': 'PQR-678',
                'fuel_type': 'diesel',
                'transmission': 'automatique',
                'engine_size': 1.5,
                'power': 130,
                'seats': 5,
                'doors': 5,
                'daily_rate': 500,
                'weekly_rate': 3200,
                'monthly_rate': 12000,
                'description': 'Break spacieux avec grand coffre pour les voyages.',
                'features': ['Climatisation', 'GPS', 'Bluetooth'],
                'is_featured': False,
            },
        ]
        
        for vehicle_data in vehicles_data:
            # Créer une image par défaut (placeholder)
            from django.core.files.base import ContentFile
            import io
            
            # Créer une image simple pour les tests
            from PIL import Image, ImageDraw, ImageFont
            
            # Créer une image 800x600 avec le nom du véhicule
            img = Image.new('RGB', (800, 600), color='#f0f0f0')
            draw = ImageDraw.Draw(img)
            
            # Ajouter du texte (simulation d'une image de voiture)
            try:
                # Essayer d'utiliser une police par défaut
                font = ImageFont.load_default()
            except:
                font = None
            
            text = f"{vehicle_data['brand']} {vehicle_data['model_name']}"
            bbox = draw.textbbox((0, 0), text, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            
            x = (800 - text_width) // 2
            y = (600 - text_height) // 2
            
            draw.text((x, y), text, fill='#333333', font=font)
            
            # Convertir en bytes
            img_io = io.BytesIO()
            img.save(img_io, format='JPEG')
            img_io.seek(0)
            
            vehicle, created = Vehicle.objects.get_or_create(
                license_plate=vehicle_data['license_plate'],
                defaults={
                    'brand': brands[vehicle_data['brand']],
                    'category': categories[vehicle_data['category']],
                    'model_name': vehicle_data['model_name'],
                    'year': vehicle_data['year'],
                    'fuel_type': vehicle_data['fuel_type'],
                    'transmission': vehicle_data['transmission'],
                    'engine_size': vehicle_data['engine_size'],
                    'power': vehicle_data['power'],
                    'seats': vehicle_data['seats'],
                    'doors': vehicle_data['doors'],
                    'daily_rate': vehicle_data['daily_rate'],
                    'weekly_rate': vehicle_data['weekly_rate'],
                    'monthly_rate': vehicle_data['monthly_rate'],
                    'description': vehicle_data['description'],
                    'is_featured': vehicle_data['is_featured'],
                    'mileage': 15000,
                    'air_conditioning': True,
                    'gps': True,
                    'bluetooth': True,
                }
            )
            
            if created:
                # Définir les fonctionnalités en utilisant la nouvelle méthode
                vehicle.set_features_list(vehicle_data['features'])
                vehicle.save()
                
                # Attacher l'image
                vehicle.main_image.save(
                    f"{vehicle_data['brand']}_{vehicle_data['model_name']}.jpg",
                    ContentFile(img_io.getvalue()),
                    save=True
                )
                self.stdout.write(f'Véhicule créé: {vehicle.full_name}')
        
        self.stdout.write(
            self.style.SUCCESS('Données de test créées avec succès!')
        ) 