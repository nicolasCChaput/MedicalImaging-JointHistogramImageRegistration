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
from register_image import (
    translate_image,
    register_translation_ssd,
    rotate_image,
    register_rotation_ssd,
    register_rigid_ssd
)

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
        "translate_image",
        help="Translate images towards the vector (p,q)"
    )

    parser_proj.add_argument(
        "--I",
        help="Lorem Ipsum"
    )
    parser_proj.add_argument(
        "--p",
        help="Lorem Ipsum"
    )
    parser_proj.add_argument(
        "--q",
        help="Lorem Ipsum"
    )

    parser_proj = subparsers.add_parser(
        "register_translation_ssd",
        help="2D image registration using translations only"
    )

    parser_proj.add_argument(
        "--I"
    )
    parser_proj.add_argument(
        "--J"
    )

    parser_proj = subparsers.add_parser(
        "rotate_image",
        help="2D rotation theta of an image from the point (0, 0)"
    )

    parser_proj.add_argument(
        "--I"
    )
    parser_proj.add_argument(
        "--theta"
    )

    parser_proj = subparsers.add_parser(
        "register_rotation_ssd",
        help="2D image registration using rotations only"
    )

    parser_proj.add_argument(
        "--I"
    )
    parser_proj.add_argument(
        "--J"
    )

    parser_proj = subparsers.add_parser(
        "register_rigid_ssd",
        help="2D image registration using rotations only"
    )

    parser_proj.add_argument(
        "--I"
    )
    parser_proj.add_argument(
        "--J"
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
    elif args.command == "translate_image":
        translate_image(
            args.I,
            args.p,
            args.q
        )

    elif args.command == "register_translation_ssd":
        register_translation_ssd(
            args.I,
            args.J
        )

    elif args.command == "rotate_image":
        rotate_image(
            args.I,
            args.theta
        )

    elif args.command == "register_rotation_ssd":
        register_rotation_ssd(
            args.I,
            args.J
        )

    elif args.command == "register_rigid_ssd":
        register_rigid_ssd(
            args.I,
            args.J
        )


if __name__ == "__main__":
    main()