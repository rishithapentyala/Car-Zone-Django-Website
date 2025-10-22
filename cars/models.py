from django.db import models

class Car(models.Model):
    CONDITION_CHOICES = [
        ('brand_new', 'Brand New'),
        ('new', 'New'),
        ('semi_new', 'Semi New'),
        ('damaged', 'Damaged'),
        ('used', 'Used'),
    ]

    TRANSMISSION_CHOICES = [
        ('manual', 'Manual'),
        ('auto', 'Automatic'),
        ('tiptronic', 'Tiptronic'),
        ('6_speed_manual', '6-speed Manual'),  # Avoid hyphens in db keys
    ]

    CATEGORY_CHOICES = [
        ('luxury_car', 'Luxury Car'),
        ('pickup_truck', 'Pickup Truck'),
        ('minivan', 'Minivan'),
        ('truck', 'Truck'),
        ('sports_car', 'Sports Car'),
        ('wagon', 'Wagon'),
    ]

    title = models.CharField(max_length=200)  # e.g., "Lamborghini Huracán"
    price = models.DecimalField(max_digits=10, decimal_places=2)
    country = models.CharField(max_length=100)
    condition = models.CharField(max_length=20, choices=CONDITION_CHOICES, default='used')
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    transmission = models.CharField(max_length=20, choices=TRANSMISSION_CHOICES)
    mileage = models.IntegerField()
    fuel_type = models.CharField(max_length=50)
    color = models.CharField(max_length=50)  # e.g., "Lime Gold Metallic"
    year = models.IntegerField()
    description = models.TextField(blank=True)

    # Additional details
    address = models.CharField(max_length=255, blank=True)  # e.g., "123 Kathal St. Tampa City"
    body_style = models.CharField(max_length=50, blank=True)  # e.g., "Convertible"
    engine = models.CharField(max_length=100, blank=True)  # e.g., "3.4L Mid-Engine V6"
    drivetrain = models.CharField(max_length=50, blank=True)  # e.g., "Rear Wheel Drive"
    interior = models.CharField(max_length=100, blank=True)  # e.g., "Agate Grey"
    miles = models.IntegerField(null=True, blank=True)  # e.g., 12 miles
    doors = models.IntegerField(null=True, blank=True)
    passengers = models.IntegerField(null=True, blank=True)
    vin = models.CharField(max_length=100, blank=True)  # Vehicle Identification Number
    fuel_mileage_city = models.IntegerField(null=True, blank=True)
    fuel_mileage_hwy = models.IntegerField(null=True, blank=True)
    owners = models.CharField(max_length=50, blank=True)  # e.g., "N/A" or a number
    warranty = models.CharField(max_length=100, blank=True)  # e.g., "3 Years Limited"

    photo = models.ImageField(upload_to='photos/%Y/%m/%d/', blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
