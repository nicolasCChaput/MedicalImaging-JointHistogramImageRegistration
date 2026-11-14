"""
transform_grid.py

Numéro 3 - Transformations géométriques.

Arguments
    --theta : float
        Angle de rotation autour de l'axe des x en degré.
    --omega : float
        Angle de rotation autour de l'axe des y en degré.
    --phi : float
        Angle de rotation autour de l'axe des z en degré.
    --p : float
        Valeur du vecteur pour la translation en x.
    --q : float
        Valeur du vecteur pour la translation en y.
    --r : float
        Valeur du vecteur pour la translation en z.
    --s : float
        Homothétie (scaling) ajouter à la transformation.


Exemple d'usage (Windows) :
    python3 main.py compare

Auteur: Nicolas Claveau-Chaput
"""

import numpy as np
import matplotlib.pyplot as plt

def grid_generator(width= 20, length= 20, height= 5):
    """
    Génère une grille régulière de points 3D.
    20 x 20 x 5 = 2000 points

    Paramètres
    ----------
    width : int
        Largeur de la grille de points.
    length : int
        Longueur de la grille de points.
    height : int
        Hauteur de la grille de points.

    Retours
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


def trans_rigid(theta, omega, phi, p, q, r):
    """
    Crée la matrice de transformation rigide selon :
        - Une rotation d'angle theta autour de l'axe x.
        - Une rotation d'angle omega autour de l'axe y.
        - Une rotation d'angle phi autour de l'axe z.

        - Une translation du vecteur t = {p, q, r}.

    Paramètres
    ----------
    theta : float
        Angle de rotation autour de l'axe des x en degré.
    omega : float
        Angle de rotation autour de l'axe des y en degré.
    phi : float
        Angle de rotation autour de l'axe des z en degré.
    p : float
        Valeur du vecteur pour la translation en x.
    q : float
        Valeur du vecteur pour la translation en y.
    r : float
        Valeur du vecteur pour la translation en z.

    Retours
    -------
    grille_transformed : array
        Coordonnées matrice des transformations.
    """

    # Conversion des angles de transformation de degré en radiant
    theta = np.deg2rad(theta)
    omega = np.deg2rad(omega)
    phi = np.deg2rad(phi)

    # Référence pour les matrices de rotation : diapo 187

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

    # Multiplié les matrice rotationnée en x, y et z afin d'obtenir notre ensemble de point rotationné
    matrice_rotationnée = rotation_x @ rotation_y @ rotation_z

    # Définir une matrice identité 4x4
    matrice_transformée = np.identity(4)
    # Mettre notre matrice de rotation dans le bloc 3x3
    matrice_transformée[:3, :3] = matrice_rotationnée
    # Ajouter la translation à la ligne
    matrice_transformée[:3, 3] = [p, q, r]

    print("Transformed matrix:")
    print(matrice_transformée)
    # Visualisation du résultat:
    # [
    #  [r11 r12 r13 p]
    #  [r21 r22 r23 q]
    #  [r31 r32 r33 r]
    #  [0   0   0   1]
    # ]

    return matrice_transformée


def similitude(s, theta, omega, phi, p, q, r):
    """
    Crée la matrice de transformation rigide selon :
        - Une rotation d'angle theta autour de l'axe x.
        - Une rotation d'angle omega autour de l'axe y.
        - Une rotation d'angle phi autour de l'axe z.

        - Une translation du vecteur t = {p, q, r}.

    Le tout, en ajoutant une homothétie (scalling) de valeur s.

    Paramètres
    ----------
    s : float
        Homothétie (scaling) ajouter à la transformation.
    theta : float
        Angle de rotation autour de l'axe des x en degré.
    omega : float
        Angle de rotation autour de l'axe des y en degré.
    phi : float
        Angle de rotation autour de l'axe des z en degré.
    p : float
        Valeur du vecteur pour la translation en x.
    q : float
        Valeur du vecteur pour la translation en y.
    r : float
        Valeur du vecteur pour la translation en z.

    Retours
    -------
    grille_transformed : array
        Coordonnées matrice des transformations.
    """

    # Matrice des transformée
    matrice_transformée = trans_rigid(theta, omega, phi, p, q, r)

    # Applicage du scalling
    matrice_transformée[:3, :3] *= s

    return matrice_transformée


def afficher_grilles(grille_originale,grille_transformee):
    """
    Affiche la grille originale et la grille transformée.

    Paramètres
    ----------
    grille_originale : array
        Grille de point originale.
    grille_transformée : array
        Grille de point transformée.
    """

    fig = plt.figure(figsize=(8, 8))

    ax = fig.add_subplot(111, projection="3d")

    # Grille originale
    ax.scatter(
        grille_originale[:, 0],
        grille_originale[:, 1],
        grille_originale[:, 2],
        c="black",
        label="Original",
        alpha=0.5,
        s=5
    )

    # Grille transformée
    ax.scatter(
        grille_transformee[:, 0],
        grille_transformee[:, 1],
        grille_transformee[:, 2],
        c="red",
        label="Transformed",
        alpha=0.8,
        s=15
    )

    # Légende
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")
    ax.legend()

    plt.show()


def transform_grid(theta, omega, phi, p, q, r, s):
    """
    Gestion des appels des transformations de matrices et de l'affichage

    Paramètres
    ----------
    grille_originale : array
        Grille de point originale.
    grille_transformée : array
        Grille de point transformée.
    """
    
    grille_originale = grid_generator()

    # S'il y a une valeur au scalling, appeler similitude, sinon trans_rigid
    if s != 1:
        matrice_transformée = similitude(s, theta, omega, phi, p, q, r)
    else:
        matrice_transformée = trans_rigid(theta, omega, phi, p, q, r)

    # Appliqué la matrice de transformation sur la grille originale
    # Initialement grille_transformée = grille_originale @ matrice_transformée
    # Avec l'aide de Copilot, j'ai identifié que la transformation sur la grille transformée était mal appliqué sur les translations
    grille_transformée = (matrice_transformée @ grille_originale.T).T

    # print(grille_originale[0])
    # print(grille_transformée[0])

    # Afficher les grilles
    afficher_grilles(grille_originale, grille_transformée)