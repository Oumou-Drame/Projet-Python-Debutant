import csv


def symbole_existe_dans_csv(symbole, fichier_csv="symboles_prix.csv"):
    symbole = symbole.strip().upper()
    with open(fichier_csv, mode="r", encoding="utf-8", newline="") as f:
        lecteur = csv.DictReader(f)
        for ligne in lecteur:
            if ligne["symbole"].strip().upper() == symbole:
                return True
    return False