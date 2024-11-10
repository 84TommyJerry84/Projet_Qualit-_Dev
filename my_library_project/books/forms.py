from django import forms
from .models import Book, Author  # Importez le modèle Author ici

# Formulaire pour les livres
class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'description', 'isbn', 'author', 'total_copies', 'available_copies', 'image']

# Formulaire pour les auteurs
class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ['first_name', 'last_name']
