# Utiliser une image de base Python avec la version requise
FROM python:3.11-slim

# Définir le répertoire de travail dans le conteneur
WORKDIR /app

# Copier le fichier requirements.txt dans le répertoire de travail
COPY requirements.txt /app/

# Installer les dépendances à partir de requirements.txt
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# Copier tout le code source du projet dans le conteneur
COPY . /app/

# Exposer le port 8000 pour accéder à Django via le réseau
EXPOSE 8000

# Commande pour exécuter makemigrations, migrate et démarrer le serveur
CMD ["sh", "-c", "find . -name '*.pyc' -delete && python manage.py makemigrations && python manage.py migrate && python manage.py runserver 0.0.0.0:8000"]
