from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Driver, Vehicle, Trip

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'phone_number', 'address', 'is_driver', 'is_passenger')
        read_only_fields = ('id',)

class VehicleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehicle
        fields = '__all__'

class DriverSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    vehicle = VehicleSerializer(read_only=True)

    class Meta:
        model = Driver
        fields = '__all__'

class TripSerializer(serializers.ModelSerializer):
    driver = DriverSerializer(read_only=True)
    passenger = UserSerializer(read_only=True)

    class Meta:
        model = Trip
        fields = '__all__'
        read_only_fields = ('status', 'start_time', 'end_time')

    def create(self, validated_data):
        # Set default status to 'pending' for new trips
        validated_data['status'] = 'pending'
        return super().create(validated_data) 