from django import forms
from .models import Categorie, Article, Commentaire
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms

class InscriptionFrom(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(label="Prénom", max_length=100, required=False)
    last_name = forms.CharField(label="Nom", max_length=100, required=False)

    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'password1', 'password2')
                                                                  # ☝️ password1 pas password

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']  # ✅ corrigé
        if commit:
            user.save()
        return user
    
    
class CategorieForm(forms.ModelForm):
    class Meta:
        model = Categorie
        fields = ['nom_categorie',]
        widgets = {
            'nom_categorie':forms.TextInput(attrs={
                'placeholder':'Nom du categorie'
            }),
        }
        
class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['Categorie','titre', 'publier', 'contenu', 'image']
        widgets = {
            'titre' : forms.TextInput(attrs={
                'placeholder': 'Nom titre'
            }),
        
            'contenu' : forms.Textarea(attrs={
                'placeholder': 'Messages'
            }),
        }
        
class CommentaireForm(forms.ModelForm):
    class Meta:
        model = Commentaire
        fields = ['messages',]
        widgets = {
            'messages': forms.Textarea(attrs={
                'placeholder': 'Commentaire'
            }),
            }
        
        
