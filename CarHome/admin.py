from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import (
    User, Category, Brand, Vehicle, VehicleImage, Location, 
    Reservation, Rental, Payment, Insurance, ReservationInsurance,
    Review, Maintenance, Notification, PromoCode, ReservationPromoCode
)


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'user_type', 'is_verified', 'is_active', 'date_joined')
    list_filter = ('user_type', 'is_verified', 'is_active', 'date_joined', 'country')
    search_fields = ('username', 'email', 'first_name', 'last_name', 'phone')
    ordering = ('-date_joined',)
    
    fieldsets = UserAdmin.fieldsets + (
        ('Informations Cherkaoui', {
            'fields': ('user_type', 'phone', 'address', 'city', 'postal_code', 'country', 
                      'date_of_birth', 'driving_license_number', 'driving_license_expiry', 
                      'is_verified', 'profile_picture')
        }),
    )
    
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations Cherkaoui', {
            'fields': ('user_type', 'phone', 'address', 'city', 'postal_code', 'country')
        }),
    )


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('name',)


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('name', 'country', 'website', 'created_at')
    list_filter = ('country', 'created_at')
    search_fields = ('name', 'country')
    ordering = ('name',)


class VehicleImageInline(admin.TabularInline):
    model = VehicleImage
    extra = 1
    fields = ('image', 'caption', 'is_primary', 'order')


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('brand', 'model_name', 'year', 'fuel_type', 
                   'transmission', 'daily_rate', 'status', 'is_featured', 'is_available')
    list_filter = ('brand', 'category', 'fuel_type', 'transmission', 'status', 
                  'is_featured', 'is_active', 'year', 'air_conditioning', 'gps')
    search_fields = ( 'model_name', 'vin_number', 'brand__name')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Informations de base', {
            'fields': ('brand', 'category', 'model_name', 'year',  'vin_number')
        }),
        ('Caractéristiques techniques', {
            'fields': ('fuel_type', 'transmission', 'engine_size', 'power', 'seats', 'doors',
                      'air_conditioning', 'gps', 'bluetooth')
        }),
        ('Prix et disponibilité', {
            'fields': ('daily_rate', 'weekly_rate', 'monthly_rate', 'deposit_amount', 'status')
        }),
        ('Localisation', {
            'fields': ('current_location', 'latitude', 'longitude')
        }),
        ('Images et description', {
            'fields': ('main_image', 'description', 'features')
        }),
        ('Maintenance', {
            'fields': ('last_maintenance', 'next_maintenance', 'mileage', 'insurance_expiry')
        }),
        ('Métadonnées', {
            'fields': ('is_featured', 'is_active', 'created_at', 'updated_at')
        }),
    )
    
    inlines = [VehicleImageInline]
    
    actions = ['mark_as_featured', 'mark_as_available', 'mark_as_maintenance']
    
    def mark_as_featured(self, request, queryset):
        updated = queryset.update(is_featured=True)
        self.message_user(request, f'{updated} véhicule(s) marqué(s) comme vedette(s).')
    mark_as_featured.short_description = "Marquer comme vedette"
    
    def mark_as_available(self, request, queryset):
        updated = queryset.update(status='disponible')
        self.message_user(request, f'{updated} véhicule(s) marqué(s) comme disponible(s).')
    mark_as_available.short_description = "Marquer comme disponible"
    
    def mark_as_maintenance(self, request, queryset):
        updated = queryset.update(status='maintenance')
        self.message_user(request, f'{updated} véhicule(s) marqué(s) en maintenance.')
    mark_as_maintenance.short_description = "Marquer en maintenance"


@admin.register(VehicleImage)
class VehicleImageAdmin(admin.ModelAdmin):
    list_display = ('vehicle', 'caption', 'is_primary', 'order', 'created_at')
    list_filter = ('is_primary', 'created_at')
    search_fields = ('vehicle__model_name', 'caption')
    ordering = ('vehicle', 'order')


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'phone', 'email', 'is_airport', 'is_active')
    list_filter = ('city', 'is_airport', 'is_active', 'created_at')
    search_fields = ('name', 'city', 'address', 'phone', 'email')
    ordering = ('city', 'name')


class ReservationInsuranceInline(admin.TabularInline):
    model = ReservationInsurance
    extra = 1


class ReservationPromoCodeInline(admin.TabularInline):
    model = ReservationPromoCode
    extra = 1



@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    # Corrected list_display based on available fields
    list_display = (
        'reservation_code', # Use reservation_code instead of reservation_number
        'user',
        'vehicle',
        'start_date', # Use start_date instead of pickup_date
        'end_date',   # Use end_date instead of return_date
        'status',
        'total_amount',
        'total_days', # Use total_days instead of duration_days
        'created_at',
    )
    
    # Fields to make read-only in the admin form
    readonly_fields = (
        'reservation_code',
        'total_days',
        'subtotal',
        'tax_amount',
        'total_amount',
        'created_at',
        'updated_at',
    )
    
    # Fields for filtering
    list_filter = (
        'status',
        'payment_status',
        'start_date', # Use start_date for filtering dates
        'end_date',   # Use end_date for filtering dates
        'insurance',  # Use insurance instead of additional_insurance
        'gps',        # Use gps instead of gps_rental
    )
    
    # Fields for searching
    search_fields = (
        'reservation_code',
        'user__username',
        'user__first_name',
        'user__last_name',
        'vehicle__model_name',
        'vehicle__license_plate',
    )
    
    # Ordering
    ordering = ('-created_at',)
    
    

