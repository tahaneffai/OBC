from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import DriverViewSet, VehicleViewSet, TripViewSet

router = DefaultRouter()
router.register(r'drivers', DriverViewSet)
router.register(r'vehicles', VehicleViewSet)
router.register(r'trips', TripViewSet)

urlpatterns = [
    path('', include(router.urls)),
] 