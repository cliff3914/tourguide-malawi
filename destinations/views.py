from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Sum, Count
from django.core.mail import send_mail
from django.contrib.admin.views.decorators import staff_member_required
from django.conf import settings
from datetime import datetime
import requests
import uuid

# Models
from .models import (Destination, Hostel, RoomType, Booking, Activity, Restaurant,
                     Review, Favourite, UserPreference, CarRental, CarBooking, 
                     ContactMessage, UserProfile)
# Forms
from .forms import (RegisterForm, ReviewForm, PreferenceForm, 
                    UserUpdateForm, ProfileUpdateForm)
# Helpers
from .recommender import recommend_destinations
from .weather import get_weather


# ---------- HOME + RECOMMENDER ----------
def home(request):
    if request.user.is_authenticated:
        pref, _ = UserPreference.objects.get_or_create(user=request.user)
        user_vector = pref.to_vector()
    else:
        user_vector = [int(request.GET.get(f'dim{i}', 3)) for i in range(5)]

    budget = request.GET.get('budget') or None
    region = request.GET.get('region') or None
    location_type = request.GET.get('location_type') or None

    recommendations = recommend_destinations(
        user_vector, budget=budget, region=region, location_type=location_type, top_n=6
    )
    all_destinations = Destination.objects.all()
    top_activities = Activity.objects.order_by('?')[:4] 

    context = {
        'recommendations': recommendations,
        'destinations': all_destinations,
        'user_vector': user_vector,
        'budget': budget or '',
        'region': region or '',
        'location_type': location_type or '',
        'top_activities': top_activities,
    }
    return render(request, 'home.html', context)


# ---------- DESTINATION DETAIL ----------
@login_required
def destination_detail(request, slug):
    dest = get_object_or_404(Destination, slug=slug)
    
    recent = request.session.get('recently_viewed', [])
    if dest.id in recent:
        recent.remove(dest.id)
    recent.insert(0, dest.id)
    request.session['recently_viewed'] = recent[:4]

    reviews = dest.reviews.all()
    is_favourite = (
        request.user.is_authenticated and
        Favourite.objects.filter(user=request.user, destination=dest).exists()
    )
    weather = get_weather(dest.latitude, dest.longitude)
    form = ReviewForm()

    if request.method == 'POST' and request.user.is_authenticated:
        form = ReviewForm(request.POST)
        if form.is_valid():
            review, created = Review.objects.update_or_create(
                destination=dest, user=request.user,
                defaults=form.cleaned_data
            )
            messages.success(request, "Review saved!")
            return redirect('destination_detail', slug=slug)

    related_destinations = Destination.objects.filter(region=dest.region).exclude(id=dest.id)[:3]

    context = {
        'destination': dest,
        'hostels': dest.hostels.all(),
        'activities': dest.activities.all(),
        'restaurants': dest.restaurants.all(),
        'reviews': reviews,
        'form': form,
        'is_favourite': is_favourite,
        'weather': weather,
        'gallery_images': dest.gallery_images.all(),
        'related_destinations': related_destinations,
    }
    return render(request, 'destination_detail.html', context)


# ---------- SEARCH ----------
@login_required
def search(request):
    q = request.GET.get('q', '').strip()
    region = request.GET.get('region', '')
    budget = request.GET.get('budget', '')
    destination_slug = request.GET.get('destination_slug', '')
    max_price = request.GET.get('max_price', '')
    amenities = request.GET.getlist('amenities')

    results = Destination.objects.all()
    
    if destination_slug:
        results = results.filter(slug=destination_slug)
    if q:
        results = results.filter(
            Q(name__icontains=q) |
            Q(description__icontains=q) |
            Q(hostels__name__icontains=q) |
            Q(activities__name__icontains=q) |
            Q(restaurants__name__icontains=q)
        ).distinct()
    if region:
        results = results.filter(region=region)
    if budget:
        results = results.filter(budget=budget)
    if max_price:
        results = results.filter(hostels__price_per_night__lte=max_price).distinct()
    if amenities:
        for amenity in amenities:
            results = results.filter(hostels__amenities__icontains=amenity).distinct()

    context = {
        'results': results, 
        'q': q, 
        'region': region, 
        'budget': budget,
        'max_price': max_price,
        'selected_amenities': amenities,
    }
    return render(request, 'search.html', context)


# ---------- FAVOURITES ----------
@login_required
def toggle_favourite(request, slug):
    dest = get_object_or_404(Destination, slug=slug)
    fav, created = Favourite.objects.get_or_create(user=request.user, destination=dest)
    if not created:
        fav.delete()
        messages.info(request, f"Removed {dest.name} from favourites.")
    else:
        messages.success(request, f"Added {dest.name} to favourites!")
    return redirect('destination_detail', slug=slug)


