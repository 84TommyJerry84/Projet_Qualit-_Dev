from django.db import models
from django.conf import settings 
from books.models import Book

class Borrow(models.Model):
<<<<<<< Updated upstream
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
=======
    """
    Modèle représentant un emprunt de livre par un utilisateur.

    Attributes:
        user (User): L'utilisateur qui emprunte le livre,
        lié au modèle User.
        book (Book): Le livre emprunté, 
        lié au modèle Book.
        borrow_date (datetime): 
        La date et l'heure à laquelle le livre a été emprunté (ajoutée automatiquement).
        return_date (datetime): 
        La date et l'heure prévue pour le retour du livre (optionnelle).
        returned (bool):
        Indique si le livre a été retourné (par défaut False).
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE)
>>>>>>> Stashed changes
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    borrow_date = models.DateTimeField(auto_now_add=True)
    return_date = models.DateTimeField(null=True, blank=True)
    returned = models.BooleanField(default=False)

    def __str__(self):
        """
        Retourne une représentation sous forme 
        de chaîne de l'emprunt, incluant l'utilisateur et le livre emprunté.

        Returns:
            str: Chaîne indiquant quel utilisateur a emprunté quel livre.
        """
        return f"{self.user.username} a emprunté {self.book.title}"
