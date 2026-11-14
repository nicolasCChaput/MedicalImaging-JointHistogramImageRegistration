"""
show_joint_hist.py

Numéro 1 - Affichage de l'histogramme conjoint de deux images.

Arguments
    --I (REQUIS) : string
        Chemin vers l'image I. ("path/to/image.jpg ou png")
    --J (REQUIS) : string
        Chemin vers les images J. ("path/to/image.jpg ou png")
    --bin : int
        Nombre de classes, soit le nombre d'intervalles de valeurs.

Exemple d'usage (Windows) :
    python3 main.py joint_hist --I "C:/path/to/Data_TP2/I1.png" --J "C:/path/to/Data_TP2/J1.png" --bin 128

Auteur: Nicolas Claveau-Chaput
"""

import matplotlib.pyplot as plt
from PIL import Image
import numpy as np


def joint_hist(array_I, array_J, bin):
    """
    Calcule l'histogramme conjoint de deux images.

    Paramètres
    ----------
    I : array
        Array de la première image.
    J : array
        Array de la deuxième image.
    bins : int
        Nombre de classes, soit le nombre d'intervalles de valeurs.

    Retours
    -------
    histogram : array
        Histogramme conjoint.
    """

    if array_I.shape != array_J.shape:
        raise ValueError("The images must have the same shape.")

    # Interval de valeurs des images
    min_I, max_I = array_I.min(), array_I.max()
    min_J, max_J = array_J.min(), array_J.max()

    # Établir la largeur des classes selon la differences entre la plus grande et plus petite valeur dans les images. (souvent 255 - 0)
    taille_I = (max_I - min_I) / bin
    taille_J = (max_J - min_J) / bin

    # Convertir nos array en vecteur 1D
    vector_I = array_I.flatten()
    vector_J = array_J.flatten()

    # Initialisation de notre histogramme conjoint, puisque les images sont de la même taille -> la taille de l'histogramme sera (bin, bin)
    histogram = np.zeros((bin, bin), dtype=int)

    # Boucle partiellement fournit par Copilot: Parcourir les pixels de nos vecteurs simultanément
    for valeurs_I, valeurs_J in zip(vector_I, vector_J):

        # Déterminer dans quel intervalle (bin) tombe la valeur du pixel de l'image.
        bin_I = int((valeurs_I - min_I) / taille_I)
        bin_J = int((valeurs_J - min_J) / taille_J)

        # Cas particulier :
        # Si un pixel vaut exactement la valeur maximale, le calcul peut donner :
        # bin_I = bins,
        # alors que les indices valides vont seulement de 0 à bins - 1.
        bin_I = min(bin_I, bin - 1)
        bin_J = min(bin_J, bin - 1)

        # Incrémenter la case correspondante de l'histogramme conjoint.
        histogram[bin_I, bin_J] += 1

    return histogram


def show_joint_hist(image_I_path, image_J_path, bin):
    """
    Affiche l'histogramme conjoint de deux images.

    Paramètres
    ----------
    image_I_path : array
        Chemin vers la première image.
    image_J_path : array
        Chemin vers la deuxième image.
    bins : int
        Nombre de classes, soit le nombre d'intervalles de valeur.
    """

    # Loader le data des images
    image_I = Image.open(image_I_path)
    image_J = Image.open(image_J_path)

    # Convertir en array manipulable
    array_I = np.array(image_I)
    array_J = np.array(image_J)

    # Vérification des dimensions
    if array_I.shape != array_J.shape:
        raise ValueError("The images must have the same shape.")

    # Calcul de l'histogramme conjoint
    histogram = joint_hist(array_I, array_J, bin)

    # Vérification demandée au #1b
    n, p = array_I.shape[:2]
    if histogram.sum() != n * p:
        raise AssertionError("Error: The histogram of I and J do not match.")

    # Affichage de l'histogramme
    plt.figure(figsize=(8, 6))

    plt.imshow(np.log1p(histogram), origin="lower")

    # plt.colorbar(label="log(1 + fréquence)")
    plt.xlabel("Bins Image J")
    plt.ylabel("Bins Image I")
    plt.title("Joint histogram")

    plt.show()