"""
transform_grid.py

Transformations géométriques.

Auteur: Nicolas Claveau-Chaput
"""

import numpy as np
import matplotlib.pyplot as plt

def grid_generator(width= 20, length= 20, height= 5):
    """
    Génère une grille régulière de points 3D.
    20 x 20 x 5 = 2000 points

    Parameters
    ----------
    width : int
        Largeur de la grille de points.
    length : int
        Longueur de la grille de points.
    height : int
        Hauteur de la grille de points.

    Returns
    -------
    points : array(N,4)
        Coordonnées des points.
    """

    points = []

    for x in range(width):
        for y in range(length):
            for z in range(height):
                # Ajouter la quatrième dimension en préparation pour les transformations spatiales
                points.append([x, y, z, 1])

    return np.array(points)


def trans_rigide(theta, omega, phi, p, q, r):
    """
    Transforme une grille de points 3D selon:
        - Une rotation d'angle theta autour de l'axe x.
        - Une rotation d'angle omega autour de l'axe y.
        - Une rotation d'angle phi autour de l'axe z.

        - Une translation du vecteur t = {p, q, r}.

    Parameters
    ----------
    theta : int
        Angle de rotation autour de l'axe des x en degré.
    omega : int
        Angle de rotation autour de l'axe des y en degré.
    phi : int
        Angle de rotation autour de l'axe des z en degré.
    p : int
        Valeur du vecteur pour la translation en x.
    q : int
        Valeur du vecteur pour la translation en y.
    r : int
        Valeur du vecteur pour la translation en z.

    Returns
    -------
    grille_transformed : array(N,4)
        Coordonnées des points de la matrice transformée.
    """

    # Conversion des angles de transformation de degré en radiant
    theta = np.deg2rad(theta)
    omega = np.deg2rad(omega)
    phi = np.deg2rad(phi)

    # Référence pour les matrices de rotation: diapo 187

    # Obtention de notre ensemble de point rotationné en x
    rotation_x = np.array([
        [1, 0, 0],
        [0, np.cos(theta), -np.sin(theta)],
        [0, np.sin(theta), np.cos(theta)]
    ])

    # Obtention de notre ensemble de point rotationné en y
    rotation_y = np.array([
        [np.cos(omega), 0, np.sin(omega)],
        [0, 1, 0],
        [-np.sin(omega), 0, np.cos(omega)]
    ])

    # Obtention de notre ensemble de point rotationné en z
    rotation_z = np.array([
        [np.cos(phi), -np.sin(phi), 0],
        [np.sin(phi), np.cos(phi), 0],
        [0, 0, 1]
    ])

    # Multiplié les matrice rotationné en x, y et z afin d'obtenir notre ensemble de point rotationné
    matrice_rotationné = rotation_x @ rotation_y @ rotation_z

    # Définir une matrice identité 4x4
    matrice_resultante = np.identity(4)

    # Mettre notre matrice de rotation dans le bloc 3x3
    matrice_resultante[:3, :3] = matrice_rotationné

    # Ajouter la translation à la ligne
    matrice_resultante[:3, 3] = [p, q, r]

    print(matrice_resultante)
    # Visualisation du résultat:
    # [
    #  [r11 r12 r13 p]
    #  [r21 r22 r23 q]
    #  [r31 r32 r33 r]
    #  [0   0   0   1]
    # ]

    return matrice_resultante


def similitude(scale, theta, omega, phi, p, q, r):
    """
    Transformation de similitude.
    """

    T = trans_rigide(
        theta,
        omega,
        phi,
        p,
        q,
        r
    )

    T[:3, :3] *= scale

    print(T)

    return T