@login_required
def favourites_list(request):
    favs = Favourite.objects.filter(user=request.user).select_related('destination')
    return render(request, 'favourites.html', {'favourites': favs})


# ---------- AUTH ----------
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserPreference.objects.create(user=user)
            login(request, user)
            messages.success(request, "Welcome to TourGuide Malawi!")
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})


# ---------- PREFERENCES ----------
@login_required
def edit_preferences(request):
    pref, _ = UserPreference.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = PreferenceForm(request.POST, instance=pref)
        if form.is_valid():
            form.save()
            messages.success(request, "Preferences updated — recommendations refreshed!")
            return redirect('home')
    else:
        form = PreferenceForm(instance=pref)
    return render(request, 'edit_preferences.html', {'form': form})


# ---------- LODGE BOOKINGS ----------
@login_required
def book_room(request, room_id):
    room = get_object_or_404(RoomType, id=room_id)
    
    if request.method == 'POST':
        check_in_str = request.POST.get('check_in')
        check_out_str = request.POST.get('check_out')
        guests = int(request.POST.get('guests', 1))
        special_requests = request.POST.get('special_requests', '')
        
        try:
            check_in = datetime.strptime(check_in_str, '%Y-%m-%d').date()
            check_out = datetime.strptime(check_out_str, '%Y-%m-%d').date()
            
            if check_out <= check_in:
                messages.error(request, "Check-out date must be after check-in date.")
            else:
                booking = Booking.objects.create(
                    user=request.user,
                    room_type=room,
                    check_in=check_in,
                    check_out=check_out,
                    guests=guests,
                    special_requests=special_requests
                )
                booking.calculate_total()
                booking.save()
                
                # --- LODGE BOOKING EMAIL ---
                try:
                    if request.user.email:
                        subject = f"Booking Received: {room.hostel.name}"
                        message = f"Hello {request.user.username},\n\nYour booking for {room.name} at {room.hostel.name} is pending payment.\n\nTotal: MWK {booking.total_price:,.2f}"
                        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [request.user.email], fail_silently=False)
                except Exception as e:
                    print(f"LODGE EMAIL ERROR: {e}")
                # ---------------------------
                
                messages.success(request, f"Lodge booked! Please complete your payment to confirm.")
                return redirect('process_payment', booking_id=booking.id)
        except ValueError:
            messages.error(request, "Invalid date format.")

    context = {'room': room}
    return render(request, 'book_room.html', context)


@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).select_related('room_type__hostel')
    return render(request, 'my_bookings.html', {'bookings': bookings})


@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    if booking.status in ['pending', 'confirmed']:
        booking.status = 'cancelled'
        booking.save()
        messages.info(request, "Your booking has been cancelled.")
    return redirect('my_bookings')


# ---------- DASHBOARD ----------
@login_required
def dashboard(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-created_at')
    car_bookings = CarBooking.objects.filter(user=request.user).order_by('-created_at')
    favourites = Favourite.objects.filter(user=request.user).select_related('destination')
    reviews = Review.objects.filter(user=request.user).select_related('destination').order_by('-created_at')
    pref, _ = UserPreference.objects.get_or_create(user=request.user)

    recent_ids = request.session.get('recently_viewed', [])
    recent_destinations = list(Destination.objects.filter(id__in=recent_ids))
    recent_destinations.sort(key=lambda x: recent_ids.index(x.id))

    context = {
        'bookings': bookings,
        'car_bookings': car_bookings,
        'favourites': favourites,
        'reviews': reviews,
        'preference': pref,
        'recent_destinations': recent_destinations,
    }
    return render(request, 'dashboard.html', context)


# ---------- PROFILE ----------
@login_required
def profile(request):
    user_profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=user_profile)
        
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, "Your profile has been updated successfully!")
            return redirect('profile')
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=user_profile)

    context = {
        'u_form': u_form,
        'p_form': p_form
    }
    return render(request, 'profile.html', context)


# ---------- PLAN TRIP ----------
@login_required
def plan_trip(request):
    destinations = Destination.objects.all().order_by('name')
    return render(request, 'plan_trip.html', {'destinations': destinations})


# ---------- STATIC PAGES ----------
def about(request): return render(request, 'pages/about.html')

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message_text = request.POST.get('message')
        if name and email and message_text:
            ContactMessage.objects.create(name=name, email=email, message=message_text)
            try:
                send_mail(f"New Contact Message from {name}", f"From: {email}\n\n{message_text}", settings.DEFAULT_FROM_EMAIL, [settings.EMAIL_HOST_USER], fail_silently=False)
                messages.success(request, "Message sent successfully!")
            except Exception as e:
                messages.warning(request, "Saved, but email failed.")
            return redirect('contact')
    return render(request, 'pages/contact.html')

