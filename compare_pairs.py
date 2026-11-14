"""
compare_pairs.py

Numéro 2 - Mesures de similarité entre deux images.

Arguments
    --I (REQUIS) : string
        Chemin vers l'image I. ("path/to/image.jpg ou png")
    --J (REQUIS) : string
        Chemin vers les images J. ("path/to/image.jpg ou png")

Exemple d'usage (Windows) :
    python3 main.py compare --I "C:/path/to/Data_TP2/I1.png" --J "C:/path/to/Data_TP2/J1.png"

Auteur: Nicolas Claveau-Chaput
"""

import numpy as np
from PIL import Image
from sklearn.metrics import mutual_info_score

def ssd(array_I, array_J):
    """
    Sum of square differences entre deux images.

    Paramètres
    ----------
    array_I : array
        Array de la première image.
    array_J : array
        Array de la deuxième image.

    Retours
    -------
    ssd : float
        Sum of square differences
    """

    # Calcul du ssd tel que décrit dans les notes de cours (diapo 65):
    ssd = np.sum((array_I - array_J) ** 2)

    return ssd


def cr(array_I, array_J):
    """
    Coefficient de corrélation entre deux images.

    Paramètres
    ----------
    array_I : array
        Array de la première image.
    array_J : array
        Array de la deuxième image.

    Retours
    -------
    coef_correlation : float
        Coefficient de corrélation
    """

    # Convertir nos array en vecteur 1D
    vecteur_I = array_I.flatten()
    vecteur_J = array_J.flatten()

    # Moyennes des vecteurs
    moyenne_I = np.mean(vecteur_I)
    moyenne_J = np.mean(vecteur_J)

    # Calcul du coefficients de corrélation tel que vu dans les notes de cours (diapo 88)
    # Formule du numérateur
    num = np.sum((vecteur_I - moyenne_I) * (vecteur_J - moyenne_J))

    # Formule du dénominateur
    den = np.sqrt(np.sum((vecteur_I - moyenne_I) ** 2)) * np.sqrt(np.sum((vecteur_J - moyenne_J) ** 2))

    coef_correlation = num / den

    return coef_correlation


def im(array_I, array_J):
    """
    Information mutuelle.

    Paramètres
    ----------
    array_I : array
        Array de la première image.
    array_J : array
        Array de la deuxième image.

    Retours
    -------
    im : float
        Information mutuelle
    """

    # Convertir nos array en vecteur 1D
    vecteur_I = array_I.flatten()
    vecteur_J = array_J.flatten()

    # Calculer l'information mutuel
    # Référence: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.mutual_info_score.html
    im = mutual_info_score(vecteur_I, vecteur_J)

    return im


def compare_pairs(image_I_path, image_J_path):
    """
    Compare deux images avec SSD, CR et IM.

    Paramètres
    ----------
    image_I_path : array
        Chemin vers la première image.
    image_J_path : array
        Chemin vers la deuxième image.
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

    # Calcul des trois métriques
    valeur_ssd = ssd(array_I, array_J)
    valeur_cr = cr(array_I, array_J)
    valeur_im = im(array_I, array_J)

    # Affichage des résultats
    print(f"SSD : {valeur_ssd}")
    print(f"CR  : {valeur_cr}")
    print(f"IM  : {valeur_im}")

    return {
        "ssd": valeur_ssd,
        "cr": valeur_cr,
        "im": valeur_im
    }


