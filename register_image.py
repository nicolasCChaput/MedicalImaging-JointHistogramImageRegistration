"""
register_image.py

Fonctions de translation, rotation
et recalage d'images.

Auteur: Nicolas Claveau-Chaput
"""

import numpy as np
import matplotlib.pyplot as plt
import SimpleITK as sitk
from scipy.ndimage import shift
from scipy.ndimage import rotate


def translate_image(image_path, p, q):
    """
    Translation d'une image 2D.
    """

    image = sitk.GetArrayFromImage(
        sitk.ReadImage(image_path)
    )

    translated = shift(
        image,
        shift=(p, q)
    )

    plt.imshow(translated, cmap="gray")
    plt.title("Translated Image")
    plt.show()

    return translated


def register_translation_ssd(I_path, J_path):
    """
    Recherche de la meilleure translation
    selon le SSD.

    À compléter.
    """

    print("Translation registration not implemented yet.")


def rotate_image(image_path, theta):
    """
    Rotation d'une image 2D.
    """

    image = sitk.GetArrayFromImage(
        sitk.ReadImage(image_path)
    )

    rotated = rotate(
        image,
        angle=theta,
        reshape=False
    )

    plt.imshow(rotated, cmap="gray")
    plt.title("Rotated Image")
    plt.show()

    return rotated


def register_rotation_ssd(I_path, J_path):
    """
    Recherche du meilleur angle
    selon le SSD.

    À compléter.
    """

    print("Rotation registration not implemented yet.")


def register_rigid_ssd(I_path, J_path):
    """
    Recalage rigide complet.

    À compléter.
    """

    print("Rigid registration not implemented yet.")