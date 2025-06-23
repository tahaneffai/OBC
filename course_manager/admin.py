from django.contrib import admin
from .models import Course, Lesson, StudentProgress, CourseRating

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['name', 'course_type', 'duration', 'price', 'status', 'created_at']
    list_filter = ['course_type', 'status']
    search_fields = ['name', 'description']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'description', 'course_type', 'duration', 'price', 'latitude', 'longitude')
        }),
        ('Status Information', {
            'fields': ('status', 'created_at', 'updated_at')
        }),
    )

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'duration', 'order', 'is_active', 'created_at')
    list_filter = ('course', 'is_active', 'created_at')
    search_fields = ('title', 'description', 'content')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        (None, {
            'fields': ('course', 'title', 'description', 'content', 'duration', 'order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(StudentProgress)
class StudentProgressAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'lesson', 'status', 'progress_percentage', 'last_accessed', 'completed_at')
    list_filter = ('status', 'course', 'lesson', 'completed_at')
    search_fields = ('student__username', 'course__title', 'lesson__title')
    readonly_fields = ('last_accessed', 'completed_at')
    fieldsets = (
        (None, {
            'fields': ('student', 'course', 'lesson', 'status', 'progress_percentage')
        }),
        ('Timestamps', {
            'fields': ('last_accessed', 'completed_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(CourseRating)
class CourseRatingAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('student__username', 'course__title', 'review')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        (None, {
            'fields': ('student', 'course', 'rating', 'review')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
