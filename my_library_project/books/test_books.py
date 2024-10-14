import pytest
from books.models import Book, Author

@pytest.mark.django_db
def test_create_book():
    # Créer un auteur
    author = Author.objects.create(first_name="John", last_name="Doe")
    
    # Créer un livre
    book = Book.objects.create(title="My First Book", author=author)
    
    # Vérifier que le livre a été créé correctement
    assert book.title == "My First Book"
    assert book.author == author
