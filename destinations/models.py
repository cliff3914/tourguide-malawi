from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.urls import reverse


class Destination(models.Model):
    REGION_CHOICES = [
        ('Northern', 'Northern Malawi'),
        ('Central', 'Central Malawi'),
        ('Southern', 'Southern Malawi'),
    ]
    BUDGET_CHOICES = [
        ('low', 'Budget (< MWK 50,000/day)'),
        ('mid', 'Mid-range (MWK 50,000–150,000/day)'),
        ('high', 'Luxury (> MWK 150,000/day)'),
    ]
    LOCATION_TYPES = [
        ('park', 'National Park / Reserve'),
        ('lake', 'Lake / Beach'),
        ('river', 'River / Waterfall'),
        ('dam', 'Dam / Reservoir'),
        ('mountain', 'Mountain / Plateau'),
        ('island', 'Island'),
        ('cultural', 'Cultural Site'),
    ]

    name = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    region = models.CharField(max_length=20, choices=REGION_CHOICES)
    location_type = models.CharField(max_length=20, choices=LOCATION_TYPES, default='park')
    description = models.TextField()

    # Location
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)

    # Practical info
    entry_fee = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True,
        help_text="Entry fee in MWK (leave blank if free)"
    )
    opening_hours = models.CharField(max_length=200, blank=True, help_text="e.g. 6:00 AM – 6:00 PM")
    best_time_to_visit = models.CharField(max_length=200, blank=True, help_text="e.g. May – October (dry season)")
    website = models.URLField(blank=True)
    phone = models.CharField(max_length=50, blank=True)

    # Media
    image = models.ImageField(upload_to='destinations/', blank=True, null=True)
    image_url = models.URLField(blank=True, help_text="Paste a direct image link here (e.g., from Unsplash or Wikipedia)")

    # 5-dimension feature vector (0–5)
    wildlife = models.PositiveSmallIntegerField(default=0, validators=[MinValueValidator(0), MaxValueValidator(5)])
    lake_beach = models.PositiveSmallIntegerField(default=0, validators=[MinValueValidator(0), MaxValueValidator(5)])
    mountains = models.PositiveSmallIntegerField(default=0, validators=[MinValueValidator(0), MaxValueValidator(5)])
    culture = models.PositiveSmallIntegerField(default=0, validators=[MinValueValidator(0), MaxValueValidator(5)])
    adventure = models.PositiveSmallIntegerField(default=0, validators=[MinValueValidator(0), MaxValueValidator(5)])

    budget = models.CharField(max_length=10, choices=BUDGET_CHOICES, default='mid')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('destination_detail', args=[self.slug])

    def feature_vector(self):
        return [self.wildlife, self.lake_beach, self.mountains, self.culture, self.adventure]

    def average_rating(self):
        reviews = self.reviews.all()
        if not reviews:
            return 0
        return round(sum(r.rating for r in reviews) / len(reviews), 1)


class Hostel(models.Model):
    TYPE_CHOICES = [
        ('hostel', 'Hostel'),
        ('lodge', 'Lodge'),
        ('hotel', 'Hotel'),
        ('camp', 'Camp / Safari Tent'),
        ('guesthouse', 'Guesthouse'),
    ]
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='hostels')
    name = models.CharField(max_length=200)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='lodge')
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2, help_text="Starting price in MWK")
    description = models.TextField(blank=True)
    contact = models.CharField(max_length=100, blank=True)
    
    # New fields for a richer directory
    amenities = models.TextField(blank=True, help_text="Comma-separated (e.g. WiFi, Pool, Restaurant)")
    website = models.URLField(blank=True)
    image = models.ImageField(upload_to='hostels/', blank=True, null=True)
    image_url = models.URLField(blank=True, help_text="Paste a direct image link here")

    def __str__(self):
        return f"{self.name} ({self.destination.name})"


class Activity(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='activities')
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    duration_hours = models.PositiveSmallIntegerField(default=2)

    def __str__(self):
        return f"{self.name} @ {self.destination.name}"


class Restaurant(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='restaurants')
    name = models.CharField(max_length=200)
    cuisine = models.CharField(max_length=100, blank=True)
    menu = models.TextField(blank=True, help_text="List of available dishes, separated by commas or new lines.")

    def __str__(self):
        return f"{self.name} ({self.destination.name})"


