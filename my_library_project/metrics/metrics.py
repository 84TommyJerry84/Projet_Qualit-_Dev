# metrics/metrics.py
from prometheus_client import Counter, Gauge, Histogram, Summary

# Counter : Compte le nombre de requêtes HTTP par méthode et endpoint
http_requests_total = Counter(
    'http_requests_total', 
    'Total HTTP requests', 
    ['method', 'endpoint']
)

# Gauge : Suivi du nombre d'utilisateurs actifs
active_users = Gauge(
    'active_users', 
    'Number of active users'
)

# Histogram : Mesure la latence des requêtes HTTP
request_latency = Histogram(
    'request_latency_seconds', 
    'Latency of HTTP requests in seconds'
)

# Summary : Mesure la taille des réponses HTTP, avec statistiques sur les percentiles
response_size = Summary(
    'response_size_bytes', 
    'Size of HTTP response in bytes'
)
