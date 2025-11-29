from django.contrib.auth.models import AbstractUser
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


class UserProfile(AbstractUser):
    RoleChoices = (
        ('guest', 'guest'),
        ('host', 'host')
    )
    role = models.CharField(max_length=10, choices=RoleChoices, default='guest')
    phone_number = PhoneNumberField(null=True, blank=True)
    avatar = models.ImageField(upload_to='user_images')
    age = models.PositiveSmallIntegerField(validators=[MaxValueValidator(70), MinValueValidator(18)], null=True, blank=True)

    def __str__(self):
        return f'{self.first_name},'

class City(models.Model):
    city_name = models.CharField(max_length=32, unique=True)

    def __str__(self):
        return self.city_name


class Service (models.Model):
    service_name = models.CharField(max_length=32, unique=True)
    service_image = models.ImageField(upload_to='service_images')

    def __str__(self):
        return self.service_name


class Property(models.Model):
    property_name = models.CharField(max_length=52)
    price = models.PositiveIntegerField()
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='properties')
    address = models.CharField(max_length=100)
    Property_Choices = (
        ('apartment', 'apartment'),
        ('house', 'house'),
        ('studio', 'studio')
    )
    property_type = models.CharField(choices=Property_Choices, max_length=15)
    description = models.TextField()
    service = models.ManyToManyField(Service)
    Rules_Choices = (
        ('no_smoking', 'no_smoking'),
        ('pets_allowed', 'pets_allowed'),
        ('no_alcohol', 'no_alcohol'),
        ('no restrictions', 'no restrictions')

    )
    rules = models.CharField(choices=Rules_Choices, max_length=50)
    max_guests = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)])
    bedrooms = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(3)])
    bathrooms =  models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(3)])
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    is_active = models.BooleanField()
    crated_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.property_name


    def get_avg_rating(self):
        rating = self.reviews.all()
        if rating.exists():
            return sum([i.rating for i in rating]) / rating.count()
        return 0

class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='property_images')

    def __str__(self):
        return f'{self.property}'


class Booking(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE)
    guest = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    Status_Choices = (
        ('pending', 'pending'),
        ('approved', 'approved'),
        ('rejected', 'rejected'),
        ('cancelled', 'cancelled')
    )
    status = models.CharField(choices=Status_Choices, max_length=15)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.property}, {self.guest}'


class Review(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='reviews')
    guest = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(choices=[(i,str(i)) for i in range(1,6)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.property}, {self.guest}'