from django.shortcuts import render

<<<<<<< Updated upstream
def home(request):
    return render(request, 'home.html')
=======
# Vue pour la page d'accueil
def home(request):
    return render(request, 'my_library_project/index.html')
>>>>>>> Stashed changes
