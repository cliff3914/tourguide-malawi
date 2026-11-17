from django.contrib import admin
from .models import (
    Destination, Hostel, RoomType, Booking,
    Activity, Restaurant, Review, Favourite, UserPreference
)
from .models import Destination, Hostel, RoomType, Booking, Activity, Restaurant, Review, Favourite, UserPreference, CarRental, CarBooking
from .models import ContactMessage


# ---------------------------------------------------------
# DESTINATION ADMIN
# ---------------------------------------------------------
@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = (
        'name', 'location_type', 'region', 'budget',
        'wildlife', 'lake_beach', 'mountains', 'culture', 'adventure'
    )
    list_filter = ('location_type', 'region', 'budget')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    list_per_page = 25

    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'region', 'location_type', 'description')
        }),
        ('Location', {
            'fields': ('latitude', 'longitude')
        }),
        ('Practical Info', {
            'fields': ('entry_fee', 'opening_hours', 'best_time_to_visit', 'website', 'phone')
        }),
                ('Media', {
            'fields': ('image', 'image_url')
        }),
        ('Feature Vector (0–5)', {
            'fields': ('wildlife', 'lake_beach', 'mountains', 'culture', 'adventure'),
            'description': 'Rate how strongly this destination offers each experience.'
        }),
        ('Budget', {
            'fields': ('budget',)
        }),
    )

# ---------------------------------------------------------
# HOSTEL & ROOM TYPE ADMIN
# ---------------------------------------------------------
class RoomTypeInline(admin.TabularInline):
    """Allows adding Room Types directly inside the Hostel admin page."""
    model = RoomType
    extra = 1
    fields = ('name', 'price_per_night', 'capacity', 'quantity_available')

@admin.register(Hostel)
class HostelAdmin(admin.ModelAdmin):
    list_display = ('name', 'destination', 'type', 'price_per_night')
    list_filter = ('type', 'destination__region')
    search_fields = ('name', 'destination__name')
    inlines = [RoomTypeInline]

@admin.register(RoomType)
class RoomTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'hostel', 'price_per_night', 'capacity', 'quantity_available')
    list_filter = ('hostel__destination',)

# ---------------------------------------------------------
# BOOKING ADMIN
# ---------------------------------------------------------
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'room_type', 'check_in', 'check_out', 'total_price', 'status')
    list_filter = ('status', 'check_in')
    search_fields = ('user__username', 'room_type__hostel__name')
    readonly_fields = ('total_price', 'created_at')

# ---------------------------------------------------------
# ACTIVITY, RESTAURANT, REVIEW, FAVOURITE, PREFERENCE ADMIN
# ---------------------------------------------------------
@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ('name', 'destination', 'price', 'duration_hours')

@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('name', 'destination', 'cuisine')
    search_fields = ('name', 'destination__name', 'cuisine')
    # The 'menu' field will automatically appear in the edit form.

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('destination', 'user', 'rating', 'created_at')
    list_filter = ('rating',)

admin.site.register(Favourite)
admin.site.register(UserPreference)

@admin.register(CarRental)
class CarRentalAdmin(admin.ModelAdmin):
    list_display = ('name', 'company_name', 'car_type', 'location', 'price_per_day', 'is_available')
    list_filter = ('company_name', 'car_type')

@admin.register(CarBooking)
class CarBookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'car', 'pickup_date', 'return_date', 'total_price', 'status')

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created_at')
    readonly_fields = ('name', 'email', 'message', 'created_at')