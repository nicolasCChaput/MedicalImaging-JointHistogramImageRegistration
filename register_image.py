"""
register_image.py

Numéro 4 - Translation, rotation et recalage d'images 2D par minimisation de la SSD.

Arguments
    --type (REQUIS) : string
        Type de recalage à effectuer.
        Choix possibles :
            trans    : recalage par translation
            rotation : recalage par rotation
            rigid    : recalage rigide

    --I (REQUIS) : string
        Chemin vers l'image de référence.
        ("path/to/image.jpg" ou ".png")

    --J (REQUIS) : string
        Chemin vers l'image à recaler. ("path/to/image.jpg" ou ".png")

    --search_radius : float
        Rayon de recherche utilisé pour le recalage par translation.

    --step : float
        Pas de recherche utilisé pour le recalage par translation ou rotation.

    --angle_min : float
        Angle minimum testé lors du recalage par rotation.

    --angle_max : float
        Angle maximum testé lors du recalage par rotation.

    --learning_rate : float
        Taux d'apprentissage utilisé lors de la descente de gradient du recalage rigide.

    --delta : float
        Perturbation utilisée pour approximer numériquement le gradient.

    --max_iterations : int
        Nombre maximal d'itérations de la descente de gradient.

Exemples d'usage (Windows)

    Recalage par translation :
    python3 main.py register_image --type trans --I "C:/path/to/Data_TP2/I1.png" --J "C:/path/to/Data_TP2/J1.png" --search_radius 20 --step 1

    Recalage par rotation :
    python3 main.py register_image --type rotation --I "C:/path/to/Data_TP2/I1.png" --J "C:/path/to/Data_TP2/J1.png" --angle_min -45 --angle_max 45 --step 1

    Recalage rigide :
    python3 main.py register_image --type rigid --I "C:/path/to/Data_TP2/I1.png" --J "C:/path/to/Data_TP2/J1.png" --learning_rate 0.01 --delta 0.5 --max_iterations 100 --optimization Yes

Auteur: Nicolas Claveau-Chaput
"""

import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

from scipy.ndimage import shift # translation
from scipy.ndimage import rotate # rotation
from compare_pairs import ssd # Calcul du ssd


def translate_image(image, p, q):
    """
    Translation d'une image 2D.

    Paramètres
    ----------
    image : array
        Image d'entrée
    p : float
        Translation selon l'axe y.
    q : float
        Translation selon l'axe x.

    Retour
    -------
    translation : array
        Image translatée.
    """

    # Référence https://docs.scipy.org/doc/scipy/reference/generated/scipy.ndimage.shift.html
    translation = shift(image, shift=(p, q))

    return translation


def register_translation_ssd(image_I_path, image_J_path, search_radius, step):
    """
    Recherche la translation selon le meilleur SSD calculé.

    Paramètres
    ----------
    image_I_path : string
        Chemin de l'image I, l'objectif de la translation.
    image_J_path : string
        Chemin de l'image J, l'image transformé vers l'image I
    search_radius : float
        Rayon de recherche de la translation.
    step : float
        Pas de la translation.
    """

    # Loader le data des images
    image_I = Image.open(image_I_path)
    image_J = Image.open(image_J_path)

    # Convertir en array manipulable
    array_I = np.array(image_I)
    array_J = np.array(image_J)

    # Initialisé le meilleur ssd au pire possible soit infini
    meilleur_ssd = np.inf

    # Itération p et q ou le ssd est à son meilleur
    meilleur_p = 0
    meilleur_q = 0

    energies_enregistrées = []

    # Recherche de la meilleure translation en visitant le rayon autour
    for p in np.arange(-search_radius, search_radius + step, step): # np.arrange(start, stop, step)
        for q in np.arange(-search_radius,search_radius + step, step):

            # Applicage de la translation
            translation_J = translate_image(array_J, p, q)

            # Calcul du ssd
            valeur_ssd = ssd(array_I, translation_J)
            energies_enregistrées.append(valeur_ssd)

            # Mise à jour du meilleur ssd trouvé
            if valeur_ssd < meilleur_ssd:

                meilleur_ssd = valeur_ssd
                meilleur_p = p
                meilleur_q = q

                # Affichage des données mise à jour (fournit par Copilot)
                print(
                    f"SSD={meilleur_ssd:.2f} "
                    f"p={meilleur_p:.1f} "
                    f"q={meilleur_q:.1f}"
                )

                # Affichage pour débogage
                plt.clf()
                plt.imshow(translation_J, cmap="gray")
                plt.pause(0.2)

    # Affichage (fournit par Copilot)
    print("")
    print("Meilleure translation")
    print(f"p = {meilleur_p}")
    print(f"q = {meilleur_q}")
    print(f"SSD = {meilleur_ssd}")

    # Affichage de la courbe d'énergie
    plt.figure(figsize=(8, 5))

    plt.plot(energies_enregistrées)
    plt.xlabel("Itération")
    plt.ylabel("SSD")
    plt.title("Évolution de l'énergie SSD")
    plt.show()


