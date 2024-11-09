from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from books.models import Author

User = get_user_model()

class BookViewTests(TestCase):
    def setUp(self):
        # Créer un utilisateur et connecter
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='password')
        self.client.login(username='testuser', password='password')

        # Créer un auteur pour les tests
        self.author = Author.objects.create(first_name="John", last_name="Doe")

    def test_login_required(self):
        # Vérifier l'accès à une vue sans être connecté
        self.client.logout()  # Déconnexion de l'utilisateur
        response = self.client.get(reverse('book_list'))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('book_list')}")

class NotFoundTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_book_detail_not_found(self):
        # Tester l'accès à un livre qui n'existe pas
        response = self.client.get(reverse('book_detail', args=[9999]))
        self.assertEqual(response.status_code, 404)