class Review(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        unique_together = ('destination', 'user')

    def __str__(self):
        return f"{self.user.username} -> {self.destination.name} ({self.rating}★)"


class Favourite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favourites')
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'destination')

    def __str__(self):
        return f"{self.user.username} ♥ {self.destination.name}"


class UserPreference(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='preference')
    wildlife = models.PositiveSmallIntegerField(default=3)
    lake_beach = models.PositiveSmallIntegerField(default=3)
    mountains = models.PositiveSmallIntegerField(default=3)
    culture = models.PositiveSmallIntegerField(default=3)
    adventure = models.PositiveSmallIntegerField(default=3)
    budget = models.CharField(max_length=10, default='mid')
    updated_at = models.DateTimeField(auto_now=True)

    def to_vector(self):
        return [self.wildlife, self.lake_beach, self.mountains, self.culture, self.adventure]

    def __str__(self):
        return f"{self.user.username} preferences"


class RoomType(models.Model):
    """Different room options at a lodge (e.g., Standard, Deluxe, Family)."""
    hostel = models.ForeignKey(Hostel, on_delete=models.CASCADE, related_name='room_types')
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)
    capacity = models.PositiveSmallIntegerField(default=2, help_text="Max number of guests")
    quantity_available = models.PositiveSmallIntegerField(default=1, help_text="How many rooms of this type exist")
    image = models.ImageField(upload_to='rooms/', blank=True, null=True)

    def __str__(self):
        return f"{self.name} - {self.hostel.name} (MWK {self.price_per_night})"


class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending Payment'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    room_type = models.ForeignKey(RoomType, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    guests = models.PositiveSmallIntegerField(default=1)
    total_price = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    special_requests = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    # Payment fields
    payment_method = models.CharField(max_length=50, blank=True, null=True)
    is_paid = models.BooleanField(default=False)
    payment_reference = models.CharField(max_length=100, blank=True, null=True)
    
    def __str__(self):
        return f"Booking {self.id} - {self.user.username} at {self.room_type.hostel.name}"
    
    def calculate_total(self):
        """Calculate total nights × price."""
        nights = (self.check_out - self.check_in).days
        if nights > 0:
            self.total_price = nights * self.room_type.price_per_night
        return self.total_price


class CarRental(models.Model):
    CAR_TYPES = [
        ('suv', 'SUV / 4x4'),
        ('sedan', 'Sedan'),
        ('minivan', 'Minivan'),
        ('pickup', 'Pickup Truck'),
    ]
    company_name = models.CharField(max_length=100, default="Independent Provider")
    contact_phone = models.CharField(max_length=50, blank=True)
    name = models.CharField(max_length=100)
    car_type = models.CharField(max_length=20, choices=CAR_TYPES, default='suv')
    price_per_day = models.DecimalField(max_digits=10, decimal_places=2)
    transmission = models.CharField(max_length=20, default='Automatic')
    seats = models.PositiveIntegerField(default=5)
    location = models.CharField(max_length=100, help_text="e.g., Lilongwe, Blantyre, Mzuzu")
    image_url = models.URLField(blank=True, null=True)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.company_name})"


class CarBooking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='car_bookings')
    car = models.ForeignKey(CarRental, on_delete=models.CASCADE)
    pickup_date = models.DateField()
    return_date = models.DateField()
    total_price = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    
    # Payment fields
    payment_method = models.CharField(max_length=50, blank=True, null=True)
    is_paid = models.BooleanField(default=False)
    payment_reference = models.CharField(max_length=100, blank=True, null=True)

    def calculate_total(self):
        days = (self.return_date - self.pickup_date).days
        if days > 0:
            self.total_price = days * self.car.price_per_day
        return self.total_price

    def __str__(self):
        return f"Car Booking {self.id} - {self.user.username}"


class DestinationImage(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='gallery_images')
    image_url = models.URLField(help_text="Paste a direct image link here")
    caption = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f"Image for {self.destination.name}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name} ({self.email})"


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True) # <-- ADDED BACK
    phone_number = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"