def rotate_image(image, theta):
    """
    Rotation d'une image 2D.

    Paramètres
    ----------
    image : array
        Image d'entrée.
    theta : float
        Angle de rotation en degrés.

    Retour
    -------
    rotation : array
        Image rotatée.
    """

    # Référence: https://docs.scipy.org/doc/scipy/reference/generated/scipy.ndimage.rotate.html
    rotation = rotate(image, angle=theta, reshape=False)

    return rotation



def register_rotation_ssd(image_I_path, image_J_path, angle_min, angle_max, step):
    """
    Recherche l'angle minimisant le SSD.

    Paramètres
    ----------
    image_I_path : string
        Image de référence.
    image_J_path : string
        Image à recaler.
    angle_min : float
        Angle minimum à tester.
    angle_max : float
        Angle maximum à tester.
    step : float
        Pas angulaire.
    """

    # Loader le data des images
    image_I = Image.open(image_I_path)
    image_J = Image.open(image_J_path)

    # Convertir en array manipulable
    array_I = np.array(image_I)
    array_J = np.array(image_J)

    # Initialisé le meilleur ssd au pire possible soit infini
    meilleur_ssd = np.inf

    # Angle theta ou le ssd est à son meilleur
    meilleur_theta = 0

    energies_enregistrées = []

    # Recherche de la meilleure rotation en regardant les rotations possibles
    for theta in np.arange(angle_min, angle_max + step, step):

        # Applicage de la rotation
        rotation_J = rotate_image(array_J, theta)

        # Calcul du ssd
        valeur_ssd = ssd(array_I, rotation_J)
        energies_enregistrées.append(valeur_ssd)

        # Mise à jour du meilleur résultat
        if valeur_ssd < meilleur_ssd:

            meilleur_ssd = valeur_ssd
            meilleur_theta = theta

            # Affichage des données mise à jour (fournit par Copilot)
            print(
                f"SSD={meilleur_ssd:.2f} "
                f"theta={meilleur_theta:.2f}"
            )

            # Affichage pour débogage
            plt.clf()
            plt.imshow(rotation_J, cmap="gray")
            plt.pause(0.2)

    # Affichage (fournit par Copilot)
    print("")
    print("Meilleure rotation")
    print(f"theta = {meilleur_theta}")
    print(f"SSD = {meilleur_ssd}")

    # Affichage de la courbe d'énergie
    plt.figure(figsize=(8, 5))

    plt.plot(energies_enregistrées)
    plt.xlabel("Itération")
    plt.ylabel("SSD")
    plt.title("Évolution de l'énergie SSD")
    plt.show()


def rigid_transform(image, p, q, theta):
    """
    Translation et rotation d'une image 2D.

    Paramètres
    ----------
    image : array
        Image d'entrée.
    p : float
        Translation selon l'axe y.
    q : float
        Translation selon l'axe x.
    theta : float
        Angle de rotation en degrés.

    Retour
    -------
    image_transformée : array
        Image tranlatée et rotaté.
    """

    image_transformée = rotate_image(image, theta)

    image_transformée = translate_image(image_transformée, p, q)

    return image_transformée



