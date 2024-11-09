from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Author, Book

User = get_user_model()

class BookViewTests(TestCase):
    """Tests pour les vues de livres."""

    def set_up(self):
        """Configurer l'utilisateur, l'auteur et le livre pour les tests."""
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='testpassword')
        self.client.login(username='testuser', password='testpassword')
        self.author = Author.objects.create(first_name="John", last_name="Doe")
        self.book = Book.objects.create(
            title="Test Book",
            description="A test description.",
            isbn="1234567890123",
            author=self.author,
            total_copies=10,
            available_copies=10
        )

    def test_book_list_view(self):
        """Test que la liste des livres est accessible pour un utilisateur connecté."""
        response = self.client.get(reverse('book_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'books/book_list.html')
        self.assertContains(response, self.book.title)

    def test_book_detail_view(self):
        """Test que le détail d'un livre est accessible et affiche le titre."""
        response = self.client.get(reverse('book_detail', args=[self.book.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'books/book_detail.html')
        self.assertContains(response, self.book.title)

    def test_create_book_view(self):
        """Test la création d'un nouveau livre avec redirection."""
        response = self.client.post(reverse('create_book'), {
            'title': 'New Book',
            'description': 'Description for new book',
            'isbn': '9876543210123',
            'author': self.author.pk,
            'total_copies': 5,
            'available_copies': 5
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Book.objects.count(), 2)

    def test_update_book_view(self):
        """Test la mise à jour d'un livre existant."""
        response = self.client.post(reverse('update_book', args=[self.book.pk]), {
            'title': 'Updated Book Title',
            'description': self.book.description,
            'isbn': self.book.isbn,
            'author': self.author.pk,
            'total_copies': self.book.total_copies,
            'available_copies': self.book.available_copies
        })
        self.assertEqual(response.status_code, 302)
        self.book.refresh_from_db()
        self.assertEqual(self.book.title, 'Updated Book Title')

    def test_delete_book_view(self):
        """Test la suppression d'un livre existant avec redirection."""
        response = self.client.post(reverse('delete_book', args=[self.book.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Book.objects.count(), 0)

class AuthorViewTests(TestCase):
    """Tests pour les vues des auteurs."""

    def set_up(self):
        """Configurer l'utilisateur et l'auteur pour les tests."""
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='testpassword')
        self.client.login(username='testuser', password='testpassword')
        self.author = Author.objects.create(first_name="Jane", last_name="Smith")

    def test_author_list_view(self):
        """Test que la liste des auteurs est accessible pour un utilisateur connecté."""
        response = self.client.get(reverse('author_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'books/author_list.html')
        self.assertContains(response, self.author.first_name)

    def test_add_author_view(self):
        """Test l'ajout d'un nouvel auteur avec redirection."""
        response = self.client.post(reverse('add_author'), {
            'first_name': 'New',
            'last_name': 'Author'
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Author.objects.count(), 2)

class LoginRequiredTests(TestCase):
    """Tests pour les vues nécessitant une connexion."""

    def set_up(self):
        """Configurer le client et l'utilisateur pour les tests."""
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='testpassword')

    def test_login_required_for_book_list(self):
        """Test que la liste des livres redirige vers la page de connexion si non connecté."""
        self.client.logout()
        response = self.client.get(reverse('book_list'))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('book_list')}")
