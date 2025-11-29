from rest_framework_simplejwt.tokens import RefreshToken
from .models import (UserProfile, City, Property,
                     Booking, Review)
from .serializers import ( CityListSerializer,UserRegisterSerializer,
                          CityDetailSerializer,PropertyListSerializer, BookingCreateSerializer
                          ,PropertyDetailSerializer, LoginSerializer,ReviewCreateSerializer,
                          BookingStatusListSerializer, BookingStatusDetailSerializer,
                           UserProfileEditSerializer)
from .permissions import GuestPermission, HostPermission
from rest_framework import viewsets, generics, status, permissions
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .filters import PropertyFilter
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView

class RegisterView(generics.CreateAPIView):
    serializer_class = UserRegisterSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class CustomLoginView(TokenObtainPairView):
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
        except Exception:
            return Response({"detail": "Неверные учетные данные"}, status=status.HTTP_401_UNAUTHORIZED)

        user = serializer.validated_data
        return Response(serializer.data, status=status.HTTP_200_OK)


class LogoutView(generics.GenericAPIView):
    def post(self, request, *args, **kwargs):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response(status=status.HTTP_400_BAD_REQUEST)



class UserProfileEditView(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileEditSerializer

    def get_queryset(self):
        return UserProfile.objects.filter(id=self.request.user.id)


class CityListAPIView(generics.ListAPIView):
    queryset = City.objects.all()
    serializer_class = CityListSerializer


class CityDetailAPIView(generics.RetrieveAPIView):
    queryset = City.objects.all()
    serializer_class = CityDetailSerializer



class PropertyListAPIView(generics.ListAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertyListSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = PropertyFilter
    search_fields = 'property_name'
    ordering_fields = ['price', 'create_date']


class PropertyDetailAPIView(generics.RetrieveAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertyDetailSerializer
    permission_classes = [permissions.IsAuthenticated]


class BookingCreateAPView(generics.CreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingCreateSerializer
    permission_classes = [GuestPermission]

    def get_queryset(self):
        return Booking.objects.filter(guest=self.request.user)


class BookingStatusListView(generics.ListAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingStatusListSerializer

    def get_queryset(self):
        return Booking.objects.filter(guest=self.request.user)


class BookingStatusDetailView(generics.RetrieveAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingStatusDetailSerializer

    def get_queryset(self):
        return Booking.objects.filter(guest=self.request.user)


class BookingStatusListHostView(generics.ListAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingStatusListSerializer
    permission_classes = [HostPermission]

    def get_queryset(self):
        return Booking.objects.filter(property__owner=self.request.user)

class BookingStatusHostView(generics.RetrieveUpdateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingStatusDetailSerializer
    #permission_classes = [HostPermission]

    def get_queryset(self):
        return Booking.objects.filter(property__owner=self.request.user)


class ReviewCreateAPIView(generics.CreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewCreateSerializer
    permission_classes = [GuestPermission]


class ReviewEditAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewCreateSerializer
    permission_classes = [GuestPermission]

    def get_queryset(self):
        return Review.objects.filter(guest=self)