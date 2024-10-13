from django.test import TestCase
from django.contrib.auth.models import User
from books.models import Author, Book
from .models import Borrow
from django.contrib.auth import get_user_model

class BorrowModelTest(TestCase):

    def setUp(self):
        User = get_user_model()
        self.user = User.objects.create_user(username="john_doe", password="password123")
        
        # Crée un auteur et un livre pour le test
        self.author = Author.objects.create(first_name="Jane", last_name="Austen")
        self.book = Book.objects.create(
            title="Pride and Prejudice",
            description="A classic novel",
            isbn="1234567890123",
            author=self.author,
            total_copies=5,
            available_copies=5
        )

        # Crée un emprunt (Borrow)
        self.borrow = Borrow.objects.create(user=self.user, book=self.book)

    def test_borrow_creation(self):
        # Vérifie que l'emprunt a bien été créé
        self.assertEqual(self.borrow.user, self.user)
        self.assertEqual(self.borrow.book, self.book)
        self.assertIsNotNone(self.borrow.borrow_date)  # Vérifie que la date d'emprunt est définie
        self.assertFalse(self.borrow.returned)  # Par défaut, returned doit être False

    def test_borrow_return(self):
        # Simule le retour du livre
        self.borrow.returned = True
        self.borrow.save()

        # Vérifie que l'emprunt a bien été marqué comme retourné
        self.assertTrue(self.borrow.returned)

    def test_borrow_str_method(self):
        # Vérifie que la méthode __str__ renvoie la bonne chaîne
        self.assertEqual(str(self.borrow), f"{self.user.username} a emprunté {self.book.title}")
