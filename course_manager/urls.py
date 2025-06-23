from django.urls import path
from . import views

app_name = 'course_manager'

urlpatterns = [
    path('', views.CourseListView.as_view(), name='course_list'),
    path('create/', views.CourseCreateView.as_view(), name='course_create'),
    path('<int:pk>/update/', views.CourseUpdateView.as_view(), name='course_update'),
    path('<int:pk>/delete/', views.CourseDeleteView.as_view(), name='course_delete'),
    path('api/create/', views.create_course, name='create_course'),
    path('courses/<int:pk>/', views.CourseDetailView.as_view(), name='course_detail'),
    path('courses/<int:course_id>/rate/', views.rate_course, name='rate_course'),
    path('lessons/<int:pk>/', views.LessonDetailView.as_view(), name='lesson_detail'),
    path('lessons/create/', views.LessonCreateView.as_view(), name='lesson_create'),
    path('lessons/<int:pk>/edit/', views.LessonUpdateView.as_view(), name='lesson_edit'),
    path('lessons/<int:lesson_id>/progress/', views.update_progress, name='update_progress'),
    path('courses/', views.course_list, name='course_list'),
    path('start/', views.start_course, name='start_course'),
    path('<int:course_id>/stop/', views.stop_course, name='stop_course'),
    path('<int:course_id>/update-price/', views.update_price, name='update_price'),
] 