from django import forms
from .models import Movie

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['title', 'description', 'release_year', 'image', 'new']
        widgets = {
                'release_year': forms.DateInput(attrs={'type': 'date'}),
        }
        