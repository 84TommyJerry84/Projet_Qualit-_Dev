# books/test_books_views.py
from django.test import TestCase, Client
from django.urls import reverse
from books.models import Author, Book
from django.contrib.auth import get_user_model

User = get_user_model()

class BookViewTests(TestCase):
    def setUp(self):
        # Crée un utilisateur pour les tests
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='testpassword')
        self.client.login(username='testuser', password='testpassword')

        # Crée un auteur et un livre pour les tests
        self.author = Author.objects.create(first_name="John", last_name="Doe")
        self.book = Book.objects.create(
            title="Test Book",
            description="A test description.",
            isbn="1234567890123",
            author=self.author,
            total_copies=10,
            available_copies=10
        )

    def test_book_list_view_authenticated(self):
        # Tester l'accès à la vue de la liste des livres pour un utilisateur connecté
        response = self.client.get(reverse('book_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'books/book_list.html')
        self.assertContains(response, self.book.title)

    def test_book_list_view_unauthenticated(self):
        # Tester l'accès à la vue de la liste des livres pour un utilisateur non connecté
        self.client.logout()
        response = self.client.get(reverse('book_list'))
        self.assertEqual(response.status_code, 302)  # Redirigé vers la page de connexion
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('book_list')}")

    def test_book_detail_view_authenticated(self):
        # Tester la vue de détail d'un livre pour un utilisateur connecté
        response = self.client.get(reverse('book_detail', args=[self.book.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'books/book_detail.html')
        self.assertContains(response, self.book.title)

    def test_book_detail_view_non_existent(self):
        # Tester l'accès à un livre qui n'existe pas
        response = self.client.get(reverse('book_detail', args=[9999]))
        self.assertEqual(response.status_code, 404)

    def test_create_book_view_authenticated(self):
        # Tester la création d'un livre avec un utilisateur connecté
        response = self.client.post(reverse('create_book'), {
            'title': 'New Book',
            'description': 'Description for new book',
            'isbn': '9876543210123',
            'author': self.author.pk,
            'total_copies': 5,
            'available_copies': 5
        })
        self.assertEqual(response.status_code, 302)  # Redirection après ajout
        self.assertEqual(Book.objects.count(), 2)  # Il y a maintenant deux livres

    def test_create_book_view_unauthenticated(self):
        # Tester la création d'un livre sans être connecté
        self.client.logout()
        response = self.client.post(reverse('create_book'), {
            'title': 'Unauthorized Book',
            'description': 'Should not be created',
            'isbn': '0000000000000',
            'author': self.author.pk,
            'total_copies': 1,
            'available_copies': 1
        })
        self.assertEqual(response.status_code, 302)  # Redirigé vers la page de connexion
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('create_book')}")
        self.assertEqual(Book.objects.count(), 1)  # Aucun nouveau livre ne devrait être créé

    def test_update_book_view_authenticated(self):
        # Tester la mise à jour d'un livre par un utilisateur connecté
        response = self.client.post(reverse('update_book', args=[self.book.pk]), {
            'title': 'Updated Book Title',
            'description': self.book.description,
            'isbn': self.book.isbn,
            'author': self.author.pk,
            'total_copies': self.book.total_copies,
            'available_copies': self.book.available_copies
        })
        self.assertEqual(response.status_code, 302)  # Redirection après la mise à jour
        self.book.refresh_from_db()
        self.assertEqual(self.book.title, 'Updated Book Title')

    def test_update_book_view_unauthenticated(self):
        # Tester la mise à jour d'un livre sans être connecté
        self.client.logout()
        response = self.client.post(reverse('update_book', args=[self.book.pk]), {
            'title': 'Unauthorized Update',
            'description': self.book.description,
            'isbn': self.book.isbn,
            'author': self.author.pk,
            'total_copies': self.book.total_copies,
            'available_copies': self.book.available_copies
        })
        self.assertEqual(response.status_code, 302)  # Redirigé vers la page de connexion
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('update_book', args=[self.book.pk])}")
        self.book.refresh_from_db()
        self.assertNotEqual(self.book.title, 'Unauthorized Update')  # Le titre ne devrait pas avoir changé

    def test_delete_book_view_authenticated(self):
        # Tester la suppression d'un livre par un utilisateur connecté
        response = self.client.post(reverse('delete_book', args=[self.book.pk]))
        self.assertEqual(response.status_code, 302)  # Redirection après suppression
        self.assertEqual(Book.objects.count(), 0)  # Le livre doit être supprimé

    def test_delete_book_view_unauthenticated(self):
        # Tester la suppression d'un livre sans être connecté
        self.client.logout()
        response = self.client.post(reverse('delete_book', args=[self.book.pk]))
        self.assertEqual(response.status_code, 302)  # Redirigé vers la page de connexion
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('delete_book', args=[self.book.pk])}")
        self.assertEqual(Book.objects.count(), 1)  # Le livre ne doit pas être supprimé
