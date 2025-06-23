from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import MinValueValidator, MaxValueValidator
from django.conf import settings
from django.contrib.auth.models import User
from django.utils import timezone

class Course(models.Model):
    COURSE_TYPE_CHOICES = [
        ('theory', 'Theory'),
        ('practical', 'Practical'),
        ('both', 'Both'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    name = models.CharField(max_length=200, default='Untitled Course')
    description = models.TextField(blank=True)
    course_type = models.CharField(max_length=20, choices=COURSE_TYPE_CHOICES, default='both')
    duration = models.IntegerField(default=0, help_text='Duration in minutes')
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    start_location = models.CharField(max_length=200, blank=True)
    end_location = models.CharField(max_length=200, blank=True)
    distance = models.DecimalField(max_digits=10, decimal_places=2, default=0, help_text='Distance in kilometers')
    start_time = models.DateTimeField(default=timezone.now)
    end_time = models.DateTimeField(null=True, blank=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.status}"

    @property
    def duration_minutes(self):
        if self.end_time:
            duration = self.end_time - self.start_time
            return duration.total_seconds() / 60
        return 0

    @property
    def is_active(self):
        return self.status == 'active'

    def stop(self):
        self.status = 'completed'
        self.end_time = timezone.now()
        self.save()

class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(_('Title'), max_length=200)
    description = models.TextField(_('Description'))
    content = models.TextField(_('Content'))
    duration = models.PositiveIntegerField(_('Duration (minutes)'))
    order = models.PositiveIntegerField(_('Order'))
    is_active = models.BooleanField(_('Active'), default=True)
    created_at = models.DateTimeField(_('Created at'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated at'), auto_now=True)

    class Meta:
        verbose_name = _('Lesson')
        verbose_name_plural = _('Lessons')
        ordering = ['course', 'order']
        unique_together = ['course', 'order']

    def __str__(self):
        return f"{self.course.title} - {self.title}"

class StudentProgress(models.Model):
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='course_progress')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='student_progress')
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='student_progress')
    status = models.CharField(_('Status'), max_length=20, choices=[
        ('not_started', 'Not Started'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
    ], default='not_started')
    progress_percentage = models.PositiveIntegerField(
        _('Progress Percentage'),
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        default=0
    )
    last_accessed = models.DateTimeField(_('Last Accessed'), auto_now=True)
    completed_at = models.DateTimeField(_('Completed at'), null=True, blank=True)

    class Meta:
        verbose_name = _('Student Progress')
        verbose_name_plural = _('Student Progress')
        unique_together = ['student', 'lesson']

    def __str__(self):
        return f"{self.student.username} - {self.lesson.title}"

    def save(self, *args, **kwargs):
        if self.status == 'completed' and not self.completed_at:
            from django.utils import timezone
            self.completed_at = timezone.now()
        super().save(*args, **kwargs)

class CourseRating(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='ratings')
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='course_ratings')
    rating = models.PositiveIntegerField(
        _('Rating'),
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    review = models.TextField(_('Review'), blank=True)
    created_at = models.DateTimeField(_('Created at'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated at'), auto_now=True)

    class Meta:
        verbose_name = _('Course Rating')
        verbose_name_plural = _('Course Ratings')
        unique_together = ['course', 'student']

    def __str__(self):
        return f"{self.student.username} - {self.course.title} - {self.rating} stars"
