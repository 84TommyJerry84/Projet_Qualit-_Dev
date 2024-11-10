from django.test import TestCase
from books.forms import BookForm, AuthorForm
from books.models import Author

class BookFormTests(TestCase):
    def setUp(self):
        self.author = Author.objects.create(first_name="Test", last_name="Author")

    def test_valid_book_form(self):
        form_data = {
            'title': 'Test Book',
            'description': 'Valid description.',
            'isbn': '1234567890123',
            'author': self.author.pk,
            'total_copies': 10,
            'available_copies': 10
        }
        form = BookForm(data=form_data)
        self.assertTrue(form.is_valid())

    def test_invalid_isbn_book_form(self):
        # Tester un formulaire de livre avec un ISBN invalide
        form_data = {
            'title': 'Test Book',
            'description': 'Invalid ISBN.',
            'isbn': 'invalidisbn',  # Doit être numérique
            'author': self.author.pk,
            'total_copies': 10,
            'available_copies': 10
        }
        form = BookForm(data=form_data)

        self.assertFalse(form.is_valid())
        self.assertIn('isbn', form.errors) 
