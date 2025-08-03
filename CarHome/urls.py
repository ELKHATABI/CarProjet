from django.urls import path, include
from django.contrib.auth import views as auth_views
from . import views
namespace = 'CarHome'

urlpatterns = [
    path('', views.index, name='home'),
    path('cars/', views.car_list, name="cars"),
    path('cars/<int:vehicle_id>/', views.car_detail, name="car_detail"),
    
    # URLs d'authentification
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('profile/', views.profile_view, name='profile'),
    path('logoutProfile/', views.custom_logout_view, name='logoutProfile'),
    
    # URLs de réservation
    path('reservation/create/<int:vehicle_id>/', views.reservation_create, name='reservation_create'),
    path('reservation/<int:reservation_id>/', views.reservation_detail, name='reservation_detail'),
    path('reservations/', views.reservation_list, name='reservation_list'),
    path('reservation/cancel/<int:reservation_id>/', views.reservation_cancel, name='reservation_cancel'),
    path('reservation/pdf/<int:reservation_id>/', views.generate_pdf, name='generate_pdf'),
    path('calculate-price/', views.calculate_price, name='calculate_price'),
]