@admin.register(Rental)
class RentalAdmin(admin.ModelAdmin):
    list_display = ('reservation', 'status', 'actual_pickup_date', 'actual_return_date', 
                   'mileage_used', 'created_at')
    list_filter = ('status', 'actual_pickup_date', 'actual_return_date', 'created_at')
    search_fields = ('reservation__reservation_number', 'reservation__user__username')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at', 'mileage_used')


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    # Corrected list_display based on available fields
    list_display = (
        'transaction_id', # Use transaction_id instead of payment_number
        'reservation',
        'amount',
        'payment_method', # Use payment_method instead of payment_type
        'is_successful',  # Use is_successful instead of status
        'payment_date',   # Use payment_date instead of created_at
    )
    
    # Fields to make read-only in the admin form
    readonly_fields = (
        'transaction_id',
        'payment_date',
        'amount', # If amount is calculated, it should be read-only too
        'reservation', # If reservation is set automatically, make it read-only
    )
    
    # Fields for filtering
    list_filter = (
        'payment_method',
        'is_successful',
        'payment_date',
    )
    
    # Fields for searching
    search_fields = (
        'transaction_id',
        'reservation__reservation_code', # Allows searching by reservation code
        'payment_method',
    )
    
    # Ordering
    ordering = ('-payment_date',) # Use payment_date for ordering


@admin.register(Insurance)
class InsuranceAdmin(admin.ModelAdmin):
    list_display = ('name', 'daily_rate', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('name',)


@admin.register(ReservationInsurance)
class ReservationInsuranceAdmin(admin.ModelAdmin):
    list_display = ('reservation', 'insurance', 'amount', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('reservation__reservation_number', 'insurance__name')
    ordering = ('-created_at',)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('reservation', 'rating', 'is_public', 'created_at')
    list_filter = ('rating', 'is_public', 'created_at')
    search_fields = ('reservation__reservation_number', 'reservation__user__username', 'comment')
    ordering = ('-created_at',)
    
    actions = ['make_public', 'make_private']
    
    def make_public(self, request, queryset):
        updated = queryset.update(is_public=True)
        self.message_user(request, f'{updated} avis marqué(s) comme public(s).')
    make_public.short_description = "Rendre public"
    
    def make_private(self, request, queryset):
        updated = queryset.update(is_public=False)
        self.message_user(request, f'{updated} avis marqué(s) comme privé(s).')
    make_private.short_description = "Rendre privé"


@admin.register(Maintenance)
class MaintenanceAdmin(admin.ModelAdmin):
    list_display = ('vehicle', 'maintenance_type', 'status', 'scheduled_date', 'cost', 'created_at')
    list_filter = ('maintenance_type', 'status', 'scheduled_date', 'created_at')
    search_fields = ('vehicle__license_plate', 'vehicle__model_name', 'description', 'garage_name')
    ordering = ('-scheduled_date',)
    readonly_fields = ('created_at', 'updated_at')
    
    actions = ['mark_as_completed', 'mark_as_cancelled']
    
    def mark_as_completed(self, request, queryset):
        updated = queryset.update(status='terminee')
        self.message_user(request, f'{updated} maintenance(s) marquée(s) comme terminée(s).')
    mark_as_completed.short_description = "Marquer comme terminée"
    
    def mark_as_cancelled(self, request, queryset):
        updated = queryset.update(status='annulee')
        self.message_user(request, f'{updated} maintenance(s) marquée(s) comme annulée(s).')
    mark_as_cancelled.short_description = "Marquer comme annulée"


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('user', 'notification_type', 'title', 'is_read', 'created_at')
    list_filter = ('notification_type', 'is_read', 'created_at')
    search_fields = ('user__username', 'title', 'message')
    ordering = ('-created_at',)
    readonly_fields = ('created_at',)
    
    actions = ['mark_as_read', 'mark_as_unread']
    
    def mark_as_read(self, request, queryset):
        updated = queryset.update(is_read=True)
        self.message_user(request, f'{updated} notification(s) marquée(s) comme lue(s).')
    mark_as_read.short_description = "Marquer comme lue"
    
    def mark_as_unread(self, request, queryset):
        updated = queryset.update(is_read=False)
        self.message_user(request, f'{updated} notification(s) marquée(s) comme non lue(s).')
    mark_as_unread.short_description = "Marquer comme non lue"


@admin.register(PromoCode)
class PromoCodeAdmin(admin.ModelAdmin):
    list_display = ('code', 'discount_percentage', 'max_discount', 'current_uses', 'max_uses', 
                   'valid_from', 'valid_until', 'is_active', 'is_valid')
    list_filter = ('is_active', 'valid_from', 'valid_until', 'created_at')
    search_fields = ('code', 'description')
    ordering = ('-created_at',)
    readonly_fields = ('current_uses', 'created_at')
    
    actions = ['activate_promo_codes', 'deactivate_promo_codes']
    
    def activate_promo_codes(self, request, queryset):
        updated = queryset.update(is_active=True)
        self.message_user(request, f'{updated} code(s) promotionnel(s) activé(s).')
    activate_promo_codes.short_description = "Activer les codes"
    
    def deactivate_promo_codes(self, request, queryset):
        updated = queryset.update(is_active=False)
        self.message_user(request, f'{updated} code(s) promotionnel(s) désactivé(s).')
    deactivate_promo_codes.short_description = "Désactiver les codes"


@admin.register(ReservationPromoCode)
class ReservationPromoCodeAdmin(admin.ModelAdmin):
    list_display = ('reservation', 'promo_code', 'discount_amount', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('reservation__reservation_number', 'promo_code__code')
    ordering = ('-created_at',)
    readonly_fields = ('created_at',)


# Configuration de l'interface d'administration
admin.site.site_header = "Cherkaoui Location - Administration"
admin.site.site_title = "Cherkaoui Location"
admin.site.index_title = "Gestion de la location de voitures"
