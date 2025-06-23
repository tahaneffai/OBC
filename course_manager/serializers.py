from rest_framework import serializers
from django.conf import settings
from .models import Course, Lesson, CourseRating, StudentProgress

class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = '__all__'

class CourseSerializer(serializers.ModelSerializer):
    lessons = LessonSerializer(many=True, read_only=True)
    average_rating = serializers.SerializerMethodField()
    total_students = serializers.SerializerMethodField()

    class Meta:
        model = Course
        fields = '__all__'

    def get_average_rating(self, obj):
        ratings = obj.ratings.all()
        if not ratings:
            return 0
        return sum(r.rating for r in ratings) / len(ratings)

    def get_total_students(self, obj):
        return obj.student_progress.values('student').distinct().count()

class CourseRatingSerializer(serializers.ModelSerializer):
    student_name = serializers.SerializerMethodField()

    class Meta:
        model = CourseRating
        fields = '__all__'
        read_only_fields = ('student',)

    def get_student_name(self, obj):
        return obj.student.username

    def create(self, validated_data):
        validated_data['student'] = self.context['request'].user
        return super().create(validated_data)

class StudentProgressSerializer(serializers.ModelSerializer):
    lesson_title = serializers.SerializerMethodField()
    course_title = serializers.SerializerMethodField()

    class Meta:
        model = StudentProgress
        fields = '__all__'
        read_only_fields = ('student',)

    def get_lesson_title(self, obj):
        return obj.lesson.title

    def get_course_title(self, obj):
        return obj.lesson.course.title

    def create(self, validated_data):
        validated_data['student'] = self.context['request'].user
        return super().create(validated_data) 