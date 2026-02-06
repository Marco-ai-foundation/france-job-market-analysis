"""
visualize.py - Génération de visualisations professionnelles
pour l'analyse du marché de l'emploi Data/IA en France.
Chaque graphique répond à une question business précise.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import os

# === CONFIGURATION ===
PROJECT_ROOT = r"C:\Projets\PYTHON\france-job-market-analysis"
CLEANED_PATH = os.path.join(PROJECT_ROOT, "data", "cleaned", "offres_emploi_clean.csv")
FIGURES_PATH = os.path.join(PROJECT_ROOT, "reports", "figures")

# Créer le dossier figures
os.makedirs(FIGURES_PATH, exist_ok=True)

# Style global — un seul endroit pour tout configurer
sns.set_theme(style="whitegrid")
plt.rcParams.update({
    "figure.figsize": (12, 7),
    "font.size": 12,
    "axes.titlesize": 16,
    "axes.titleweight": "bold",
})

# Palette de couleurs cohérente (professionnelle)
PALETTE = sns.color_palette("Blues_d", 10)
COULEUR_PRINCIPALE = "#2563EB"
COULEUR_ACCENT = "#F59E0B"


def charger_donnees():
    """Charge les données nettoyées."""
    df = pd.read_csv(CLEANED_PATH, parse_dates=["date_publication"])
    print(f"Données chargées : {len(df)} offres")
    return df


def sauvegarder(fig, nom_fichier):
    """Sauvegarde un graphique en haute résolution."""
    chemin = os.path.join(FIGURES_PATH, nom_fichier)
    fig.savefig(chemin, dpi=300, bbox_inches="tight", facecolor="white")
    print(f"  ✅ Sauvegardé : {chemin}")
    plt.close(fig)


# ===================================================================
# GRAPHIQUE 1 : Quels profils Data/IA sont les plus demandés ?
# ===================================================================
def graph_postes_demandes(df):
    """Bar chart horizontal — nombre d'offres par poste."""
    print("\n[1/6] Postes les plus demandés...")

    # Compter et trier
    postes_count = df["poste"].value_counts().sort_values(ascending=True)

    fig, ax = plt.subplots(figsize=(12, 7))

    bars = ax.barh(
        postes_count.index,
        postes_count.values,
        color=COULEUR_PRINCIPALE,
        edgecolor="white",
        height=0.6,
    )

    # Ajouter les valeurs sur chaque barre
    for bar, value in zip(bars, postes_count.values):
        ax.text(
            bar.get_width() + 5,
            bar.get_y() + bar.get_height() / 2,
            f"{value} offres ({value/len(df)*100:.1f}%)",
            va="center",
            fontsize=11,
            fontweight="bold",
        )

    ax.set_title("Marché de l'emploi Data/IA en France\nQuels profils sont les plus recherchés ?")
    ax.set_xlabel("Nombre d'offres")
    ax.set_ylabel("")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    sauvegarder(fig, "01_postes_demandes.png")


# ===================================================================
# GRAPHIQUE 2 : Comment se distribuent les salaires par poste ?
# ===================================================================
def graph_salaires_par_poste(df):
    """Boxplot — distribution des salaires par poste."""
    print("[2/6] Distribution des salaires...")

    # Trier les postes par salaire médian
    ordre = df.groupby("poste")["salaire_annuel"].median().sort_values(ascending=False).index

    fig, ax = plt.subplots(figsize=(14, 7))

    sns.boxplot(
        data=df,
        x="salaire_annuel",
        y="poste",
        order=ordre,
        palette="Blues",
        ax=ax,
    )

    # Ajouter les médianes en texte
    for i, poste in enumerate(ordre):
        mediane = df[df["poste"] == poste]["salaire_annuel"].median()
        ax.text(mediane, i, f" {mediane/1000:.0f}k€", va="center", fontweight="bold", fontsize=10)

    ax.set_title("Salaires annuels bruts par poste Data/IA\nDistribution et médiane")
    ax.set_xlabel("Salaire annuel brut (€)")
    ax.set_ylabel("")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    sauvegarder(fig, "02_salaires_par_poste.png")


# ===================================================================
# GRAPHIQUE 3 : Où sont les offres en France ?
# ===================================================================
def graph_repartition_villes(df):
    """Bar chart — répartition géographique des offres."""
    print("[3/6] Répartition géographique...")

    villes_count = df[df["ville"] != "Non renseigné"]["ville"].value_counts().head(10)

    fig, ax = plt.subplots(figsize=(12, 7))

    colors = [COULEUR_ACCENT if v == "Paris" else COULEUR_PRINCIPALE for v in villes_count.index]

    bars = ax.bar(villes_count.index, villes_count.values, color=colors, edgecolor="white")

    for bar, value in zip(bars, villes_count.values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 5,
            str(value),
            ha="center",
            fontweight="bold",
            fontsize=11,
        )

    ax.set_title("Répartition géographique des offres Data/IA\nParis domine largement le marché")
    ax.set_xlabel("")
    ax.set_ylabel("Nombre d'offres")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.xticks(rotation=45)

    sauvegarder(fig, "03_repartition_villes.png")


