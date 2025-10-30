from django import forms
from .models import Game


class GameCreationForm(forms.Form):
    """Form for creating a new game concept"""
    
    genre = forms.ChoiceField(
        choices=Game.GENRE_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-select',
        }),
        label="Genre du jeu"
    )
    
    ambiance = forms.ChoiceField(
        choices=Game.AMBIANCE_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-select',
        }),
        label="Ambiance visuelle et narrative"
    )
    
    keywords = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ex: boucle temporelle, vengeance, IA rebelle...'
        }),
        label="Mots-clés thématiques",
        help_text="Séparez les mots-clés par des virgules"
    )
    
    references = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ex: Zelda, Hollow Knight, Disco Elysium...'
        }),
        label="Références culturelles (facultatif)",
        help_text="Jeux ou œuvres qui vous inspirent"
    )


class GameVisibilityForm(forms.ModelForm):
    """Form for toggling game visibility"""
    
    class Meta:
        model = Game
        fields = ['is_public']
        widgets = {
            'is_public': forms.CheckboxInput(attrs={'class': 'form-check-input'})
        }

