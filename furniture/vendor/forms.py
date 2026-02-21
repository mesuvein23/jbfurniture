from django import forms
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from .models import *
from ckeditor.fields import RichTextField
from .models import Profile

# class Product(models.Model):
#     description = RichTextField()

# class CreateProductForm(forms.ModelForm):
#     interior_title = forms.CharField(
#         widget=forms.TextInput(
#             attrs={'placeholder': 'Enter Name', 'class': 'form-control'}
#     ))

#     price = forms.IntegerField(
#         widget=forms.NumberInput(
#             attrs={'placeholder': 'Enter Price', 'class': 'form-control'}
#     ))

#     category = forms.ModelChoiceField(
#         queryset=Category.objects.all(), 
#         widget=forms.Select(
#             attrs={'class': 'form-control'}
#     ))

#     description = forms.RichTextField()(
#         widget=forms.Textarea(
#             attrs={'class': 'form-control'}
#     ))

#     class Meta:
#         model = Interior
#         fields = ['interior_title', 'slug', 'interior_description', 'images']




class RegistrationForm(forms.ModelForm):
    # Add the contact field manually to the User form
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control', 
            'placeholder': 'Choose a unique username'
        })
    )

    first_name = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'John'}))
    last_name = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Doe'}))
    
    gender = forms.ChoiceField(
        choices=[('', 'Select Gender'), ('M', 'Male'), ('F', 'Female'), ('O', 'Other')],
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    # 2. Explicitly style Email
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control', 
            'placeholder': 'email@example.com'
        })
    )
    contact_no = forms.CharField(
        max_length=15,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 9841234567'})
    )

    address = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Street Address, City, State, Zip...',
            'rows': 2  # Keeps it slim and aesthetic
        })
    )

    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    password2 = forms.CharField(label="Confirm Password", widget=forms.PasswordInput(attrs={'class': 'form-control'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password']

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get("password") != cleaned_data.get("password2"):
            raise forms.ValidationError("Passwords do not match")
        return cleaned_data