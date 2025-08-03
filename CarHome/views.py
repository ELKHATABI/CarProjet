from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.core.paginator import Paginator
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.template.loader import render_to_string
from django.utils import timezone
from datetime import datetime, timedelta
from decimal import Decimal
import json
from .models import Vehicle, Brand, Category, Reservation, Payment
# Temporairement commenté jusqu'à ce que les migrations soient appliquées
# from .forms import UserRegistrationForm, UserProfileForm

# Create your views here.
def index(request):
    return render(request, 'index.html')

def car_list(request):
    # Récupération des paramètres de filtrage
    search_query = request.GET.get('search', '')
    brand_filter = request.GET.get('brand', '')
    category_filter = request.GET.get('category', '')
    price_min = request.GET.get('price_min', '')
    price_max = request.GET.get('price_max', '')
    fuel_type = request.GET.get('fuel_type', '')
    transmission = request.GET.get('transmission', '')
    
    # Récupération des véhicules avec filtres
    vehicles = Vehicle.objects.filter(is_active=True, status='disponible')
    
    # Filtre par recherche
    if search_query:
        vehicles = vehicles.filter(
            Q(model_name__icontains=search_query) |
            Q(brand__name__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    # Filtre par marque
    if brand_filter:
        vehicles = vehicles.filter(brand_id=brand_filter)
    
    # Filtre par catégorie
    if category_filter:
        vehicles = vehicles.filter(category_id=category_filter)
    
    # Filtre par prix minimum
    if price_min:
        vehicles = vehicles.filter(daily_rate__gte=price_min)
    
    # Filtre par prix maximum
    if price_max:
        vehicles = vehicles.filter(daily_rate__lte=price_max)
    
    # Filtre par type de carburant
    if fuel_type:
        vehicles = vehicles.filter(fuel_type=fuel_type)
    
    # Filtre par transmission
    if transmission:
        vehicles = vehicles.filter(transmission=transmission)
    
    # Pagination
    paginator = Paginator(vehicles, 12)  # 12 véhicules par page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Récupération des données pour les filtres
    brands = Brand.objects.all()
    categories = Category.objects.all()
    
    # Options pour les filtres
    fuel_types = Vehicle.FUEL_TYPE_CHOICES
    transmission_types = Vehicle.TRANSMISSION_CHOICES
    
    context = {
        'vehicles': page_obj,
        'brands': brands,
        'categories': categories,
        'fuel_types': fuel_types,
        'transmission_types': transmission_types,
        'search_query': search_query,
        'brand_filter': brand_filter,
        'category_filter': category_filter,
        'price_min': price_min,
        'price_max': price_max,
        'fuel_type': fuel_type,
        'transmission': transmission,
    }
    
    return render(request, 'car.html', context)

def car_detail(request, vehicle_id):
    vehicle = get_object_or_404(Vehicle, id=vehicle_id, is_active=True)
    
    # Récupération des véhicules similaires (même catégorie ou marque)
    similar_vehicles = Vehicle.objects.filter(
        is_active=True, 
        status='disponible'
    ).exclude(id=vehicle_id).filter(
        Q(category=vehicle.category) | Q(brand=vehicle.brand)
    )[:6]
    
    context = {
        'vehicle': vehicle,
        'similar_vehicles': similar_vehicles,
    }
    
    return render(request, 'car-single.html', context)

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            next_url = request.GET.get('next', 'home')
            messages.success(request, f'Bienvenue {user.username}!')
            return redirect(next_url)
        else:
            messages.error(request, 'Nom d\'utilisateur ou mot de passe incorrect.')
    
    return render(request, 'login.html')

def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    # Temporairement désactivé jusqu'à ce que les migrations soient appliquées
    messages.error(request, 'Fonctionnalité temporairement indisponible. Veuillez créer les migrations d\'abord.')
    return redirect('home')
    
    # Code original (à réactiver après les migrations)
    # if request.method == 'POST':
    #     form = UserRegistrationForm(request.POST)
    #     if form.is_valid():
    #         user = form.save()
    #         login(request, user)
    #         messages.success(request, 'Compte créé avec succès!')
    #         return redirect('home')
    # else:
    #     form = UserRegistrationForm()
    # 
    # return render(request, 'register.html', {'form': form})

@login_required
def profile_view(request):
    # Temporairement désactivé jusqu'à ce que les migrations soient appliquées
    messages.error(request, 'Fonctionnalité temporairement indisponible. Veuillez créer les migrations d\'abord.')
    return redirect('home')
    
    # Code original (à réactiver après les migrations)
    # if request.method == 'POST':
    #     form = UserProfileForm(request.POST, request.FILES, instance=request.user)
    #     if form.is_valid():
    #         form.save()
    #         messages.success(request, 'Profil mis à jour avec succès!')
    #         return redirect('profile')
    # else:
    #     form = UserProfileForm(instance=request.user)
    # 
    # # Récupérer les réservations de l'utilisateur
    # user_reservations = request.user.reservations.all().order_by('-created_at')[:5]
    # 
    # context = {
    #     'form': form,
    #     'user_reservations': user_reservations,
    # }
    # 
    # return render(request, 'profile.html', context)

@login_required
def reservation_create(request, vehicle_id):
    """Créer une nouvelle réservation"""
    vehicle = get_object_or_404(Vehicle, id=vehicle_id, is_active=True)
    
    if request.method == 'POST':
        try:
            # Récupérer les données du formulaire
            start_date = request.POST.get('start_date')
            end_date = request.POST.get('end_date')
            pickup_location = request.POST.get('pickup_location', 'Siège principal')
            return_location = request.POST.get('return_location', 'Siège principal')
            
            # Options supplémentaires
            insurance = request.POST.get('insurance') == 'on'
            gps = request.POST.get('gps') == 'on'
            additional_driver = request.POST.get('additional_driver') == 'on'
            child_seat = request.POST.get('child_seat') == 'on'
            
            # Informations client
            driver_license = request.POST.get('driver_license', '')
            phone_number = request.POST.get('phone_number', '')
            special_requests = request.POST.get('special_requests', '')
            
            # Validation des dates
            start_date = datetime.strptime(start_date, '%Y-%m-%d').date()
            end_date = datetime.strptime(end_date, '%Y-%m-%d').date()
            
            if start_date < timezone.now().date():
                messages.error(request, 'La date de début ne peut pas être dans le passé.')
                return redirect('reservation_create', vehicle_id=vehicle_id)
            
            if end_date <= start_date:
                messages.error(request, 'La date de fin doit être après la date de début.')
                return redirect('reservation_create', vehicle_id=vehicle_id)
            
            # Vérifier la disponibilité
            conflicting_reservations = Reservation.objects.filter(
                vehicle=vehicle,
                status__in=['pending', 'confirmed', 'active'],
                start_date__lte=end_date,
                end_date__gte=start_date
            )
            
            if conflicting_reservations.exists():
                messages.error(request, 'Ce véhicule n\'est pas disponible pour les dates sélectionnées.')
                return redirect('reservation_create', vehicle_id=vehicle_id)
            
            # Créer la réservation
            reservation = Reservation.objects.create(
                user=request.user,
                vehicle=vehicle,
                start_date=start_date,
                end_date=end_date,
                pickup_location=pickup_location,
                return_location=return_location,
                insurance=insurance,
                gps=gps,
                additional_driver=additional_driver,
                child_seat=child_seat,
                driver_license=driver_license,
                phone_number=phone_number,
                special_requests=special_requests
            )
            
            messages.success(request, f'Réservation créée avec succès! Code: {reservation.reservation_code}')
            return redirect('reservation_detail', reservation_id=reservation.id)
            
        except Exception as e:
            messages.error(request, f'Erreur lors de la création de la réservation: {str(e)}')
            return redirect('reservation_create', vehicle_id=vehicle_id)
    
    # Calculer les dates par défaut (aujourd'hui et demain)
    today = timezone.now().date()
    tomorrow = today + timedelta(days=1)
    
    context = {
        'vehicle': vehicle,
        'start_date': today,
        'end_date': tomorrow,
        'locations': [
            'Siège principal - Casablanca',
            'Aéroport Mohammed V',
            'Gare Casa-Voyageurs',
            'Centre-ville Casablanca',
            'Autre (préciser)'
        ]
    }
    
    return render(request, 'reservation_create.html', context)

@login_required
def reservation_detail(request, reservation_id):
    """Afficher les détails d'une réservation"""
    reservation = get_object_or_404(Reservation, id=reservation_id, user=request.user)
    
    context = {
        'reservation': reservation,
    }
    
    return render(request, 'reservation_detail.html', context)

@login_required
def reservation_list(request):
    """Liste des réservations de l'utilisateur"""
    reservations = Reservation.objects.filter(user=request.user).order_by('-created_at')
    
    context = {
        'reservations': reservations,
    }
    
    return render(request, 'reservation_list.html', context)

@login_required
def reservation_cancel(request, reservation_id):
    """Annuler une réservation"""
    reservation = get_object_or_404(Reservation, id=reservation_id, user=request.user)
    
    if reservation.status in ['pending', 'confirmed']:
        reservation.status = 'cancelled'
        reservation.save()
        messages.success(request, 'Réservation annulée avec succès.')
    else:
        messages.error(request, 'Cette réservation ne peut plus être annulée.')
    
    return redirect('reservation_list')

@login_required
def generate_pdf(request, reservation_id):
    """Générer le PDF de la réservation avec QR code"""
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.units import inch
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
    width, height = letter
    
    # En-tête
    p.setFont("Helvetica-Bold", 24)
    p.drawString(50, height - 50, "Cherkaoui Location")
    
    p.setFont("Helvetica-Bold", 18)
    p.drawString(50, height - 80, f"Réservation {reservation.reservation_code}")
    
    # Informations de la réservation
    p.setFont("Helvetica-Bold", 12)
    y_position = height - 120
    
    p.drawString(50, y_position, "Informations de la réservation:")
    y_position -= 20
    
    p.setFont("Helvetica", 10)
    p.drawString(50, y_position, f"Véhicule: {reservation.vehicle.full_name}")
    y_position -= 15
    p.drawString(50, y_position, f"Client: {reservation.user.get_full_name()}")
    y_position -= 15
    p.drawString(50, y_position, f"Date de début: {reservation.start_date}")
    y_position -= 15
    p.drawString(50, y_position, f"Date de fin: {reservation.end_date}")
    y_position -= 15
    p.drawString(50, y_position, f"Durée: {reservation.total_days} jour(s)")
    y_position -= 15
    p.drawString(50, y_position, f"Lieu de prise: {reservation.pickup_location}")
    y_position -= 15
    p.drawString(50, y_position, f"Lieu de retour: {reservation.return_location}")
    
    # Détails du prix
    y_position -= 30
    p.setFont("Helvetica-Bold", 12)
    p.drawString(50, y_position, "Détails du prix:")
    y_position -= 20
    
    p.setFont("Helvetica", 10)
    p.drawString(50, y_position, f"Prix journalier: {reservation.daily_rate} MAD")
    y_position -= 15
    p.drawString(50, y_position, f"Sous-total: {reservation.subtotal} MAD")
    y_position -= 15
    p.drawString(50, y_position, f"Taxe (20%): {reservation.tax_amount} MAD")
    y_position -= 15
    p.setFont("Helvetica-Bold", 12)
    p.drawString(50, y_position, f"Total: {reservation.total_amount} MAD")
    
    # Options sélectionnées
    y_position -= 30
    p.setFont("Helvetica-Bold", 12)
    p.drawString(50, y_position, "Options sélectionnées:")
    y_position -= 20
    
    p.setFont("Helvetica", 10)
    if reservation.insurance:
        p.drawString(50, y_position, "✓ Assurance supplémentaire")
        y_position -= 15
    if reservation.gps:
        p.drawString(50, y_position, "✓ GPS")
        y_position -= 15
    if reservation.additional_driver:
        p.drawString(50, y_position, "✓ Conducteur supplémentaire")
        y_position -= 15
    if reservation.child_seat:
        p.drawString(50, y_position, "✓ Siège enfant")
        y_position -= 15
    
    # QR Code
    qr_buffer = BytesIO()
    qr_img.save(qr_buffer, format='PNG')
    qr_buffer.seek(0)
    
    p.drawImage(qr_buffer, width - 150, height - 200, width=100, height=100)
    p.setFont("Helvetica", 8)
    p.drawString(width - 150, height - 210, "Scannez pour vérifier")
    
    p.showPage()
    p.save()
    
    return response

@csrf_exempt
def calculate_price(request):
    """Calculer le prix en AJAX"""
    if request.method == 'POST':
        data = json.loads(request.body)
        
        vehicle_id = data.get('vehicle_id')
        start_date = datetime.strptime(data.get('start_date'), '%Y-%m-%d').date()
        end_date = datetime.strptime(data.get('end_date'), '%Y-%m-%d').date()
        
        # Options
        insurance = data.get('insurance', False)
        gps = data.get('gps', False)
        additional_driver = data.get('additional_driver', False)
        child_seat = data.get('child_seat', False)
        
        try:
            vehicle = Vehicle.objects.get(id=vehicle_id)
            total_days = (end_date - start_date).days + 1
            
            # Calcul du prix
            daily_rate = vehicle.daily_rate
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
            tax_amount = subtotal * Decimal('0.20')
            total_amount = subtotal + tax_amount
            
            return JsonResponse({
                'success': True,
                'daily_rate': float(daily_rate),
                'total_days': total_days,
                'subtotal': float(subtotal),
                'tax_amount': float(tax_amount),
                'total_amount': float(total_amount),
                'options_total': float(options_total)
            })
            
        except Vehicle.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Véhicule non trouvé'})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    return JsonResponse({'success': False, 'error': 'Méthode non autorisée'})


def custom_logout_view(request):
    logout(request)
    # Django redirigera automatiquement vers LOGOUT_REDIRECT_URL
    # après l'appel à logout(request) si cette vue n'effectue pas elle-même une redirection.
    # Pour s'assurer que Django utilise LOGOUT_REDIRECT_URL,
    # la vue ne devrait pas avoir de 'return redirect(...)'.
    # Si vous voulez un message, ajoutez-le avant.
    # messages.info(request, "Vous avez été déconnecté.")
    
    # Laisser la vue intégrée de Django faire la redirection si elle est utilisée comme base.
    # Si vous appelez directement logout(request) dans une vue simple,
    # vous devrez toujours avoir une redirection explicite ou utiliser auth_views.LogoutView.as_view().
    return redirect('/') # Redirection par défaut si LOGOUT_REDIRECT_URL n'est pas pris en compte par votre 