from .models import Memory
from django.forms import ModelForm
from django import forms
from django.forms import ClearableFileInput

# Create a form for the Memory model
class EditMemoryForm(ModelForm):
    
    class Meta:
        model = Memory
        fields = '__all__'
        widgets = {
            'id': forms.HiddenInput(),
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Title'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Content'}),
            'image': ClearableFileInput(attrs={'class': 'form-control'}),
            'date': forms.DateTimeInput(attrs={'class': 'form-control', 'placeholder': 'Date', 'type': 'datetime-local'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'reminder_date': forms.DateTimeInput(attrs={'class': 'form-control', 'placeholder': 'Reminder Date', 'type': 'datetime-local'}),
            'reminder_time': forms.TimeInput(attrs={'class': 'form-control', 'placeholder': 'Reminder Time', 'type': 'datetime-local'}),
            'reminder': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'is_deleted': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }