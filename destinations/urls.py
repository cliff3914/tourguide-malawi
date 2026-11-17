from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('plan/', views.plan_trip, name='plan_trip'),
    path('search/', views.search, name='search'),
    path('destination/<slug:slug>/', views.destination_detail, name='destination_detail'),
    
    path('register/', views.register_view, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'), # <--- THIS MUST BE HERE
    path('preferences/', views.edit_preferences, name='edit_preferences'),
    
    path('favourites/', views.favourites_list, name='favourites'),
    path('favourite/<slug:slug>/toggle/', views.toggle_favourite, name='toggle_favourite'),
    
    path('book/room/<int:room_id>/', views.book_room, name='book_room'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('booking/<int:booking_id>/cancel/', views.cancel_booking, name='cancel_booking'),
    path('payment/<int:booking_id>/', views.process_payment, name='process_payment'),
    path('payment/callback/', views.payment_callback, name='payment_callback'),
    
    path('car-rentals/', views.car_rentals, name='car_rentals'),
    path('book-car/<int:car_id>/', views.book_car, name='book_car'),
    path('payment/car/<int:booking_id>/', views.process_car_payment, name='process_car_payment'),

    path('password-reset/', auth_views.PasswordResetView.as_view(template_name='password_reset.html'), name='password_reset'),
    path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(template_name='password_reset_done.html'), name='password_reset_done'),
    path('password-reset-confirm/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='password_reset_confirm.html'), name='password_reset_confirm'),
    path('password-reset-complete/', auth_views.PasswordResetCompleteView.as_view(template_name='password_reset_complete.html'), name='password_reset_complete'),

    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('privacy/', views.privacy, name='privacy'),
    path('terms/', views.terms, name='terms'),
    path('faqs/', views.faqs, name='faqs'),
    path('join-guide/', views.join_guide, name='join_guide'),
    path('travel-info/', views.travel_info, name='travel_info'),

    path('analytics/', views.admin_analytics, name='admin_analytics'),
]