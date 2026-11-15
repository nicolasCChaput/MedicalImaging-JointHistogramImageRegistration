"""
main.py

Gestionnaire du argparser.

Ce fichier agit comme point d'entrée principale du projet et permet
d'accéder aux différentes fonctionnalités développées dans le cadre
du TP2.

Sous-commandes disponibles :
    joint_hist     : Affichage d'histogramme conjoint de deux images.
    compare        : Mesure de similarité entre deux images.
    trans_rigid   : Transformation sur des grilles de points.

Auteur: Nicolas Claveau-Chaput
"""

import argparse

from show_joint_hist import show_joint_hist
from compare_pairs import compare_pairs
from transform_grid import transform_grid
from register_image import register_image

def main():

    parser = argparse.ArgumentParser(
        description= "Voici le argparser du TP2 d'IMN530"
    )
    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )


    # ---
    # Pour show_joint_hist.py
    # ---
    parser_view = subparsers.add_parser(
        "joint_hist",
        help="Display the joint histogram of two images."
    )

    parser_view.add_argument(
        "--I",
        required=True,
        help="Image I."
    )
    parser_view.add_argument(
        "--J",
        required=True,
        help="Image J."
    )
    parser_view.add_argument(
        "--bin",
        type=int,
        default=64,
        help="Size of the classes of colors."
    )
    # --- Fin show_joint_hist.py ---


    # ---
    # Pour compare_pairs.py
    # ---
    parser_proj = subparsers.add_parser(
        "compare",
        help="Returns: "
             "ssd: Sum of squared differences between two images"
             "cr: Correlation coefficient between two images"
             "im: Mutual information between two images"
    )

    parser_proj.add_argument(
        "--I",
        required=True,
        help="Image I."
    )
    parser_proj.add_argument(
        "--J",
        required=True,
        help="Image J."
    )
    # --- Fin compare_pairs.py ---


    # ---
    # Pour transform_grid.py
    # ---
    parser_proj = subparsers.add_parser(
        "trans_rigid",
        help="Applies and shows a defined transformation applied to a 3D matrix of points."
    )

    parser_proj.add_argument(
        "--theta",
        type=float,
        default=0,
        help="Rotation over the x axis."
    )
    parser_proj.add_argument(
        "--omega",
        type=float,
        default=0,
        help="Rotation over the y axis."
    )
    parser_proj.add_argument(
        "--phi",
        type=float,
        default=0,
        help="Translation over the x axis."
    )
    parser_proj.add_argument(
        "--p",
        type=float,
        default=0,
        help="Translation over the y axis."
    )
    parser_proj.add_argument(
        "--q",
        type=float,
        default=0,
        help="Translation over the z axis."
    )
    parser_proj.add_argument(
        "--r",
        type=float,
        default=0,
        help="Lorem Ipsum"
    )
    parser_proj.add_argument(
        "--s",
        type=float,
        default=1,
        help="Scalling value."
    )
    # --- Fin transform_grid.py ---

    # ---
    # Pour register_image.py
    # ---
    parser_proj = subparsers.add_parser(
        "register_image",
        help="Translation, rotation or rigid registration using ssd."
    )

    parser_proj.add_argument(
        "--type",
        choices=["trans", "rotation", "rigid"],
        required=True,
        help="Type of registration to apply."
    )

    parser_proj.add_argument(
        "--I",
        required=True,
        help="Reference image."
    )

    parser_proj.add_argument(
        "--J",
        required=True,
        help="Image to register."
    )

    # Paramètres translation
    parser_proj.add_argument(
        "--search_radius",
        type=float,
        default=20,
        help="Maxmum radius for the translation's search."
    )

    parser_proj.add_argument(
        "--step",
        type=float,
        default=1,
        help="Search step for the translation's search."
    )

    # Paramètres rotation
    parser_proj.add_argument(
        "--angle_min",
        type=float,
        default=-180,
        help="Minimal angle to test."
    )

    parser_proj.add_argument(
        "--angle_max",
        type=float,
        default=180,
        help="Maximum angle to test."
    )

    # Paramètres descente de gradient
    parser_proj.add_argument(
        "--learning_rate",
        type=float,
        default=0.00001,
        help="Learning rate to the gradient descent."
    )

    parser_proj.add_argument(
        "--delta",
        type=float,
        default=1.0,
        help="Pertubation used to approximate the gradient."
    )

    parser_proj.add_argument(
        "--max_iterations",
        type=int,
        default=50,
        help="Max number of iteration."
    )

    parser_proj.add_argument(
        "--optimization",
        choices=["Yes", "No"],
        default="No",
        help="Apply optimization."
    )

    # --- Fin register_image.py ---


    # --- Gestion de l'appel de main.py ---

    args = parser.parse_args()

    # --- show_joint_hist.py ---
    if args.command == "joint_hist":
        show_joint_hist(
            args.I,
            args.J,
            args.bin
        )

    # --- compare_pairs.py ---
    elif args.command == "compare":
        compare_pairs(
            args.I,
            args.J
        )

    # --- transform_grid.py ---
    elif args.command == "trans_rigid":
        transform_grid(
            args.theta,
            args.omega,
            args.phi,
            args.p,
            args.q,
            args.r,
            args.s
        )

    # --- register_image.py ---
    elif args.command == "register_image":
        register_image(
            args.type,
            args.I,
            args.J,
            args.search_radius,
            args.step,
            args.angle_min,
            args.angle_max,
            args.learning_rate,
            args.delta,
            args.max_iterations,
            args.optimization
        )


if __name__ == "__main__":
    main()