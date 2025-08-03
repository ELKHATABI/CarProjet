# Système de Réservation Avancé - CarHome

## 🎯 **Vue d'Ensemble**

Le système de réservation permet aux utilisateurs de réserver des véhicules de manière avancée avec :
- **Calcul automatique des prix** en temps réel
- **Options supplémentaires** (assurance, GPS, etc.)
- **Génération de PDF** avec QR code
- **Gestion complète** des réservations

## 🏗️ **Architecture du Système**

### **1. Modèles de Données**

#### **Reservation**
```python
class Reservation(models.Model):
    # Informations de base
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE)
    reservation_code = models.CharField(max_length=20, unique=True)
    
    # Dates et lieux
    start_date = models.DateField()
    end_date = models.DateField()
    pickup_location = models.CharField(max_length=200)
    return_location = models.CharField(max_length=200)
    
    # Calculs automatiques
    total_days = models.IntegerField(default=1)
    daily_rate = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    tax_amount = models.DecimalField(max_digits=10, decimal_places=2)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Options supplémentaires
    insurance = models.BooleanField(default=False)
    gps = models.BooleanField(default=False)
    additional_driver = models.BooleanField(default=False)
    child_seat = models.BooleanField(default=False)
    
    # Statut et informations
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS_CHOICES)
    driver_license = models.CharField(max_length=50, blank=True)
    phone_number = models.CharField(max_length=20, blank=True)
    special_requests = models.TextField(blank=True)
```

#### **Payment**
```python
class Payment(models.Model):
    reservation = models.OneToOneField(Reservation, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD_CHOICES)
    transaction_id = models.CharField(max_length=100, blank=True)
    is_successful = models.BooleanField(default=False)
```

### **2. Vues Principales**

#### **reservation_create**
- **URL** : `/reservation/create/<int:vehicle_id>/`
- **Fonctionnalités** :
  - Formulaire de réservation complet
  - Calcul automatique des prix
  - Validation des dates
  - Vérification de disponibilité
  - Options supplémentaires

#### **reservation_detail**
- **URL** : `/reservation/<int:reservation_id>/`
- **Fonctionnalités** :
  - Affichage détaillé de la réservation
  - Téléchargement du PDF
  - Annulation de réservation
  - Statut du paiement

#### **generate_pdf**
- **URL** : `/reservation/pdf/<int:reservation_id>/`
- **Fonctionnalités** :
  - Génération de PDF professionnel
  - QR code intégré
  - Informations complètes
  - Design moderne

#### **calculate_price**
- **URL** : `/calculate-price/`
- **Fonctionnalités** :
  - Calcul AJAX en temps réel
  - Options dynamiques
  - Taxe automatique (20%)

## 🎨 **Interface Utilisateur**

### **1. Page de Création de Réservation**

#### **Design Moderne**
- **Couleur verte** avec gradients
- **Border-radius 20px** uniforme
- **Calcul en temps réel** des prix
- **Options interactives** avec checkboxes

#### **Fonctionnalités**
```html
<!-- Formulaire de réservation -->
<div class="card shadow-sm border-0" style="border-radius: 20px;">
  <div class="card-header text-white" style="background: linear-gradient(135deg, #28a745, #20c997);">
    <h5><i class="fas fa-calendar-check mr-2"></i>Détails de la réservation</h5>
  </div>
  <div class="card-body">
    <!-- Formulaire complet -->
  </div>
</div>
```

### **2. Calcul de Prix en Temps Réel**

#### **JavaScript AJAX**
```javascript
function calculatePrice() {
  $.ajax({
    url: '{% url "calculate_price" %}',
    method: 'POST',
    data: JSON.stringify({
      vehicle_id: vehicleId,
      start_date: startDate,
      end_date: endDate,
      insurance: insurance,
      gps: gps,
      additional_driver: additionalDriver,
      child_seat: childSeat
    }),
    success: function(response) {
      // Mise à jour du prix
    }
  });
}
```

### **3. Options Supplémentaires**

#### **Prix des Options**
- **Assurance** : 50 MAD/jour
- **GPS** : 30 MAD/jour
- **Conducteur supplémentaire** : 100 MAD (fixe)
- **Siège enfant** : 25 MAD/jour

## 📄 **Génération de PDF**

### **1. Structure du PDF**

#### **En-tête**
- Logo et nom de l'entreprise
- Code de réservation
- Date de génération

#### **Informations de Réservation**
- Détails du véhicule
- Dates de début et fin
- Lieux de prise et retour
- Durée totale

#### **Détails du Prix**
- Prix journalier
- Sous-total
- Taxe (20%)
- Total final

#### **Options Sélectionnées**
- Liste des options choisies
- Prix de chaque option

#### **QR Code**
- Données de la réservation
- Vérification rapide
- Sécurité renforcée

### **2. Code de Génération**