def privacy(request): return render(request, 'pages/privacy.html')
def terms(request): return render(request, 'pages/terms.html')
def faqs(request): return render(request, 'pages/faqs.html')
def join_guide(request): return render(request, 'pages/join_guide.html')
def travel_info(request): return render(request, 'pages/travel_info.html')


# ---------- CAR RENTALS ----------
@login_required
def car_rentals(request):
    cars = CarRental.objects.filter(is_available=True)
    return render(request, 'car_rentals.html', {'cars': cars})


@login_required
def book_car(request, car_id):
    car = get_object_or_404(CarRental, id=car_id)
    if request.method == 'POST':
        pickup = request.POST.get('pickup_date')
        dropoff = request.POST.get('return_date')
        try:
            pickup_date = datetime.strptime(pickup, '%Y-%m-%d').date()
            return_date = datetime.strptime(dropoff, '%Y-%m-%d').date()
            if return_date <= pickup_date:
                messages.error(request, "Return date must be after pickup date.")
            else:
                booking = CarBooking.objects.create(user=request.user, car=car, pickup_date=pickup_date, return_date=return_date)
                booking.calculate_total()
                booking.save()
                
                # --- CAR BOOKING EMAIL ---
                try:
                    if request.user.email:
                        subject = f"Car Rental Received: {car.name}"
                        message = f"Hello {request.user.username},\n\nYour car rental for {car.name} ({car.company_name}) is pending payment.\n\nTotal: MWK {booking.total_price:,.2f}"
                        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [request.user.email], fail_silently=False)
                except Exception as e:
                    print(f"CAR EMAIL ERROR: {e}")
                # -------------------------
                
                messages.success(request, f"Car added! Please complete your payment.")
                return redirect('process_car_payment', booking_id=booking.id)
        except ValueError:
            messages.error(request, "Invalid date format.")
    return render(request, 'book_car.html', {'car': car})


