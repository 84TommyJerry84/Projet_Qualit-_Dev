<!-- @format -->

# d-a-t-a_RA0508_2024-2025

# Django Metrics Project

Ce projet est une application Django configurée pour exposer des métriques personnalisées via Prometheus et les visualiser dans Grafana.

## Prérequis

- **Docker** et **Docker Compose** : Assurez-vous que Docker et Docker Compose sont installés.
- **Python** : Python est nécessaire si vous souhaitez tester le projet en local sans Docker.

## Contenu

- **metrics** : Application principale exposant des métriques personnalisées.
- **Prometheus** : Outil de collecte de métriques.
- **Grafana** : Outil de visualisation des métriques.

## Démarrage du Projet

Suivez ces étapes pour lancer le projet avec Docker Compose.

### 1. Cloner le dépôt

```bash

git remote add origin https://forge.univ-lyon1.fr/sami/d-a-t-a_ra0508_2024-2025.git
 cd d-a-t-a_RA0508_2024-2025/my_library_project

```

### 2. Configurer le fichier docker-compose.yml

Vérifiez que le fichier docker-compose.yml est correctement configuré. Il doit inclure les services suivants :

-web : Service Django qui expose les métriques sur /metrics.
-prometheus : Service Prometheus configuré pour scrapper les métriques de Django.
-grafana : Service Grafana pour visualiser les métriques.
Le fichier docker-compose.yml doit spécifier les images Docker nécessaires, les ports à exposer et les volumes persistants pour conserver les données de Grafana

### 3. Lancer Docker Compose

Se mettre à la racine du projet exécutez la commande suivante pour démarrer les services :
docker-compose up --build
Cette commande lance tous les services en arrière-plan : Django (web), Prometheus, et Grafana

### 4. Accéder aux Services

Une fois les services démarrés, vous pouvez accéder à chaque service via les URLs suivantes :

-Django : Disponible sur http://localhost:8000.
-Prometheus : Disponible sur http://localhost:9090.
-Grafana : Disponible sur http://localhost:3000.

### 5. Connexion à Grafana

Pour accéder à Grafana, ouvrez un navigateur et allez sur http://localhost:3000. Les identifiants par défaut sont :

-Nom d’utilisateur : admin
-Mot de passe : Senegal2024@
Ensuite, configurez une source de données Prometheus dans Grafana :

=>Dans Grafana, allez dans Configuration > Data Sources.
=>Ajoutez une nouvelle source de données de type Prometheus.
=>Renseignez l’URL de Prometheus : http://host.docker.internal:9090.
=>Cliquez sur Save & Test pour vérifier que la connexion est établie.

### 6. Visualiser les Métriques dans Grafana

Après avoir configuré Prometheus comme source de données, vous pouvez créer des tableaux de bord dans Grafana pour visualiser vos métriques. Utilisez les noms des métriques que vous avez définis dans Django, comme :

-http_requests_total : Nombre total de requêtes HTTP, classées par méthode et endpoint.
-active_users : Nombre d’utilisateurs actifs.
-request_latency_seconds : Latence des requêtes HTTP en secondes.
-response_size_bytes : Taille des réponses HTTP en octets.

### 7. Vérifier les Métriques dans Prometheus

Vous pouvez également accéder directement à Prometheus pour voir les métriques brutes en texte brut.

=>Ouvrez http://localhost:9090 dans votre navigateur.
=>Allez à Status > Targets pour vérifier que Prometheus scrappe bien l'endpoint /metrics de votre application Django.
=>Allez à Graph et tapez le nom des métriques (par exemple, http_requests_total) pour voir les données collectées.

### 8. Fichiers Importants

Dockerfile.dev : Définit l’image pour le service Django.
docker-compose.yml : Configure les services Django, Prometheus, et Grafana.
prometheus.yml : Fichier de configuration de Prometheus, définissant les cibles de scraping, y compris l'URL /metrics de Django.
