# metrics/signals.py
from django.contrib.auth.signals import user_logged_in, user_logged_out
from django.dispatch import receiver
from .metrics import active_users

@receiver(user_logged_in)
def on_user_logged_in(sender, **kwargs):
    active_users.inc()  # Incrémente le compteur d'utilisateurs actifs

@receiver(user_logged_out)
def on_user_logged_out(sender, **kwargs):
    active_users.dec()  # Décrémente le compteur d'utilisateurs actifs