# ===================================================================
# GRAPHIQUE 4 : Le marché accélère-t-il ?
# ===================================================================
def graph_evolution_temporelle(df):
    """Line chart — évolution mensuelle des offres publiées."""
    print("[4/6] Évolution temporelle...")

    # Grouper par mois
    df_mensuel = df.groupby(df["date_publication"].dt.to_period("M")).size()
    df_mensuel.index = df_mensuel.index.to_timestamp()

    fig, ax = plt.subplots(figsize=(14, 7))

    ax.plot(
        df_mensuel.index,
        df_mensuel.values,
        color=COULEUR_PRINCIPALE,
        linewidth=2.5,
        marker="o",
        markersize=6,
    )
    ax.fill_between(df_mensuel.index, df_mensuel.values, alpha=0.15, color=COULEUR_PRINCIPALE)

    # Moyenne
    moyenne = df_mensuel.values.mean()
    ax.axhline(y=moyenne, color=COULEUR_ACCENT, linestyle="--", linewidth=1.5, label=f"Moyenne : {moyenne:.0f} offres/mois")
    ax.legend(fontsize=12)

    ax.set_title("Évolution mensuelle des publications d'offres Data/IA")
    ax.set_xlabel("Mois")
    ax.set_ylabel("Nombre d'offres publiées")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    sauvegarder(fig, "04_evolution_temporelle.png")


# ===================================================================
# GRAPHIQUE 5 : Quelles compétences investir ?
# ===================================================================
def graph_competences(df):
    """Heatmap — fréquence des compétences demandées par poste."""
    print("[5/6] Analyse des compétences...")

    # Éclater les compétences (chaque offre a plusieurs compétences séparées par des virgules)
    records = []
    for _, row in df.iterrows():
        for comp in row["competences"].split(", "):
            records.append({"poste": row["poste"], "competence": comp.strip()})

    df_comp = pd.DataFrame(records)

    # Créer une table croisée : poste x compétence → nombre d'occurrences
    pivot = df_comp.groupby(["poste", "competence"]).size().unstack(fill_value=0)

    # Normaliser par poste (pourcentage)
    pivot_pct = pivot.div(pivot.sum(axis=1), axis=0) * 100

    fig, ax = plt.subplots(figsize=(16, 8))

    sns.heatmap(
        pivot_pct,
        annot=True,
        fmt=".0f",
        cmap="Blues",
        linewidths=0.5,
        ax=ax,
        cbar_kws={"label": "% des offres du poste"},
    )

    ax.set_title("Compétences les plus demandées par poste\n(% des offres mentionnant chaque compétence)")
    ax.set_xlabel("Compétence")
    ax.set_ylabel("Poste")
    plt.xticks(rotation=45, ha="right")
    plt.yticks(rotation=0)

    sauvegarder(fig, "05_heatmap_competences.png")


# ===================================================================
# GRAPHIQUE 6 : Contrats et télétravail
# ===================================================================
def graph_contrats_teletravail(df):
    """Double pie chart — répartition contrats et politique télétravail."""
    print("[6/6] Contrats et télétravail...")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))

    # Pie chart 1 : Types de contrat
    contrats = df["contrat"].value_counts()
    colors1 = sns.color_palette("Blues", len(contrats))
    ax1.pie(
        contrats.values,
        labels=contrats.index,
        autopct="%1.1f%%",
        colors=colors1,
        startangle=90,
        textprops={"fontsize": 12},
    )
    ax1.set_title("Répartition par type de contrat", fontsize=14, fontweight="bold")

    # Pie chart 2 : Télétravail
    teletravail = df["teletravail"].value_counts()
    colors2 = [COULEUR_PRINCIPALE, COULEUR_ACCENT, "#10B981"]
    ax2.pie(
        teletravail.values,
        labels=teletravail.index,
        autopct="%1.1f%%",
        colors=colors2,
        startangle=90,
        textprops={"fontsize": 12},
    )
    ax2.set_title("Politique de télétravail", fontsize=14, fontweight="bold")

    fig.suptitle("Conditions de travail sur le marché Data/IA", fontsize=16, fontweight="bold", y=1.02)

    sauvegarder(fig, "06_contrats_teletravail.png")


# ===================================================================
# EXÉCUTION PRINCIPALE
# ===================================================================
if __name__ == "__main__":
    print("=" * 60)
    print("GÉNÉRATION DES VISUALISATIONS PROFESSIONNELLES")
    print("=" * 60)

    df = charger_donnees()

    graph_postes_demandes(df)
    graph_salaires_par_poste(df)
    graph_repartition_villes(df)
    graph_evolution_temporelle(df)
    graph_competences(df)
    graph_contrats_teletravail(df)

    print(f"\n{'='*60}")
    print(f"✅ 6 graphiques générés dans : {FIGURES_PATH}")
    print(f"{'='*60}")