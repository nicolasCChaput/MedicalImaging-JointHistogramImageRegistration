"""
transform_grid.py

Transformations géométriques.

Auteur: Nicolas Claveau-Chaput
"""

import numpy as np


def trans_rigide(theta, omega, phi, p, q, r):
    """
    Matrice de transformation rigide 3D.
    """

    theta = np.deg2rad(theta)
    omega = np.deg2rad(omega)
    phi = np.deg2rad(phi)

    Rx = np.array([
        [1, 0, 0],
        [0, np.cos(theta), -np.sin(theta)],
        [0, np.sin(theta), np.cos(theta)]
    ])

    Ry = np.array([
        [np.cos(omega), 0, np.sin(omega)],
        [0, 1, 0],
        [-np.sin(omega), 0, np.cos(omega)]
    ])

    Rz = np.array([
        [np.cos(phi), -np.sin(phi), 0],
        [np.sin(phi), np.cos(phi), 0],
        [0, 0, 1]
    ])

    R = Rz @ Ry @ Rx

    T = np.eye(4)
    T[:3, :3] = R
    T[:3, 3] = [p, q, r]

    print(T)

    return T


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