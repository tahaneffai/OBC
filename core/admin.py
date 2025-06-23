from django.contrib import admin
from .models import Driver, Vehicle, Trip

@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'license_number', 'phone_number', 'rating', 'is_active')
    list_filter = ('is_active', 'rating')
    search_fields = ('first_name', 'last_name', 'license_number', 'phone_number', 'email')
    ordering = ('-created_at',)

@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('license_plate', 'make', 'model', 'year', 'vehicle_type', 'current_driver', 'is_active')
    list_filter = ('is_active', 'vehicle_type', 'year')
    search_fields = ('license_plate', 'make', 'model')
    raw_id_fields = ('current_driver',)
    ordering = ('-created_at',)

@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = ('id', 'driver', 'vehicle', 'start_location', 'end_location', 'start_time', 'status', 'fare')
    list_filter = ('status', 'start_time')
    search_fields = ('start_location', 'end_location', 'driver__first_name', 'driver__last_name')
    raw_id_fields = ('driver', 'vehicle')
    date_hierarchy = 'start_time'
    ordering = ('-start_time',)
