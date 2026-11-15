# Travail pratique 2 — IMN530 : Reconstruction et analyse d'images médicales

Université de Sherbrooke
Faculté des sciences — Département d’informatique

Fait dans le cadre du cours IMN530 pour le professeur Maxime Descoteaux

## Auteur
Nicolas Claveau-Chaput

Sherbrooke, 15 novembre 2026

## Résumé du travail fait

Ce travail pratique porte sur les concepts fondamentaux du recalage d'images médicales.

Les fonctionnalités développées permettent :

- Le calcul et la visualisation d'histogrammes conjoints entre deux images;
- L'évaluation de différents critères de similarité :
  - SSD (Sum of Squared Differences);
  - Coefficient de corrélation (CR);
  - Information mutuelle (IM);
- La génération et la transformation de grilles régulières de points 3D;
- L'application de transformations spatiales :
- Transformations rigides (rotations et translations);
- Transformations de similitude (scaling, rotations et translations);
- Le recalage iconique 2D basé sur une descente de gradient;
- Le recalage par translation;
- Le recalage par rotation;
- Le recalage rigide combinant translations et rotations;
- L'analyse de la convergence à l'aide de l'évolution de l'énergie SSD;

L'ensemble du projet est accessible à partir d'une interface en ligne de commande reposant sur un argparser centralisé.

## Dépendances

Le projet a été développé en Python 3 et nécessite les bibliothèques suivantes :

- numpy
- matplotlib
- Pillow
- scipy
- scikit-image


## Installation

Avec pip :

```bash
pip install -r requirements.txt 
```