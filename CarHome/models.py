from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone
import uuid
from decimal import Decimal


class User(AbstractUser):
    """Modèle utilisateur personnalisé"""
    USER_TYPE_CHOICES = [
        ('client', 'Client'),
        ('admin', 'Administrateur'),
        ('chauffeur', 'Chauffeur'),
    ]
    
    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES, default='client')
    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    postal_code = models.CharField(max_length=10, blank=True, null=True)
    country = models.CharField(max_length=100, default='Maroc')
    date_of_birth = models.DateField(blank=True, null=True)
    driving_license_number = models.CharField(max_length=50, blank=True, null=True)
    driving_license_expiry = models.DateField(blank=True, null=True)
    is_verified = models.BooleanField(default=False)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Utilisateur"
        verbose_name_plural = "Utilisateurs"


class Category(models.Model):
    """Catégorie de véhicule"""
    name = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=50, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"
    
    def __str__(self):
        return self.name


class Brand(models.Model):
    """Marque de véhicule"""
    name = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='brand_logos/', blank=True, null=True)
    country = models.CharField(max_length=100, blank=True, null=True)
    website = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Marque"
        verbose_name_plural = "Marques"
    
    def __str__(self):
        return self.name


class Vehicle(models.Model):
    """Modèle de véhicule"""
    FUEL_TYPE_CHOICES = [
        ('essence', 'Essence'),
        ('diesel', 'Diesel'),
        ('hybride', 'Hybride'),
        ('electrique', 'Électrique'),
        ('gpl', 'GPL'),
    ]
    
    TRANSMISSION_CHOICES = [
        ('manuelle', 'Manuelle'),
        ('automatique', 'Automatique'),
        ('semi_auto', 'Semi-automatique'),
    ]
    
    STATUS_CHOICES = [
        ('disponible', 'Disponible'),
        ('loue', 'Loué'),
        ('maintenance', 'En maintenance'),
        ('reserve', 'Réservé'),
        ('hors_service', 'Hors service'),
    ]
    
    # Informations de base
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name='vehicles')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='vehicles')
    model_name = models.CharField(max_length=100)
    year = models.IntegerField()
    license_plate = models.CharField(max_length=20, unique=True)
    vin_number = models.CharField(max_length=17, unique=True, blank=True, null=True)
    
    # Caractéristiques techniques
    fuel_type = models.CharField(max_length=20, choices=FUEL_TYPE_CHOICES)
    transmission = models.CharField(max_length=20, choices=TRANSMISSION_CHOICES)
    engine_size = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    power = models.IntegerField(blank=True, null=True)  # en chevaux
    seats = models.IntegerField(default=5)
    doors = models.IntegerField(default=4)
    air_conditioning = models.BooleanField(default=True)
    gps = models.BooleanField(default=False)
    bluetooth = models.BooleanField(default=True)
    
    # Prix et disponibilité
    daily_rate = models.DecimalField(max_digits=10, decimal_places=2)
    weekly_rate = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    monthly_rate = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    deposit_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='disponible')
    
    # Localisation
    current_location = models.CharField(max_length=200, blank=True, null=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    
    # Images et description
    main_image = models.ImageField(upload_to='vehicle_images/')
    description = models.TextField()
    features = models.TextField(blank=True, help_text="Entrez les fonctionnalités séparées par des virgules (ex: Climatisation, GPS, Bluetooth)")
    
    # Informations de maintenance
    last_maintenance = models.DateField(blank=True, null=True)
    next_maintenance = models.DateField(blank=True, null=True)
    mileage = models.IntegerField(default=0)  # Kilométrage
    insurance_expiry = models.DateField(blank=True, null=True)
    
    # Métadonnées
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Véhicule"
        verbose_name_plural = "Véhicules"
    
    def __str__(self):
        return f"{self.brand.name} {self.model_name} ({self.license_plate})"
    
    @property
    def is_available(self):
        return self.status == 'disponible'
    
    @property
    def full_name(self):
        return f"{self.brand.name} {self.model_name}"
    
    def get_features_list(self):
        """Retourne la liste des fonctionnalités à partir du texte"""
        if not self.features:
            return []
        return [feature.strip() for feature in self.features.split(',') if feature.strip()]
    
    def set_features_list(self, features_list):
        """Définit les fonctionnalités à partir d'une liste"""
        if isinstance(features_list, list):
            self.features = ', '.join(features_list)
        else:
            self.features = str(features_list)


class VehicleImage(models.Model):
    """Images supplémentaires pour les véhicules"""
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='vehicle_images/')
    caption = models.CharField(max_length=200, blank=True, null=True)
    is_primary = models.BooleanField(default=False)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Image de véhicule"
        verbose_name_plural = "Images de véhicules"
        ordering = ['order']


