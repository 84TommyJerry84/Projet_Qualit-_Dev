from django.test import TestCase
from .models import Author, Book

class AuthorModelTest(TestCase):

    def setUp(self):
        # Crée un auteur pour les tests
        self.author = Author.objects.create(first_name="John", last_name="Doe")

    def test_author_creation(self):
        # Vérifie si l'auteur a bien été créé
        self.assertEqual(self.author.first_name, "John")
        self.assertEqual(self.author.last_name, "Doe")
        self.assertEqual(str(self.author), "John Doe")  # Test du __str__ method

class BookModelTest(TestCase):

    def setUp(self):
        # Crée un auteur pour le livre
        self.author = Author.objects.create(first_name="Jane", last_name="Austen")
        # Crée un livre pour les tests
        self.book = Book.objects.create(
            title="Pride and Prejudice",
            description="A classic novel",
            isbn="1234567890123",
            author=self.author,
            total_copies=5,
            available_copies=5
        )

    def test_book_creation(self):
        # Vérifie si le livre a bien été créé
        self.assertEqual(self.book.title, "Pride and Prejudice")
        self.assertEqual(self.book.description, "A classic novel")
        self.assertEqual(self.book.isbn, "1234567890123")
        self.assertEqual(self.book.author, self.author)
        self.assertEqual(self.book.total_copies, 5)
        self.assertEqual(self.book.available_copies, 5)
        self.assertEqual(str(self.book), "Pride and Prejudice")  # Test du __str__ method

    def test_book_isbn_uniqueness(self):
        # Vérifie que le champ ISBN est unique
        with self.assertRaises(Exception):
            Book.objects.create(
                title="Duplicate ISBN Book",
                isbn="1234567890123",  # Le même ISBN
                author=self.author
            )

