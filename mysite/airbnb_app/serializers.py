from rest_framework import serializers
from .models import (UserProfile, City, Service, Property,
                     PropertyImage, Booking, Review)
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'last_name',
                  'age', 'phone_number')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user



class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'avatar']


class UserProfileEditSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name']


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['service_name']


class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = ['image']


class PropertyListSerializer(serializers.ModelSerializer):
    images = PropertyImageSerializer(many=True, read_only=True)
    get_avg_rating = serializers.SerializerMethodField()

    class Meta:
        model = Property
        fields = ['id', 'property_name', 'images',
                  'price', 'is_active', 'get_avg_rating']


    def get_avg_rating(self, obj):
        return obj.get_avg_rating()


class CityListSerializer(serializers.ModelSerializer):
    properties = PropertyListSerializer(many=True, read_only=True)

    class Meta:
        model = City
        fields = ['id', 'city_name', 'properties']


class CityDetailSerializer(serializers.ModelSerializer):
    properties = PropertyListSerializer(many=True, read_only=True)

    class Meta:
        model = City
        fields = ['city_name', 'properties']

class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'


class ReviewSerializer(serializers.ModelSerializer):
    guest = UserProfileSerializer()
    created_at = serializers.DateTimeField(format='%d-%m-%Y %H:%M')
    class Meta:
        model = Review
        fields = ['id', 'guest', 'rating', 'comment', 'created_at']


class PropertyDetailSerializer(serializers.ModelSerializer):
    city = CitySerializer()
    images = PropertyImageSerializer(many=True, read_only=True)
    reviews = ReviewSerializer(many=True,read_only=True)
    service = ServiceSerializer(many=True, read_only=True)
    owner = UserProfileSerializer()

    class Meta:
        model = Property
        fields = ['property_name', 'description', 'price',
                  'city', 'property_type', 'rules', 'max_guests',
                  'bedrooms', 'bathrooms', 'service', 'images',
                  'owner', 'reviews']



class BookingStatusListSerializer(serializers.ModelSerializer):
    property = PropertyListSerializer()
    class Meta:
        model = Booking
        fields = ['id', 'property', 'status',]


class BookingStatusDetailSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(format='%d-%m-%Y %H:%M')
    property = PropertyListSerializer()
    guest = UserProfileSerializer()
    class Meta:
        model = Booking
        fields = ['id', 'property', 'guest', 'check_in',
                  'check_out','status', 'created_at']


class BookingCreateSerializer(serializers.ModelSerializer):
    property = PropertyListSerializer()
    class Meta:
        model = Booking
        fields = ['property', 'check_in', 'check_out']