class Location(models.Model):
    """Points de location"""
    name = models.CharField(max_length=200)
    address = models.TextField()
    city = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=10)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    is_airport = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    opening_hours = models.JSONField(default=dict)  # Horaires d'ouverture
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Point de location"
        verbose_name_plural = "Points de location"
    
    def __str__(self):
        return f"{self.name} - {self.city}"


class Reservation(models.Model):
    STATUS_CHOICES = [
        ('pending', 'En attente'),
        ('confirmed', 'Confirmée'),
        ('active', 'Active'),
        ('completed', 'Terminée'),
        ('cancelled', 'Annulée'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reservations')
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='reservations')
    
    # Informations de réservation
    reservation_code = models.CharField(max_length=20, unique=True, blank=True)
    start_date = models.DateField()
    end_date = models.DateField()
    pickup_location = models.CharField(max_length=200, default='Siège principal')
    return_location = models.CharField(max_length=200, default='Siège principal')
    
    # Calculs automatiques
    total_days = models.IntegerField(default=1)
    daily_rate = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    tax_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Options supplémentaires
    insurance = models.BooleanField(default=False)
    gps = models.BooleanField(default=False)
    additional_driver = models.BooleanField(default=False)
    child_seat = models.BooleanField(default=False)
    
    # Statut et paiement
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    payment_status = models.CharField(max_length=20, choices=[
        ('pending', 'En attente'),
        ('paid', 'Payé'),
        ('failed', 'Échoué'),
    ], default='pending')
    
    # Informations client
    driver_license = models.CharField(max_length=50, blank=True)
    phone_number = models.CharField(max_length=20, blank=True)
    special_requests = models.TextField(blank=True)
    
    # Horodatage
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Réservation {self.reservation_code} - {self.vehicle.full_name}"
    
    def save(self, *args, **kwargs):
        if not self.reservation_code:
            self.reservation_code = self.generate_reservation_code()
        
        # Calculer le nombre de jours
        if self.start_date and self.end_date:
            delta = self.end_date - self.start_date
            self.total_days = delta.days + 1
        
        # Calculer les montants
        if self.vehicle and self.total_days:
            self.daily_rate = self.vehicle.daily_rate
            self.subtotal = self.daily_rate * self.total_days
            
            # Calculer les options
            options_total = 0
            if self.insurance:
                options_total += 50 * self.total_days  # 50 MAD par jour
            if self.gps:
                options_total += 30 * self.total_days  # 30 MAD par jour
            if self.additional_driver:
                options_total += 100  # 100 MAD fixe
            if self.child_seat:
                options_total += 25 * self.total_days  # 25 MAD par jour
            
            self.subtotal += options_total
            
            # Calculer la taxe (20%)
            self.tax_amount = self.subtotal * Decimal('0.20')
            self.total_amount = self.subtotal + self.tax_amount
        
        super().save(*args, **kwargs)
    
    def generate_reservation_code(self):
        """Génère un code de réservation unique"""
        import random
        import string
        while True:
            code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
            if not Reservation.objects.filter(reservation_code=code).exists():
                return code
    
    def get_qr_code_data(self):
        """Retourne les données pour le QR code"""
        return f"Réservation: {self.reservation_code}\nVéhicule: {self.vehicle.full_name}\nClient: {self.user.get_full_name()}\nDates: {self.start_date} - {self.end_date}\nMontant: {self.total_amount} MAD"


class Rental(models.Model):
    """Location effective (après confirmation de la réservation)"""
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('terminee', 'Terminée'),
        ('en_retard', 'En retard'),
        ('annulee', 'Annulée'),
    ]
    
    reservation = models.OneToOneField(Reservation, on_delete=models.CASCADE, related_name='rental')
    actual_pickup_date = models.DateTimeField(blank=True, null=True)
    actual_return_date = models.DateTimeField(blank=True, null=True)
    actual_pickup_mileage = models.IntegerField(blank=True, null=True)
    actual_return_mileage = models.IntegerField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    
    # Informations du véhicule
    initial_fuel_level = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    final_fuel_level = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    
    # Notes et observations
    pickup_notes = models.TextField(blank=True, null=True)
    return_notes = models.TextField(blank=True, null=True)
    damage_report = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Location"
        verbose_name_plural = "Locations"
    
    def __str__(self):
        return f"Location {self.reservation.reservation_number}"
    
    @property
    def mileage_used(self):
        if self.actual_pickup_mileage and self.actual_return_mileage:
            return self.actual_return_mileage - self.actual_pickup_mileage
        return 0


