# users/tests.py
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model

User = get_user_model()

class UserModelTest(TestCase):

    def setUp(self):
        # Création d'un utilisateur de test
        self.user = User.objects.create_user(
            username='johndoe',
            first_name='John',
            last_name='Doe',
            email='johndoe@example.com',
            password='securepassword123',
            phone_number='1234567890',
            address='123 Main St',
            date_of_birth='1990-01-01'
        )

    def test_user_creation(self):
        """Test si l'utilisateur a été correctement créé."""
        user = self.user
        self.assertEqual(user.username, 'johndoe')
        self.assertEqual(user.first_name, 'John')
        self.assertEqual(user.last_name, 'Doe')
        self.assertEqual(user.email, 'johndoe@example.com')
        self.assertTrue(user.check_password('securepassword123'))  # Vérifie le mot de passe
        self.assertEqual(user.phone_number, '1234567890')
        self.assertEqual(user.address, '123 Main St')
        self.assertEqual(str(user.date_of_birth), '1990-01-01')

    def test_str_method(self):
        """Test la méthode __str__ du modèle."""
        user = self.user
        self.assertEqual(str(user), "John Doe (johndoe)")

    def test_duplicate_username(self):
        """Test la création d'un utilisateur avec un nom d'utilisateur dupliqué."""
        with self.assertRaises(Exception):
            User.objects.create_user(
                username='johndoe',  # Ce nom d'utilisateur existe déjà
                first_name='Jane',
                last_name='Smith',
                email='janesmith@example.com',
                password='anotherpassword123'
            )

    def test_update_user(self):
        """Test la mise à jour des informations d'un utilisateur."""
        user = self.user
        user.first_name = 'Johnny'
        user.save()

        updated_user = User.objects.get(username='johndoe')
        self.assertEqual(updated_user.first_name, 'Johnny')

    def test_user_password_change(self):
        """Test la modification du mot de passe d'un utilisateur."""
        user = self.user
        user.set_password('newpassword456')
        user.save()

        self.assertTrue(user.check_password('newpassword456'))


class UserLoginViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='johndoe',
            password='securepassword123'
        )

    def test_login_valid_user(self):
        response = self.client.post(reverse('login'), {
            'username': 'johndoe',
            'password': 'securepassword123'
        })
        self.assertEqual(response.status_code, 302)

    def test_login_invalid_user(self):
        response = self.client.post(reverse('login'), {
            'username': 'johndoe',
            'password': 'wrongpassword'
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Please enter a correct username and password.')


class UserLogoutViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='johndoe',
            password='securepassword123'
        )
        self.client.login(username='johndoe', password='securepassword123')

    def test_logout_user(self):
        response = self.client.post(reverse('logout'))
        self.assertEqual(response.status_code, 302)


class UserRegistrationViewTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_register_user_valid_data(self):
        response = self.client.post(reverse('register'), {
            'username': 'newuser',
            'password1': 'securepassword123',
            'password2': 'securepassword123',
            'email': 'newuser@example.com'
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(User.objects.filter(username='newuser').exists())

    def test_register_user_invalid_data(self):
        response = self.client.post(reverse('register'), {
            'username': 'newuser',
            'password1': 'securepassword123',
            'password2': 'differentpassword',
            'email': 'newuser@example.com'
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "The two password fields didn’t match.")
