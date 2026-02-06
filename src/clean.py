"""
clean.py - Nettoyage et préparation des données d'offres d'emploi.
Transforme les données brutes (data/raw) en données exploitables (data/cleaned).
"""

import pandas as pd
import numpy as np
import os

# === CONFIGURATION ===
PROJECT_ROOT = r"C:\Projets\PYTHON\france-job-market-analysis"
RAW_PATH = os.path.join(PROJECT_ROOT, "data", "raw", "offres_emploi_data_ia.csv")
CLEANED_PATH = os.path.join(PROJECT_ROOT, "data", "cleaned", "offres_emploi_clean.csv")


def load_data(path):
    """Charge le dataset brut."""
    print(f"Chargement des données depuis : {path}")
    df = pd.read_csv(path)
    print(f"  → {df.shape[0]} lignes, {df.shape[1]} colonnes")
    return df


def diagnostic(df, etape=""):
    """Affiche un diagnostic rapide du dataset — utile à chaque étape."""
    print(f"\n{'='*50}")
    print(f"DIAGNOSTIC {etape}")
    print(f"{'='*50}")
    print(f"Dimensions : {df.shape[0]} lignes x {df.shape[1]} colonnes")
    print(f"\nValeurs manquantes :")
    print(df.isnull().sum())
    print(f"\nDoublons : {df.duplicated().sum()}")
    print(f"\nTypes :")
    print(df.dtypes)


def introduire_imperfections(df):
    """
    Introduit volontairement des problèmes réalistes dans les données.
    En vrai projet, cette étape n'existe pas — les données arrivent déjà sales !
    On le fait ici pour apprendre à les corriger.
    """
    print("\nIntroduction d'imperfections réalistes...")
    df = df.copy()

    # 1. Valeurs manquantes aléatoires (5% des salaires, 3% des villes)
    mask_salaire = np.random.random(len(df)) < 0.05
    df.loc[mask_salaire, "salaire_annuel"] = np.nan
    print(f"  → {mask_salaire.sum()} salaires supprimés")

    mask_ville = np.random.random(len(df)) < 0.03
    df.loc[mask_ville, "ville"] = np.nan
    print(f"  → {mask_ville.sum()} villes supprimées")

    # 2. Doublons (copier 2% des lignes)
    n_doublons = int(len(df) * 0.02)
    doublons = df.sample(n=n_doublons, random_state=42)
    df = pd.concat([df, doublons], ignore_index=True)
    print(f"  → {n_doublons} doublons ajoutés")

    # 3. Outliers (quelques salaires aberrants)
    indices_outliers = np.random.choice(df.index, size=10, replace=False)
    df.loc[indices_outliers[:5], "salaire_annuel"] = np.random.randint(500, 3000, size=5)
    df.loc[indices_outliers[5:], "salaire_annuel"] = np.random.randint(200000, 500000, size=5)
    print(f"  → 10 outliers de salaire ajoutés")

    return df


def nettoyer_donnees(df):
    """Pipeline de nettoyage complet."""
    print("\n--- NETTOYAGE EN COURS ---")
    df = df.copy()

    # ÉTAPE 1 : Supprimer les doublons
    avant = len(df)
    df = df.drop_duplicates()
    print(f"[1] Doublons supprimés : {avant - len(df)}")

    # ÉTAPE 2 : Traiter les valeurs manquantes
    # Salaires manquants → remplacer par la médiane du poste
    print("[2] Traitement des valeurs manquantes...")
    for poste in df["poste"].unique():
        mediane = df.loc[df["poste"] == poste, "salaire_annuel"].median()
        mask = (df["poste"] == poste) & (df["salaire_annuel"].isnull())
        df.loc[mask, "salaire_annuel"] = mediane
        if mask.sum() > 0:
            print(f"    → {poste} : {mask.sum()} salaires remplacés par médiane ({mediane:.0f}€)")

    # Villes manquantes → remplacer par "Non renseigné"
    df["ville"] = df["ville"].fillna("Non renseigné")
    print(f"    → Villes manquantes remplacées par 'Non renseigné'")

    # ÉTAPE 3 : Corriger les outliers
    print("[3] Correction des outliers...")
    q1 = df["salaire_annuel"].quantile(0.01)
    q99 = df["salaire_annuel"].quantile(0.99)
    avant_outliers = len(df)
    df = df[(df["salaire_annuel"] >= q1) & (df["salaire_annuel"] <= q99)]
    print(f"    → {avant_outliers - len(df)} outliers supprimés (seuils: {q1:.0f}€ - {q99:.0f}€)")

    # ÉTAPE 4 : Convertir les types
    print("[4] Conversion des types...")
    df["date_publication"] = pd.to_datetime(df["date_publication"])
    df["salaire_annuel"] = df["salaire_annuel"].astype(int)
    print(f"    → date_publication → datetime")
    print(f"    → salaire_annuel → int")

    # ÉTAPE 5 : Créer de nouvelles colonnes utiles (Feature Engineering basique)
    print("[5] Feature engineering...")
    df["mois_publication"] = df["date_publication"].dt.month
    df["trimestre"] = df["date_publication"].dt.quarter
    df["salaire_mensuel"] = (df["salaire_annuel"] / 12).astype(int)
    print(f"    → Colonnes ajoutées : mois_publication, trimestre, salaire_mensuel")

    # ÉTAPE 6 : Réinitialiser l'index
    df = df.reset_index(drop=True)

    return df


if __name__ == "__main__":
    # 1. Charger les données brutes
    df = load_data(RAW_PATH)
    diagnostic(df, "DONNÉES BRUTES")

    # 2. Introduire des imperfections (pour l'apprentissage)
    df_sale = introduire_imperfections(df)
    diagnostic(df_sale, "DONNÉES AVEC IMPERFECTIONS")

    # 3. Nettoyer
    df_clean = nettoyer_donnees(df_sale)
    diagnostic(df_clean, "DONNÉES NETTOYÉES")

    # 4. Sauvegarder
    df_clean.to_csv(CLEANED_PATH, index=False, encoding="utf-8")
    print(f"\n✅ Données nettoyées sauvegardées dans : {CLEANED_PATH}")
    print(f"   {df_clean.shape[0]} lignes x {df_clean.shape[1]} colonnes")