class Payment(models.Model):
    PAYMENT_METHOD_CHOICES = [
        ('card', 'Carte bancaire'),
        ('cash', 'Espèces'),
        ('transfer', 'Virement bancaire'),
        ('mobile', 'Paiement mobile'),
    ]
    
    reservation = models.OneToOneField(Reservation, on_delete=models.CASCADE, related_name='payment')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD_CHOICES)
    transaction_id = models.CharField(max_length=100, blank=True)
    payment_date = models.DateTimeField(auto_now_add=True)
    is_successful = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Paiement {self.transaction_id} - {self.reservation.reservation_code}"


class Insurance(models.Model):
    """Assurances disponibles"""
    name = models.CharField(max_length=100)
    description = models.TextField()
    daily_rate = models.DecimalField(max_digits=10, decimal_places=2)
    coverage_details = models.JSONField(default=dict)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Assurance"
        verbose_name_plural = "Assurances"
    
    def __str__(self):
        return self.name


class ReservationInsurance(models.Model):
    """Assurances souscrites pour une réservation"""
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE, related_name='insurances')
    insurance = models.ForeignKey(Insurance, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Assurance de réservation"
        verbose_name_plural = "Assurances de réservation"


class Review(models.Model):
    """Avis clients"""
    reservation = models.OneToOneField(Reservation, on_delete=models.CASCADE, related_name='review')
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField()
    is_public = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Avis"
        verbose_name_plural = "Avis"
    
    def __str__(self):
        return f"Avis de {self.reservation.user.username} - {self.rating}/5"


class Maintenance(models.Model):
    """Maintenance des véhicules"""
    TYPE_CHOICES = [
        ('preventive', 'Préventive'),
        ('corrective', 'Corrective'),
        ('inspection', 'Inspection'),
    ]
    
    STATUS_CHOICES = [
        ('planifiee', 'Planifiée'),
        ('en_cours', 'En cours'),
        ('terminee', 'Terminée'),
        ('annulee', 'Annulée'),
    ]
    
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='maintenances')
    maintenance_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='planifiee')
    
    # Dates
    scheduled_date = models.DateTimeField()
    start_date = models.DateTimeField(blank=True, null=True)
    end_date = models.DateTimeField(blank=True, null=True)
    
    # Informations
    description = models.TextField()
    cost = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    garage_name = models.CharField(max_length=200, blank=True, null=True)
    technician_notes = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Maintenance"
        verbose_name_plural = "Maintenances"
    
    def __str__(self):
        return f"Maintenance {self.vehicle} - {self.get_maintenance_type_display()}"


class Notification(models.Model):
    """Notifications système"""
    TYPE_CHOICES = [
        ('reservation', 'Réservation'),
        ('payment', 'Paiement'),
        ('maintenance', 'Maintenance'),
        ('system', 'Système'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    notification_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    title = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    related_object_id = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Notification"
        verbose_name_plural = "Notifications"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Notification pour {self.user.username} - {self.title}"


class PromoCode(models.Model):
    """Codes promotionnels"""
    code = models.CharField(max_length=50, unique=True)
    description = models.TextField()
    discount_percentage = models.DecimalField(max_digits=5, decimal_places=2)
    max_discount = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    min_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    # Limites
    max_uses = models.IntegerField(blank=True, null=True)
    current_uses = models.IntegerField(default=0)
    valid_from = models.DateTimeField()
    valid_until = models.DateTimeField()
    
    # Restrictions
    applicable_categories = models.ManyToManyField(Category, blank=True)
    applicable_vehicles = models.ManyToManyField(Vehicle, blank=True)
    
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Code promotionnel"
        verbose_name_plural = "Codes promotionnels"
    
    def __str__(self):
        return f"Code {self.code} - {self.discount_percentage}%"
    
    @property
    def is_valid(self):
        now = timezone.now()
        return (
            self.is_active and
            self.valid_from <= now <= self.valid_until and
            (self.max_uses is None or self.current_uses < self.max_uses)
        )


class ReservationPromoCode(models.Model):
    """Codes promotionnels utilisés dans les réservations"""
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE, related_name='promo_codes')
    promo_code = models.ForeignKey(PromoCode, on_delete=models.CASCADE)
    discount_amount = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Code promotionnel de réservation"
        verbose_name_plural = "Codes promotionnels de réservation"
