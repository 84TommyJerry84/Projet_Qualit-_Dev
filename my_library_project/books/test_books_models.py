from django.test import TestCase, Client
from django.urls import reverse
from .models import Author, Book
from django.contrib.auth import get_user_model  # Utiliser get_user_model

# Récupérer le modèle d'utilisateur actuellement configuré
User = get_user_model()

class BookTests(TestCase):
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

    # Test de la liste des livres
    def test_book_list_view(self):
        response = self.client.get(reverse('book_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.book.title)

    # Test de la vue de détail d'un livre
    def test_book_detail_view(self):
        response = self.client.get(reverse('book_detail', args=[self.book.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.book.title)

    # Test de la création d'un nouveau livre
    def test_create_book_view(self):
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

    # Test de la mise à jour d'un livre
    def test_update_book_view(self):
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

    # Test de la suppression d'un livre
    def test_delete_book_view(self):
        response = self.client.post(reverse('delete_book', args=[self.book.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Book.objects.count(), 0)

class AuthorTests(TestCase):
    def setUp(self):
        # Crée un utilisateur pour les tests
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='testpassword')
        self.client.login(username='testuser', password='testpassword')

        # Crée un auteur pour les tests
        self.author = Author.objects.create(first_name="Jane", last_name="Smith")

    # Test de la liste des auteurs
    def test_author_list_view(self):
        response = self.client.get(reverse('author_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.author.first_name)

    # Test de l'ajout d'un nouvel auteur
    def test_add_author_view(self):
        response = self.client.post(reverse('add_author'), {
            'first_name': 'New',
            'last_name': 'Author'
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Author.objects.count(), 2)

class LoginRequiredTests(TestCase):
    def setUp(self):
        # Crée un client de test et un utilisateur
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='testpassword')

    def test_login_required(self):
        # Accéder à la vue des livres sans être connecté
        response = self.client.get(reverse('book_list'))
        # Vérifiez que l'utilisateur est redirigé vers la page de connexion
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('book_list')}")

        # Connexion de l'utilisateur
        self.client.login(username='testuser', password='testpassword')

        # Tester l'accès à la vue des livres après connexion
        response = self.client.get(reverse('book_list'))
        self.assertEqual(response.status_code, 200)

class AuthorModelTests(TestCase):
    def setUp(self):
        self.author = Author.objects.create(first_name="John", last_name="Doe")

    def test_author_str(self):
        # Test du retour de la méthode __str__ de Author
        self.assertEqual(str(self.author), "John Doe")

class BookModelTests(TestCase):
    def setUp(self):
        self.author = Author.objects.create(first_name="Jane", last_name="Smith")
        self.book = Book.objects.create(
            title="Test Book",
            description="A test description.",
            isbn="1234567890123",
            author=self.author,
            total_copies=10,
            available_copies=10
        )

    def test_book_str(self):
        # Test du retour de la méthode __str__ de Book
        self.assertEqual(str(self.book), "Test Book")
