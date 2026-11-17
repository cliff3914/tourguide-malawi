from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Review, UserPreference
from .models import Review, UserPreference, UserProfile


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']
        widgets = {
            'rating': forms.Select(choices=[(i, f"{i} ★") for i in range(1, 6)]),
            'comment': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Share your experience...'}),
        }


class PreferenceForm(forms.ModelForm):
    class Meta:
        model = UserPreference
        fields = ['wildlife', 'lake_beach', 'mountains', 'culture', 'adventure', 'budget']
        widgets = {
            f: forms.NumberInput(attrs={'type': 'range', 'min': 0, 'max': 5})
            for f in ['wildlife', 'lake_beach', 'mountains', 'culture', 'adventure']
        }
        
class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['avatar', 'phone_number']
        widgets = {
            'avatar': forms.FileInput(attrs={'class': 'custom-file-input'}), # <-- FIX: Uses clean FileInput
        }