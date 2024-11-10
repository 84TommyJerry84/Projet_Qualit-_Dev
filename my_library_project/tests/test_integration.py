from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from books.models import Book, Author

User = get_user_model()

class IntegrationTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='password')
        self.client.login(username='testuser', password='password')
        self.author = Author.objects.create(first_name="John", last_name="Doe")

    def test_workflow_add_edit_delete_book(self):
        # Ajouter un livre
        response = self.client.post(reverse('create_book'), {
            'title': 'Workflow Book',
            'description': 'Description of workflow book',
            'isbn': '9876543210987',
            'author': self.author.pk,
            'total_copies': 10,
            'available_copies': 10
        })
        self.assertEqual(response.status_code, 302)
        book = Book.objects.get(title='Workflow Book')

        # Modifier le livre
        response = self.client.post(reverse('update_book', args=[book.pk]), {
            'title': 'Updated Workflow Book',
            'description': book.description,
            'isbn': book.isbn,
            'author': self.author.pk,
            'total_copies': book.total_copies,
            'available_copies': book.available_copies
        })
        self.assertEqual(response.status_code, 302)
        book.refresh_from_db()
        self.assertEqual(book.title, 'Updated Workflow Book')

        # Supprimer le livre
        response = self.client.post(reverse('delete_book', args=[book.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Book.objects.filter(pk=book.pk).exists())
