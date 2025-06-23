from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.urls import reverse_lazy
from django.contrib import messages
from django.utils import timezone
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .models import Driver, Vehicle, Trip
from .forms import TripForm, TripEditForm, CustomUserCreationForm, CustomAuthenticationForm, UserProfileForm

# Create your views here.

def home(request):
    context = {
        'active_drivers_count': Driver.objects.filter(is_active=True).count(),
        'completed_trips_count': Trip.objects.filter(status='completed').count(),
        'available_vehicles_count': Vehicle.objects.filter(is_active=True).count(),
    }
    return render(request, 'core/home.html', context)

class DriverListView(ListView):
    model = Driver
    template_name = 'core/driver_list.html'
    context_object_name = 'drivers'
    paginate_by = 10

class DriverDetailView(DetailView):
    model = Driver
    template_name = 'core/driver_detail.html'
    context_object_name = 'driver'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        driver = self.get_object()
        context['active_trips'] = driver.trips.filter(status='in_progress')
        context['recent_trips'] = driver.trips.exclude(status='in_progress')[:5]
        return context

class VehicleListView(ListView):
    model = Vehicle
    template_name = 'core/vehicle_list.html'
    context_object_name = 'vehicles'
    paginate_by = 10

class VehicleDetailView(DetailView):
    model = Vehicle
    template_name = 'core/vehicle_detail.html'
    context_object_name = 'vehicle'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        vehicle = self.get_object()
        context['active_trips'] = vehicle.trips.filter(status='in_progress')
        context['recent_trips'] = vehicle.trips.exclude(status='in_progress')[:5]
        return context

class TripListView(ListView):
    model = Trip
    template_name = 'core/trip_list.html'
    context_object_name = 'trips'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        status = self.request.GET.get('status')
        driver_id = self.request.GET.get('driver')
        date_from = self.request.GET.get('date_from')
        date_to = self.request.GET.get('date_to')

        if status:
            queryset = queryset.filter(status=status)
        if driver_id:
            queryset = queryset.filter(driver_id=driver_id)
        if date_from:
            queryset = queryset.filter(start_time__gte=date_from)
        if date_to:
            queryset = queryset.filter(start_time__lte=date_to)

        return queryset.order_by('-start_time')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['drivers'] = Driver.objects.filter(is_active=True)
        return context

class TripDetailView(DetailView):
    model = Trip
    template_name = 'core/trip_detail.html'
    context_object_name = 'trip'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['duration'] = self.object.duration()
        return context

class TripCreateView(CreateView):
    model = Trip
    form_class = TripForm
    template_name = 'core/trip_form.html'
    success_url = reverse_lazy('core:trip_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Trip created successfully.')
        return response

class TripUpdateView(UpdateView):
    model = Trip
    form_class = TripEditForm
    template_name = 'core/trip_form.html'
    success_url = reverse_lazy('core:trip_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Trip updated successfully.')
        return response

def change_trip_status(request, pk, new_status):
    trip = get_object_or_404(Trip, pk=pk)
    
    if new_status == 'start' and trip.status == 'pending':
        trip.status = 'in_progress'
        trip.start_time = timezone.now()
        messages.success(request, 'Trip started successfully.')
    elif new_status == 'complete' and trip.status == 'in_progress':
        trip.status = 'completed'
        trip.end_time = timezone.now()
        messages.success(request, 'Trip completed successfully.')
    elif new_status == 'cancel' and trip.status in ['pending', 'in_progress']:
        trip.status = 'cancelled'
        if trip.status == 'in_progress':
            trip.end_time = timezone.now()
        messages.success(request, 'Trip cancelled successfully.')
    else:
        messages.error(request, 'Invalid status change.')
        return redirect('core:trip_detail', pk=pk)
    
    trip.save()
    return redirect('core:trip_detail', pk=pk)

def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('dashboard:index')
    else:
        form = CustomUserCreationForm()
    return render(request, 'core/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = CustomAuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, 'Login successful!')
            return redirect('dashboard:index')
    else:
        form = CustomAuthenticationForm()
    return render(request, 'core/login.html', {'form': form})

@login_required
def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('core:home')

@login_required
def profile_view(request):
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('core:profile')
    else:
        form = UserProfileForm(instance=request.user)
    return render(request, 'core/profile.html', {'form': form})
