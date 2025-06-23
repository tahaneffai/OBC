from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import (
    CourseViewSet, LessonViewSet,
    CourseRatingViewSet, StudentProgressViewSet
)

router = DefaultRouter()
router.register(r'courses', CourseViewSet)
router.register(r'lessons', LessonViewSet)
router.register(r'ratings', CourseRatingViewSet)
router.register(r'progress', StudentProgressViewSet, basename='progress')

urlpatterns = [
    path('', include(router.urls)),
] 