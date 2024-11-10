from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView
from .forms import BookForm, AuthorForm
from .models import Book, Author
from metrics.metrics import http_requests_total, request_latency
import time

# Vues basées sur des classes

class BookListView(LoginRequiredMixin, ListView):
    """List books with metrics tracking."""
    model = Book
    template_name = 'books/book_list.html'
    context_object_name = 'books'
    login_url = 'login'

    def dispatch(self, request, *args, **kwargs):
        start_time = time.time()
        http_requests_total.labels(method=request.method, endpoint=request.path).inc()
        response = super().dispatch(request, *args, **kwargs)
        request_latency.observe(time.time() - start_time)
        return response

class BookDetailView(LoginRequiredMixin, DetailView):
    """Show book details with metrics tracking."""
    model = Book
    template_name = 'books/book_detail.html'
    context_object_name = 'book'
    login_url = 'login'

    def dispatch(self, request, *args, **kwargs):
        start_time = time.time()
        http_requests_total.labels(method=request.method, endpoint=request.path).inc()
        response = super().dispatch(request, *args, **kwargs)
        request_latency.observe(time.time() - start_time)
        return response

class AuthorListView(LoginRequiredMixin, ListView):
    """List authors with metrics tracking."""
    model = Author
    template_name = 'books/author_list.html'
    context_object_name = 'authors'
    login_url = 'login'

    def dispatch(self, request, *args, **kwargs):
        start_time = time.time()
        http_requests_total.labels(method=request.method, endpoint=request.path).inc()
        response = super().dispatch(request, *args, **kwargs)
        request_latency.observe(time.time() - start_time)
        return response

# Vues basées sur des fonctions

@login_required(login_url='login')
def create_book(request):
    """Create a new book with metrics tracking."""
    start_time = time.time()
    http_requests_total.labels(method=request.method, endpoint=request.path).inc()

    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Livre ajouté avec succès.')
            request_latency.observe(time.time() - start_time)
            return redirect('book_list')
        else:
            messages.error(request, 'Erreur lors de l\'ajout du livre.')
    else:
        form = BookForm()

    request_latency.observe(time.time() - start_time)
    return render(request, 'books/book_form.html', {'form': form})

@login_required(login_url='login')
def update_book(request, pk):
    """Update a book with metrics tracking."""
    start_time = time.time()
    http_requests_total.labels(method=request.method, endpoint=request.path).inc()

    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, 'Livre mis à jour avec succès.')
            request_latency.observe(time.time() - start_time)
            return redirect('book_detail', pk=pk)
        else:
            messages.error(request, 'Erreur lors de la mise à jour du livre.')
    else:
        form = BookForm(instance=book)

    request_latency.observe(time.time() - start_time)
    return render(request, 'books/book_form.html', {'form': form})

@login_required(login_url='login')
def delete_book(request, pk):
    """Delete a book with metrics tracking."""
    start_time = time.time()
    http_requests_total.labels(method=request.method, endpoint=request.path).inc()

    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        book.delete()
        messages.success(request, 'Livre supprimé avec succès.')
        request_latency.observe(time.time() - start_time)
        return redirect('book_list')

    request_latency.observe(time.time() - start_time)
    return render(request, 'books/book_confirm_delete.html', {'book': book})

@login_required(login_url='login')
def add_author(request):
    """Add a new author with metrics tracking."""
    start_time = time.time()
    http_requests_total.labels(method=request.method, endpoint=request.path).inc()

    if request.method == 'POST':
        form = AuthorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Auteur ajouté avec succès.')
            request_latency.observe(time.time() - start_time)
            return redirect('author_list')
        else:
            messages.error(request, 'Erreur lors de l\'ajout de l\'auteur.')
    else:
        form = AuthorForm()

    request_latency.observe(time.time() - start_time)
    return render(request, 'books/add_author.html', {'form': form})