def register_rigid_ssd(image_I_path, image_J_path, learning_rate, delta, max_iterations, optimization):
    """
    Translation et rotation d'une image 2D.

    Paramètres
    ----------
    image_I_path : string
        Image de référence.
    image_J_path : string
        Image à recaler.
    learning rate : float
        Taux d'apprentissage utilisé lors de la descente de gradient.
        Contrôle l'amplitude des mises à jour des paramètres.
    delta : float
        Pertubation pour approximer le gradient de la fonction ssd
    max_iterations : int
        Nombre d'itérations maximales de la descente de gradient.
    """

    # Loader le data des images
    image_I = Image.open(image_I_path)
    image_J = Image.open(image_J_path)

    # Convertir en array manipulable
    array_I = np.array(image_I, dtype=float)
    array_J = np.array(image_J, dtype=float)

    # Paramètres initiaux
    p = 0.0
    q = 0.0
    theta = 0.0

    energies_enregistrées = []

    for iteration in range(max_iterations + 1):

        # Application de la translation et rotation
        transformée_J = rigid_transform(array_J, p, q, theta)

        # Calcul du ssd pour la transformation
        valeur_ssd = ssd(array_I, transformée_J)
        energies_enregistrées.append(valeur_ssd)

        # Gradient numérique de p
        gradient_p = (ssd(array_I, rigid_transform(array_J, p + delta, q, theta)) - valeur_ssd) / delta

        # Gradient numérique de p
        gradient_q = (ssd(array_I, rigid_transform(array_J, p, q + delta, theta)) - valeur_ssd) / delta

        # Gradient numérique de theta
        gradient_theta = (ssd(array_I,rigid_transform(array_J, p, q, theta + delta)) - valeur_ssd) / delta

        # Descente de gradient
        nouveau_p = p - (learning_rate * gradient_p)
        nouveau_q = q - (learning_rate * gradient_q)
        nouveau_theta = theta - (learning_rate * gradient_theta)

        ###
        # OPTIMISATION PAR PAS ADAPTATIF
        ###
        if optimization == "Yes":
            # Calcul du SSD avec les nouveaux paramètres
            nouvelle_transformée_J = rigid_transform(array_J, nouveau_p, nouveau_q, nouveau_theta)

            nouveau_ssd = ssd(array_I, nouvelle_transformée_J)
            # Pas adaptatif
            if nouveau_ssd < valeur_ssd:

                # Accepter la mise à jour
                p = nouveau_p
                q = nouveau_q
                theta = nouveau_theta

                # Augmenter légèrement le pas
                learning_rate *= 1.05

            else:
                # Refuser la mise à jour et réduire le pas
                learning_rate *= 0.5
        else: # Standard
            p = nouveau_p
            q = nouveau_q
            theta = nouveau_theta

        # Affichage pour débogage
        plt.clf()
        plt.title(f"Itération {iteration}")
        plt.imshow(transformée_J, cmap="gray")
        plt.pause(0.1)

        print(
            f"Itération {iteration}"
            f" | SSD={valeur_ssd:.2f}"
            f" | lr={learning_rate:.2e}"
            f" | p={p:.2f}"
            f" | q={q:.2f}"
            f" | theta={theta:.2f}"
        )

    print("")
    print("Paramètres finaux")
    print(f"p = {p}")
    print(f"q = {q}")
    print(f"theta = {theta}")
    print(f"SSD = {min(energies_enregistrées)}")
    print(f"Optimized = {optimization}")

    # Affichage de la courbe d'énergie
    plt.figure(figsize=(8, 5))

    plt.plot(energies_enregistrées)
    plt.xlabel("Itération")
    plt.ylabel("SSD")
    plt.title("Descente de gradient - SSD")
    plt.show()


def register_image(type, image_I_path, image_J_path, search_radius, step, angle_min, angle_max, learning_rate, delta, max_iterations, optimization):
    """
    Gestion des appels des translation, rotation et transformation rigide

    Paramètres
    ----------
    type : string
        Type de transformation souhaitée.
    image_I_path : string
        Image de référence.
    image_J_path : string
        Image à recaler.
    search_radius : float
        Rayon de recherche de la translation.
    step : float
        Pas de la translation / Pas angulaire.
    angle_min : float
        Angle minimum à tester.
    angle_max : float
        Angle maximum à tester.
    learning rate : float
        Taux d'apprentissage utilisé lors de la descente de gradient.
        Contrôle l'amplitude des mises à jour des paramètres.
    delta : float
        Pertubation pour approximer le gradient de la fonction ssd
    max_iterations : int
        Nombre d'itérations maximales de la descente de gradient.
    """

    if(type == "trans"):
        register_translation_ssd(image_I_path, image_J_path, search_radius, step)
        return
    elif(type == "rotation"):
        register_rotation_ssd(image_I_path, image_J_path, angle_min, angle_max, step)
        return
    elif(type == "rigid"):
        register_rigid_ssd(image_I_path, image_J_path, learning_rate, delta, max_iterations, optimization)
        return