```python
def generate_pdf(request, reservation_id):
    from reportlab.pdfgen import canvas
    import qrcode
    from io import BytesIO
    
    reservation = get_object_or_404(Reservation, id=reservation_id, user=request.user)
    
    # Créer le QR code
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(reservation.get_qr_code_data())
    qr.make(fit=True)
    qr_img = qr.make_image(fill_color="black", back_color="white")
    
    # Créer le PDF
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="reservation_{reservation.reservation_code}.pdf"'
    
    p = canvas.Canvas(response, pagesize=letter)
    # ... Génération du contenu
    p.save()
    
    return response
```

## 🔧 **Fonctionnalités Avancées**

### **1. Validation Automatique**

#### **Vérification des Dates**
- Date de début ≥ aujourd'hui
- Date de fin > date de début
- Durée maximale (configurable)

#### **Vérification de Disponibilité**
```python
conflicting_reservations = Reservation.objects.filter(
    vehicle=vehicle,
    status__in=['pending', 'confirmed', 'active'],
    start_date__lte=end_date,
    end_date__gte=start_date
)
```

### **2. Calcul Automatique des Prix**

#### **Formule de Calcul**
```python
# Prix de base
subtotal = daily_rate * total_days

# Options
options_total = 0
if insurance:
    options_total += 50 * total_days
if gps:
    options_total += 30 * total_days
if additional_driver:
    options_total += 100
if child_seat:
    options_total += 25 * total_days

subtotal += options_total

# Taxe (20%)
tax_amount = subtotal * Decimal('0.20')
total_amount = subtotal + tax_amount
```

### **3. Gestion des Statuts**

#### **Statuts de Réservation**
- `pending` : En attente
- `confirmed` : Confirmée
- `active` : Active
- `completed` : Terminée
- `cancelled` : Annulée

#### **Statuts de Paiement**
- `pending` : En attente
- `paid` : Payé
- `failed` : Échoué

## 🚀 **Installation et Configuration**

### **1. Dépendances**

```bash
pip install -r requirements.txt
```

### **2. Migrations**

```bash
python manage.py makemigrations CarHome
python manage.py migrate
```

### **3. Configuration Django**

#### **settings.py**
```python
# Configuration pour les fichiers média
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# Configuration pour les PDF
REPORTLAB_FONTS = [
    os.path.join(BASE_DIR, 'static', 'fonts', 'Helvetica.ttf'),
]
```

## 📱 **URLs du Système**

### **URLs de Réservation**
```python
urlpatterns = [
    # Création de réservation
    path('reservation/create/<int:vehicle_id>/', views.reservation_create, name='reservation_create'),
    
    # Détails de réservation
    path('reservation/<int:reservation_id>/', views.reservation_detail, name='reservation_detail'),
    
    # Liste des réservations
    path('reservations/', views.reservation_list, name='reservation_list'),
    
    # Annulation
    path('reservation/cancel/<int:reservation_id>/', views.reservation_cancel, name='reservation_cancel'),
    
    # Génération PDF
    path('reservation/pdf/<int:reservation_id>/', views.generate_pdf, name='generate_pdf'),
    
    # Calcul de prix (AJAX)
    path('calculate-price/', views.calculate_price, name='calculate_price'),
]
```

## 🎯 **Utilisation**

### **1. Processus de Réservation**

1. **Sélection du véhicule** sur la page des véhicules
2. **Clic sur "Réserver"** → Redirection vers le formulaire
3. **Remplissage du formulaire** avec dates et options
4. **Calcul automatique** du prix en temps réel
5. **Confirmation** de la réservation
6. **Génération du PDF** avec QR code
7. **Téléchargement** du reçu

### **2. Gestion des Réservations**

1. **Accès à la liste** via le menu utilisateur
2. **Consultation des détails** de chaque réservation
3. **Téléchargement du PDF** à tout moment
4. **Annulation** si autorisée
5. **Suivi du statut** en temps réel

## 🔒 **Sécurité**

### **1. Authentification**
- Toutes les vues de réservation nécessitent une connexion
- Vérification que l'utilisateur ne peut voir que ses réservations

### **2. Validation**
- Validation côté serveur de toutes les données
- Protection CSRF sur tous les formulaires
- Vérification de disponibilité avant création

### **3. QR Code**
- Données sécurisées dans le QR code
- Vérification rapide de l'authenticité
- Protection contre la falsification

## 📊 **Statistiques et Monitoring**

### **1. Métriques Disponibles**
- Nombre de réservations par jour/mois
- Taux de conversion (visites → réservations)
- Options les plus populaires
- Revenus par véhicule

### **2. Rapports**
- Réservations par statut
- Revenus par période
- Performance des véhicules
- Satisfaction client

Le système de réservation est maintenant **complet**, **professionnel** et **entièrement fonctionnel** ! 🎉 