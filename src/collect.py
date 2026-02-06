"""
collect.py - Génération d'un dataset synthétique d'offres d'emploi Data/IA en France.
En production, ce script serait remplacé par un appel API (Pôle Emploi, LinkedIn, etc.)
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Pour la reproductibilité (même résultats à chaque exécution)
np.random.seed(42)
random.seed(42)

def generate_job_data(n_offres=1500):
    """Génère n offres d'emploi réalistes dans le domaine Data/IA."""

    postes = {
        "Data Analyst": {"salaire_min": 35000, "salaire_max": 55000, "poids": 30},
        "Data Scientist": {"salaire_min": 42000, "salaire_max": 70000, "poids": 25},
        "Data Engineer": {"salaire_min": 45000, "salaire_max": 72000, "poids": 20},
        "ML Engineer": {"salaire_min": 48000, "salaire_max": 78000, "poids": 10},
        "BI Analyst": {"salaire_min": 33000, "salaire_max": 50000, "poids": 8},
        "NLP Engineer": {"salaire_min": 45000, "salaire_max": 75000, "poids": 4},
        "MLOps Engineer": {"salaire_min": 50000, "salaire_max": 80000, "poids": 3},
    }

    villes = {
        "Paris": 45, "Lyon": 12, "Toulouse": 8, "Nantes": 7,
        "Bordeaux": 6, "Lille": 6, "Marseille": 5, "Strasbourg": 4,
        "Rennes": 4, "Grenoble": 3,
    }

    contrats = {"CDI": 55, "CDD": 15, "Alternance": 20, "Stage": 10}

    experiences = {"Junior (0-2 ans)": 30, "Intermédiaire (2-5 ans)": 45, "Senior (5+ ans)": 25}

    competences_par_poste = {
        "Data Analyst": ["SQL", "Python", "Excel", "Power BI", "Tableau", "Pandas"],
        "Data Scientist": ["Python", "Scikit-learn", "TensorFlow", "SQL", "Statistiques", "PyTorch"],
        "Data Engineer": ["Python", "SQL", "Spark", "Airflow", "AWS", "Docker"],
        "ML Engineer": ["Python", "PyTorch", "Docker", "Kubernetes", "MLflow", "FastAPI"],
        "BI Analyst": ["SQL", "Power BI", "Tableau", "Excel", "DAX", "ETL"],
        "NLP Engineer": ["Python", "Hugging Face", "spaCy", "Transformers", "BERT", "LangChain"],
        "MLOps Engineer": ["Docker", "Kubernetes", "CI/CD", "MLflow", "AWS", "Terraform"],
    }

    # Fonctions utilitaires
    def choix_pondere(dictionnaire):
        items = list(dictionnaire.keys())
        # Si les valeurs sont des dicts (comme postes), on extrait le poids
        if isinstance(list(dictionnaire.values())[0], dict):
            poids = [v["poids"] for v in dictionnaire.values()]
        else:
            poids = list(dictionnaire.values())
        return random.choices(items, weights=poids, k=1)[0]

    def date_aleatoire(debut, fin):
        delta = fin - debut
        random_days = random.randint(0, delta.days)
        return debut + timedelta(days=random_days)

    # Génération des offres
    offres = []
    for i in range(n_offres):
        poste = choix_pondere(postes)
        ville = choix_pondere(villes)
        contrat = choix_pondere(contrats)
        experience = choix_pondere(experiences)

        info_poste = postes[poste]

        # Ajustement salaire selon expérience
        if "Junior" in experience:
            salaire = np.random.randint(info_poste["salaire_min"], info_poste["salaire_min"] + 10000)
        elif "Senior" in experience:
            salaire = np.random.randint(info_poste["salaire_max"] - 10000, info_poste["salaire_max"])
        else:
            salaire = np.random.randint(info_poste["salaire_min"] + 5000, info_poste["salaire_max"] - 5000)

        # Ajustement salaire Paris (+15%)
        if ville == "Paris":
            salaire = int(salaire * 1.15)

        # Compétences demandées (2 à 4 parmi celles du poste)
        nb_competences = random.randint(2, 4)
        competences = random.sample(competences_par_poste[poste], min(nb_competences, len(competences_par_poste[poste])))

        # Télétravail
        teletravail = random.choice(["Full remote", "Hybride", "Présentiel"])

        # Date de publication
        date_pub = date_aleatoire(datetime(2024, 1, 1), datetime(2025, 1, 31))

        offres.append({
            "id": f"JOB-{i+1:04d}",
            "poste": poste,
            "ville": ville,
            "contrat": contrat,
            "experience": experience,
            "salaire_annuel": salaire,
            "competences": ", ".join(competences),
            "teletravail": teletravail,
            "date_publication": date_pub.strftime("%Y-%m-%d"),
        })

    return pd.DataFrame(offres)


if __name__ == "__main__":
    import os

    # Chemin absolu vers la racine du projet
    project_root = r"C:\Projets\PYTHON\france-job-market-analysis"

    # Création des dossiers
    os.makedirs(os.path.join(project_root, "data", "raw"), exist_ok=True)
    os.makedirs(os.path.join(project_root, "data", "cleaned"), exist_ok=True)

    print("Génération du dataset...")
    df = generate_job_data(1500)

    # Sauvegarde avec chemin absolu
    output_path = os.path.join(project_root, "data", "raw", "offres_emploi_data_ia.csv")
    df.to_csv(output_path, index=False, encoding="utf-8")

    print(f"Dataset sauvegardé dans : {output_path}")
    print(f"Dataset généré : {len(df)} offres")
    print(df.head(10))
    print(f"\nDistribution des postes :")
    print(df["poste"].value_counts())