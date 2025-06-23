from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.utils import timezone
from django.db.models import Avg, Count
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Course, Lesson, StudentProgress, CourseRating
from django.http import JsonResponse
from .forms import CourseForm
from django.views.decorators.http import require_POST
import json
from decimal import Decimal

# Create your views here.

def courses_home(request):
    return render(request, 'course_manager/courses_home.html')

class CourseListView(ListView):
    model = Course
    template_name = 'course_manager/course_list.html'
    context_object_name = 'courses'

    def get_queryset(self):
        return Course.objects.all().order_by('-created_at')

class CourseDetailView(DetailView):
    model = Course
    template_name = 'course_manager/course_detail.html'
    context_object_name = 'course'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['lessons'] = self.object.lessons.filter(is_active=True)
        context['ratings'] = self.object.ratings.all().select_related('student')
        return context

class LessonDetailView(DetailView):
    model = Lesson
    template_name = 'course_manager/lesson_detail.html'
    context_object_name = 'lesson'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['next_lesson'] = self.object.course.lessons.filter(
            order__gt=self.object.order,
            is_active=True
        ).first()
        context['prev_lesson'] = self.object.course.lessons.filter(
            order__lt=self.object.order,
            is_active=True
        ).last()
        return context

def update_progress(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id)
    
    if request.method == 'POST':
        messages.success(request, 'Progress updated successfully.')
    
    return redirect('course_manager:lesson_detail', pk=lesson_id)

def rate_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    
    if request.method == 'POST':
        rating = int(request.POST.get('rating', 0))
        review = request.POST.get('review', '')
        
        if 1 <= rating <= 5:
            messages.success(request, 'Thank you for your rating!')
        else:
            messages.error(request, 'Invalid rating value.')
    
    return redirect('course_manager:course_detail', pk=course_id)

class CourseCreateView(CreateView):
    model = Course
    form_class = CourseForm
    template_name = 'course_manager/course_form.html'
    success_url = reverse_lazy('course_manager:course_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Course created successfully!')
        return response

    def form_invalid(self, form):
        messages.error(self.request, 'Please correct the errors below.')
        return super().form_invalid(form)

class CourseUpdateView(UpdateView):
    model = Course
    form_class = CourseForm
    template_name = 'course_manager/course_form.html'
    success_url = reverse_lazy('course_manager:course_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Course updated successfully!')
        return response

    def form_invalid(self, form):
        messages.error(self.request, 'Please correct the errors below.')
        return super().form_invalid(form)

class CourseDeleteView(DeleteView):
    model = Course
    success_url = reverse_lazy('course_manager:course_list')
    template_name = 'course_manager/course_confirm_delete.html'

    def delete(self, request, *args, **kwargs):
        try:
            course = self.get_object()
            if course.status == 'completed':
                messages.success(request, 'Course deleted successfully!')
                return super().delete(request, *args, **kwargs)
            else:
                messages.error(request, 'Only completed courses can be deleted.')
                return redirect('course_manager:course_list')
        except Exception as e:
            messages.error(request, f'Error deleting course: {str(e)}')
            return redirect('course_manager:course_list')

    def post(self, request, *args, **kwargs):
        return self.delete(request, *args, **kwargs)

class LessonCreateView(CreateView):
    model = Lesson
    template_name = 'course_manager/lesson_form.html'
    fields = ['course', 'title', 'description', 'content', 'duration', 'order', 'is_active']
    success_url = reverse_lazy('course_manager:course_list')

    def form_valid(self, form):
        messages.success(self.request, 'Lesson created successfully.')
        return super().form_valid(form)

class LessonUpdateView(UpdateView):
    model = Lesson
    template_name = 'course_manager/lesson_form.html'
    fields = ['course', 'title', 'description', 'content', 'duration', 'order', 'is_active']
    
    def get_success_url(self):
        return reverse_lazy('course_manager:lesson_detail', kwargs={'pk': self.object.pk})

    def form_valid(self, form):
        messages.success(self.request, 'Lesson updated successfully.')
        return super().form_valid(form)

def create_course(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            course = form.save()
            messages.success(request, 'Course created successfully!')
            return JsonResponse({
                'status': 'success',
                'message': 'Course created successfully!',
                'redirect_url': reverse_lazy('course_manager:course_list')
            })
        else:
            return JsonResponse({
                'status': 'error',
                'errors': form.errors
            })
    
    return JsonResponse({
        'status': 'error',
        'message': 'Invalid request method'
    })

def course_list(request):
    active_courses = Course.objects.filter(status='active').order_by('-created_at')
    completed_courses = Course.objects.filter(status='completed').order_by('-end_time')
    can_start_new = active_courses.count() < 3
    
    context = {
        'active_courses': active_courses,
        'completed_courses': completed_courses,
        'can_start_new': can_start_new,
    }
    return render(request, 'course_manager/course_list.html', context)

@require_POST
def start_course(request):
    if Course.objects.filter(status='active').count() >= 3:
        return JsonResponse({
            'status': 'error',
            'message': 'Maximum number of active courses (3) reached.'
        })
    
    course = Course.objects.create(
        name=f"Course {timezone.now().strftime('%H:%M:%S')}",
        status='active',
        start_time=timezone.now()
    )
    
    return JsonResponse({
        'status': 'success',
        'course_id': course.id,
        'name': course.name,
        'start_time': course.start_time.strftime('%H:%M:%S')
    })

@require_POST
def stop_course(request, course_id):
    course = get_object_or_404(Course, id=course_id, status='active')
    course.stop()
    
    return JsonResponse({
        'status': 'success',
        'end_time': course.end_time.strftime('%H:%M:%S'),
        'final_price': float(course.price)
    })

@require_POST
def update_price(request, course_id):
    course = get_object_or_404(Course, id=course_id, status='active')
    course.price = course.price + Decimal('0.5')
    course.save()
    
    return JsonResponse({
        'status': 'success',
        'price': float(course.price),
        'duration_minutes': course.duration_minutes
    })
