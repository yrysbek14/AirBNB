from django.urls import path, include
from rest_framework import routers
from .views import (CityListAPIView,RegisterView,UserProfileEditView,
                    PropertyDetailAPIView, BookingCreateAPView, ReviewCreateAPIView,
                    PropertyListAPIView, CityDetailAPIView, LogoutView,
                    CustomLoginView, ReviewEditAPIView, BookingStatusListView,
                    BookingStatusDetailView, BookingStatusHostView, BookingStatusListHostView)


router = routers.DefaultRouter()
router.register('users', UserProfileEditView)



urlpatterns = [
    path('',include(router.urls)),
    path('property/', PropertyListAPIView.as_view(), name='property_list'),
    path('property/<int:pk>/',PropertyDetailAPIView.as_view(), name='property_detail'),
    path('city/', CityListAPIView.as_view(), name='city_list'),
    path('city/<int:pk>/', CityDetailAPIView.as_view(), name='city_detail'),
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('auth/login/', CustomLoginView.as_view(),name='login'),
    path('auth/logout/', LogoutView.as_view(), name='logout'),
    path('review/create/', ReviewCreateAPIView.as_view(), name='review_create'),
    path('review/create/<int:pk>/', ReviewEditAPIView.as_view(), name='review_edit'),
    path('booking_create/', BookingCreateAPView.as_view(), name='create_booking'),
    path('booking/status/', BookingStatusListView.as_view(), name='booking_list'),
    path('booking/status/<int:pk>/', BookingStatusDetailView.as_view(), name='booking_detail'),
    path('booking_host/', BookingStatusListHostView.as_view(), name='host_booking_list'),
    path('booking_host/<int:pk>/', BookingStatusHostView.as_view(), name='host_booking')
]
