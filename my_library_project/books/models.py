from django.db import models
import os
from django.conf import settings

class Author(models.Model):
    """
    Modèle représentant un auteur de livres.

    Attributes:
        first_name (str): Le prénom de l'auteur (jusqu'à 100 caractères).
        last_name (str): Le nom de famille de l'auteur (jusqu'à 100 caractères).
    """
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    def __str__(self):
        """
        Retourne une représentation sous forme de chaîne de l'auteur,
        avec son prénom et son nom de famille.

        Returns:
            str: Prénom et nom de l'auteur.
        """
        return f"{self.first_name} {self.last_name}"


class Book(models.Model):
    """
    Modèle représentant un livre dans la bibliothèque.

    Attributes:
        title (str): Le titre du livre (jusqu'à 200 caractères).
        description (str): Une description optionnelle du livre.
        isbn (str): Le numéro ISBN du livre (13 caractères, unique).
        author (Author): L'auteur du livre, lié au modèle Author.
        total_copies (int): Nombre total de copies du livre disponibles dans la bibliothèque.
        available_copies (int): Nombre de copies actuellement disponibles à l'emprunt.
        image_url (str): URL ou chemin de l'image de couverture du livre (optionnel).
    """

  
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    isbn = models.CharField(max_length=13, unique=True)
    author = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True)
    total_copies = models.PositiveIntegerField(default=200)
    available_copies = models.PositiveIntegerField(default=1)    
    image = models.ImageField(null=True, blank=True)


    def __str__(self):
        """
        Retourne une représentation sous forme de chaîne du livre, avec son titre.

        Returns:
            str: Titre du livre.
        """
        return self.title
