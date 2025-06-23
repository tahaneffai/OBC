from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from .models import Driver, Vehicle, Trip
from .serializers import DriverSerializer, VehicleSerializer, TripSerializer

class DriverViewSet(viewsets.ModelViewSet):
    queryset = Driver.objects.all()
    serializer_class = DriverSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = Driver.objects.all()
        if not self.request.user.is_staff:
            queryset = queryset.filter(user=self.request.user)
        return queryset

class VehicleViewSet(viewsets.ModelViewSet):
    queryset = Vehicle.objects.all()
    serializer_class = VehicleSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = Vehicle.objects.all()
        if not self.request.user.is_staff:
            queryset = queryset.filter(driver__user=self.request.user)
        return queryset

class TripViewSet(viewsets.ModelViewSet):
    queryset = Trip.objects.all()
    serializer_class = TripSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = Trip.objects.all()
        if not self.request.user.is_staff:
            if self.request.user.is_driver:
                queryset = queryset.filter(driver__user=self.request.user)
            else:
                queryset = queryset.filter(passenger=self.request.user)
        return queryset

    @action(detail=True, methods=['post'])
    def start_trip(self, request, pk=None):
        trip = self.get_object()
        if trip.status != 'pending':
            return Response(
                {'error': 'Trip cannot be started'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        trip.status = 'in_progress'
        trip.start_time = timezone.now()
        trip.save()
        
        return Response(TripSerializer(trip).data)

    @action(detail=True, methods=['post'])
    def complete_trip(self, request, pk=None):
        trip = self.get_object()
        if trip.status != 'in_progress':
            return Response(
                {'error': 'Trip is not in progress'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        trip.status = 'completed'
        trip.end_time = timezone.now()
        trip.save()
        
        return Response(TripSerializer(trip).data)

    @action(detail=True, methods=['post'])
    def cancel_trip(self, request, pk=None):
        trip = self.get_object()
        if trip.status not in ['pending', 'in_progress']:
            return Response(
                {'error': 'Trip cannot be cancelled'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        trip.status = 'cancelled'
        if not trip.end_time:
            trip.end_time = timezone.now()
        trip.save()
        
        return Response(TripSerializer(trip).data) 