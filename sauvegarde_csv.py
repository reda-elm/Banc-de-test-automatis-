import csv
import os
from datetime import datetime

# Colonnes de l'en-tête du CSV
COLONNES = [
    "horodatage",
    "numero_serie",
    "id_test",
    "nom_test",
    "lim_inf",
    "lim_sup",
    "mesure",
    "unite",
    "resultat",
    "uid_cpu",
    "operateur",
    "poste",
]

# Chemin par défaut vers resultats/resultats_tests.csv à la racine du projet
FICHIER_PAR_DEFAUT = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "resultats",
    "resultats_tests.csv",
)


class GestionnaireCSV:
    # Crée le dossier et écrit l'en-tête si le fichier n'existe pas encore
    def __init__(self, chemin_fichier=FICHIER_PAR_DEFAUT, separateur=";"):
        self.chemin_fichier = chemin_fichier
        self.separateur = separateur

        dossier = os.path.dirname(self.chemin_fichier)
        if dossier:
            os.makedirs(dossier, exist_ok=True)

        # utf-8-sig pour qu'Excel affiche bien les accents
        if not os.path.exists(self.chemin_fichier) or os.path.getsize(self.chemin_fichier) == 0:
            with open(self.chemin_fichier, "w", newline="", encoding="utf-8-sig") as f:
                csv.writer(f, delimiter=self.separateur).writerow(COLONNES)

    # Ajoute une ligne de résultat à la fin du CSV
    def enregistrer(self, numero_serie, id_test, nom_test, lim_inf, lim_sup,
                    mesure, resultat, uid_cpu, operateur, poste, unite=""):
        ligne = [
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            numero_serie,
            id_test,
            nom_test,
            lim_inf,
            lim_sup,
            "" if mesure is None else mesure,
            unite,
            resultat,
            uid_cpu,
            operateur,
            poste,
        ]
        with open(self.chemin_fichier, "a", newline="", encoding="utf-8-sig") as f:
            csv.writer(f, delimiter=self.separateur).writerow(ligne)

    # Retourne PASS si la mesure est dans les limites, sinon FAIL
    @staticmethod
    def verdict(mesure, lim_inf, lim_sup):
        if mesure is None:
            return "FAIL"
        return "PASS" if lim_inf <= mesure <= lim_sup else "FAIL"
