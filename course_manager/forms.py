from django import forms
from .models import Course

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['name', 'description', 'course_type', 'duration', 'latitude', 'longitude']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'duration': forms.NumberInput(attrs={'min': 0, 'step': 0.5}),
            'latitude': forms.NumberInput(attrs={'step': 'any'}),
            'longitude': forms.NumberInput(attrs={'step': 'any'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        start_location = cleaned_data.get('start_location')
        end_location = cleaned_data.get('end_location')

        if start_location and end_location and start_location.lower() == end_location.lower():
            raise forms.ValidationError("Start and end locations cannot be the same.")

        return cleaned_data

    def clean_duration(self):
        duration = self.cleaned_data.get('duration')
        if duration and duration > 1440:  # 24 hours in minutes
            raise forms.ValidationError("Duration cannot exceed 24 hours.")
        return duration

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price and price > 10000:  # Maximum price limit
            raise forms.ValidationError("Price cannot exceed $10,000.")
        return price 