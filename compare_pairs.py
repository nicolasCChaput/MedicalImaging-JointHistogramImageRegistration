"""
compare_pairs.py

Mesures de similarité entre deux images.

Auteur: Nicolas Claveau-Chaput
"""

import numpy as np
import SimpleITK as sitk


def load_images(I_path, J_path):
    I = sitk.GetArrayFromImage(
        sitk.ReadImage(I_path)
    ).astype(np.float64)

    J = sitk.GetArrayFromImage(
        sitk.ReadImage(J_path)
    ).astype(np.float64)

    return I, J


def compare_ssd(I_path, J_path):
    I, J = load_images(I_path, J_path)

    ssd = np.sum((I - J) ** 2)

    print(f"SSD = {ssd}")

    return ssd


def compare_cr(I_path, J_path):
    I, J = load_images(I_path, J_path)

    correlation = np.corrcoef(
        I.flatten(),
        J.flatten()
    )[0, 1]

    print(f"Correlation = {correlation}")

    return correlation


def compare_im(I_path, J_path):
    """
    Information mutuelle.

    À compléter.
    """

    print("Mutual information not implemented yet.")
