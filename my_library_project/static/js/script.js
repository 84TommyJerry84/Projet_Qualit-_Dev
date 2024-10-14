/** @format */

// Script JavaScript de base pour la page d'accueil

// Exemple d'une simple fonction pour afficher une alerte lorsque l'utilisateur clique sur un bouton
document.addEventListener("DOMContentLoaded", function () {
  const button = document.querySelector(".banner-content .btn");

  if (button) {
    button.addEventListener("click", function () {
      alert("Vous avez cliqué sur le bouton pour explorer les livres !");
    });
  }
});
