from django.shortcuts import render
from course_manager.models import Course
from django.db.models import Count, Avg, Max, Min, Sum
from django.utils import timezone

# Create your views here.

def dashboard_home(request):
    # Fetch real data from the Course model
    completed_courses = Course.objects.filter(status='completed')
    total_completed = completed_courses.count()
    
    # Calculate total income and average fare
    total_income = completed_courses.aggregate(total=Sum('price'))['total'] or 0
    avg_fare = completed_courses.aggregate(avg=Avg('price'))['avg'] or 0

    # Get most frequent destinations
    destinations = {}
    for course in completed_courses:
        location = course.end_location or 'Unknown Location'
        if location in destinations:
            destinations[location] += 1
        else:
            destinations[location] = 1
    most_frequent = sorted(destinations.items(), key=lambda x: x[1], reverse=True)[:4]

    # Get trip durations
    duration_stats = completed_courses.aggregate(
        longest=Max('duration'),
        shortest=Min('duration')
    )
    longest_trip = duration_stats['longest'] or 0
    shortest_trip = duration_stats['shortest'] or 0

    # Today's courses
    today = timezone.now().date()
    today_courses = Course.objects.filter(created_at__date=today)
    today_count = today_courses.count()
    today_income = today_courses.aggregate(total=Sum('price'))['total'] or 0
    today_distance = today_courses.aggregate(total=Sum('distance'))['total'] or 0

    context = {
        'total_completed': total_completed,
        'total_income': total_income,
        'avg_fare': avg_fare,
        'most_frequent': most_frequent,
        'longest_trip': longest_trip,
        'shortest_trip': shortest_trip,
        'today_count': today_count,
        'today_income': today_income,
        'today_distance': today_distance,
    }
    return render(request, 'dashboard/index.html', context)