# ---------- LODGE PAYMENT (PAYCHANGU) ----------
@login_required
def process_payment(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    
    if booking.is_paid:
        messages.info(request, "This booking is already paid.")
        return redirect('dashboard')

    if request.method == 'POST':
        tx_ref = f"booking_{booking.id}_{uuid.uuid4().hex[:8]}"
        
        payload = {
            "amount": int(booking.total_price),
            "currency": "MWK",
            "email": request.user.email if request.user.email else "customer@tourguidemalawi.com",
            "first_name": request.user.username,
            "last_name": "Guest",
            "callback_url": "https://webhook.site/192abed7-3ea8-4186-927d-d2aee665e32e8", 
            "return_url": request.build_absolute_uri('/payment/callback/'),  # <--- FIXED
            "tx_ref": tx_ref,
            "customization": {
                "title": f"Stay at {booking.room_type.hostel.name}",
                "description": f"Room: {booking.room_type.name}"
            },
            "meta": {"booking_id": booking.id}
        }

        headers = {
            "Accept": "application/json",
            "Authorization": f"Bearer {settings.PAYCHANGU_SECRET_KEY}"
        }

        response = requests.post("https://api.paychangu.com/payment", json=payload, headers=headers)
        
        try:
            data = response.json()
            if data.get('status') == 'success':
                booking.payment_reference = tx_ref
                booking.save()
                return redirect(data['data']['checkout_url'])
            else:
                print("PAYCHANGU ERROR:", data)
                messages.error(request, f"Payment init failed: {data.get('message')}")
        except Exception as e:
            print("PAYCHANGU PARSE ERROR:", response.text)
            messages.error(request, "Could not connect to payment gateway.")

    return render(request, 'payment.html', {'booking': booking})


# ---------- CAR PAYMENT (PAYCHANGU) ----------
@login_required
def process_car_payment(request, booking_id):
    booking = get_object_or_404(CarBooking, id=booking_id, user=request.user)
    
    if booking.is_paid:
        messages.info(request, "This car booking is already paid.")
        return redirect('dashboard')

    if request.method == 'POST':
        tx_ref = f"car_{booking.id}_{uuid.uuid4().hex[:8]}"
        
        payload = {
            "amount": int(booking.total_price),
            "currency": "MWK",
            "email": request.user.email if request.user.email else "customer@tourguidemalawi.com",
            "first_name": request.user.username,
            "last_name": "Guest",
            "callback_url": "https://webhook.site/192abed7-3ea8-4186-927d-d2aee665e32e8",
            "return_url": request.build_absolute_uri('/payment/callback/'),  # <--- FIXED
            "tx_ref": tx_ref,
            "customization": {
                "title": f"Car Rental: {booking.car.name}",
                "description": f"Company: {booking.car.company_name}"
            },
            "meta": {"booking_id": booking.id, "type": "car"}
        }

        headers = {
            "Accept": "application/json",
            "Authorization": f"Bearer {settings.PAYCHANGU_SECRET_KEY}"
        }

        response = requests.post("https://api.paychangu.com/payment", json=payload, headers=headers)
        
        try:
            data = response.json()
            if data.get('status') == 'success':
                booking.payment_reference = tx_ref
                booking.save()
                return redirect(data['data']['checkout_url'])
            else:
                print("PAYCHANGU CAR ERROR:", data)
                messages.error(request, f"Payment init failed: {data.get('message')}")
        except Exception as e:
            print("PAYCHANGU CAR PARSE ERROR:", response.text)
            messages.error(request, "Could not connect to payment gateway.")

    return render(request, 'car_payment.html', {'booking': booking})


# ---------- CALLBACK (WITH RECEIPT EMAILS) ----------
@login_required
def payment_callback(request):
    tx_ref = request.GET.get('tx_ref')
    status = request.GET.get('status')

    if not tx_ref:
        messages.error(request, "Invalid payment response.")
        return redirect('dashboard')

    headers = {
        "Accept": "application/json",
        "Authorization": f"Bearer {settings.PAYCHANGU_SECRET_KEY}"
    }

    verify_response = requests.get(f"https://api.paychangu.com/verify-payment/{tx_ref}", headers=headers)
    
    if verify_response.status_code == 200:
        verify_data = verify_response.json()
        if verify_data.get('status') == 'success':
            # --- CHECK IF LODGE BOOKING ---
            try:
                booking = Booking.objects.get(payment_reference=tx_ref, user=request.user)
                booking.is_paid = True
                booking.status = 'confirmed'
                booking.payment_method = 'PayChangu'
                booking.save()
                
                # SEND EMAIL RECEIPT
                try:
                    if request.user.email:
                        subject = f"Payment Received: {booking.room_type.hostel.name}"
                        message = f"""
Hello {request.user.username},

Your payment has been successfully received and your booking is CONFIRMED! 🎉

Receipt Details:
------------------------------------------
Property: {booking.room_type.hostel.name}
Room: {booking.room_type.name}
Check-in: {booking.check_in}
Check-out: {booking.check_out}
Total Paid: MWK {booking.total_price:,.2f}
Transaction Ref: {tx_ref}
------------------------------------------

Thank you for choosing TourGuide Malawi!
                        """
                        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [request.user.email], fail_silently=False)
                except Exception as e:
                    print(f"Receipt email failed: {e}")
                    
                messages.success(request, "Payment successful! Your lodge booking is confirmed. 🎉")
            except Booking.DoesNotExist:
                # --- CHECK IF CAR BOOKING ---
                try:
                    booking = CarBooking.objects.get(payment_reference=tx_ref, user=request.user)
                    booking.is_paid = True
                    booking.status = 'confirmed'
                    booking.save()
                    
                    # SEND EMAIL RECEIPT
                    try:
                        if request.user.email:
                            subject = f"Payment Received: {booking.car.name}"
                            message = f"""
Hello {request.user.username},

Your payment has been successfully received and your car rental is CONFIRMED! 🚗

Receipt Details:
------------------------------------------
Car: {booking.car.name}
Company: {booking.car.company_name}
Pickup Date: {booking.pickup_date}
Return Date: {booking.return_date}
Total Paid: MWK {booking.total_price:,.2f}
Transaction Ref: {tx_ref}
------------------------------------------

Thank you for choosing TourGuide Malawi!
                            """
                            send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [request.user.email], fail_silently=False)
                    except Exception as e:
                        print(f"Receipt email failed: {e}")
                        
                    messages.success(request, "Payment successful! Your car rental is confirmed. 🚗")
                except CarBooking.DoesNotExist:
                    messages.error(request, "Booking not found for this payment.")
        else:
            messages.error(request, "Payment verification failed.")
    else:
        messages.error(request, "Could not verify payment with gateway.")

    return redirect('dashboard')


# ---------- ADMIN ANALYTICS ----------
@staff_member_required
def admin_analytics(request):
    total_bookings = Booking.objects.exclude(status='cancelled').count()
    total_revenue = Booking.objects.filter(is_paid=True).aggregate(Sum('total_price'))['total_price__sum'] or 0
    total_users = User.objects.count()
    
    popular_destinations = Destination.objects.annotate(
        booking_count=Count('hostels__room_types__booking')
    ).order_by('-booking_count')[:5]

    top_lodges = Hostel.objects.annotate(
        dest_rating=Count('destination__reviews')
    ).order_by('-dest_rating')[:5]

    context = {
        'total_bookings': total_bookings,
        'total_revenue': total_revenue,
        'total_users': total_users,
        'popular_destinations': popular_destinations,
        'top_lodges': top_lodges,
    }
    return render(request, 'admin_analytics.html', context)