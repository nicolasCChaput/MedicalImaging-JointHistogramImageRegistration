"""
show_joint_hist.py

Affichage de l'histogramme conjoint de deux images.

Auteur: Nicolas Claveau-Chaput
"""

import matplotlib.pyplot as plt
import SimpleITK as sitk
import numpy as np


def show_joint_hist(image_I_path, image_J_path, bins=64):
    """
    Affiche l'histogramme conjoint de deux images.

    Parameters
    ----------
    image_I_path : str
    image_J_path : str
    bins : int
    """

    image_I = sitk.GetArrayFromImage(
        sitk.ReadImage(image_I_path)
    ).flatten()

    image_J = sitk.GetArrayFromImage(
        sitk.ReadImage(image_J_path)
    ).flatten()

    plt.hist2d(image_I, image_J, bins=int(bins))
    plt.xlabel("Image I")
    plt.ylabel("Image J")
    plt.title("Joint Histogram")
    plt.colorbar()
    plt.show()