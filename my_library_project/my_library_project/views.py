from django.shortcuts import render

# Vue pour la page d'accueil
def home(request):
    return render(request, 'my_library_project/index.html')
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')
