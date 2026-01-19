from django import forms
from .models import Product, Artisan, Contact

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = '__all__'
class ArtisanForm(forms.ModelForm):
    class Meta:
        model = Artisan
        fields = '__all__'
class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = '__all__'
