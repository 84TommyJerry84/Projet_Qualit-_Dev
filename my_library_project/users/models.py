from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):

    phone_number = models.CharField(max_length=15, blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    date_of_birth = models.DateField(null=True, blank=True)

    # Les champs first_name, last_name et password sont déjà inclus dans AbstractUser
    # first_name: prénom
    # last_name: nom de famille
    # password: mot de passe (géré par AbstractUser)

   # Résolution des conflits en ajoutant related_name pour les champs groups et user_permissions
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='customuser_set',  # Nom unique pour éviter les conflits
        blank=True,
        help_text='The groups this user belongs to.',
        verbose_name='groups',
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='customuser_set',  # Nom unique pour éviter les conflits
        blank=True,
        help_text='Specific permissions for this user.',
        verbose_name='user permissions',
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.username})"