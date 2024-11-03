from django.contrib import messages  # Import corrigé
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView
from .models import Author, Book
from .forms import AuthorForm, BookForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required

# Liste des livres (Read)
class BookListView(LoginRequiredMixin, ListView):
    model = Book
    template_name = 'books/book_list.html'
    context_object_name = 'books'
    login_url = 'login'  # URL de redirection si non connecté

# Détails d'un livre (Read)
class BookDetailView(LoginRequiredMixin, DetailView):
    model = Book
    template_name = 'books/book_detail.html'
    context_object_name = 'book'
    login_url = 'login'

# Liste des auteurs (Read)
class AuthorListView(LoginRequiredMixin, ListView):
    model = Author
    template_name = 'books/author_list.html'
    context_object_name = 'authors'
    login_url = 'login'

# Créer un nouveau livre (Create)
@login_required(login_url='login')
def create_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Livre ajouté avec succès.')
            return redirect('book_list')
        else:
            messages.error(request, 'Erreur lors de l\'ajout du livre. Veuillez vérifier les informations fournies.')
    else:
        form = BookForm()
    return render(request, 'books/book_form.html', {'form': form})

# Mettre à jour un livre (Update)
@login_required(login_url='login')
def update_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, 'Livre mis à jour avec succès.')
            return redirect('book_detail', pk=pk)
        else:
            messages.error(request, 'Erreur lors de la mise à jour du livre. Veuillez vérifier les informations fournies.')
    else:
        form = BookForm(instance=book)
    return render(request, 'books/book_form.html', {'form': form})

# Supprimer un livre (Delete)
@login_required(login_url='login')
def delete_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        book.delete()
        messages.success(request, 'Livre supprimé avec succès.')
        return redirect('book_list')
    return render(request, 'books/book_confirm_delete.html', {'book': book})

# Ajouter un auteur
@login_required(login_url='login')
def add_author(request):
    if request.method == 'POST':
        form = AuthorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Auteur ajouté avec succès.')
            return redirect('author_list')
        else:
            messages.error(request, 'Erreur lors de l\'ajout de l\'auteur. Veuillez vérifier les informations fournies.')
    else:
        form = AuthorForm()
    return render(request, 'books/add_author.html', {'form': form})
