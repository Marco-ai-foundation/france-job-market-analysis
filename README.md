# 📊 Analyse du Marché de l'Emploi Data & IA en France

> Analyse complète de 1 500 offres d'emploi dans le secteur Data/IA en France : 
> collecte, nettoyage, analyse exploratoire et visualisations professionnelles (Données fictives générées).

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Pandas](https://img.shields.io/badge/Pandas-2.0+-green)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

---

## 🎯 Objectif

Produire un rapport analytique du marché de l'emploi Data/IA en France pour 
répondre aux questions suivantes :

- **Quels profils** sont les plus recherchés ?
- **Où** se concentrent les opportunités ?
- **Quels salaires** peut-on attendre selon le poste et l'expérience ?
- **Quelles compétences** maximisent l'employabilité ?
- **Quelles conditions** de travail offre le marché (contrat, télétravail) ?

## 📈 Résultats clés

| Insight | Détail |
|---------|--------|
| Poste le plus demandé | Data Analyst (~31% des offres) |
| Salaire médian le plus élevé | MLOps Engineer (~65k€/an) |
| Ville dominante | Paris (45% des offres, +15% sur les salaires) |
| Compétence la plus transversale | Python (présent dans 6/7 postes) |
| Tendance télétravail | ~33% hybride, ~33% full remote |

## 🖼️ Visualisations

### Postes les plus demandés
![Postes demandés](reports/figures/01_postes_demandes.png)

### Distribution des salaires par poste
![Salaires](reports/figures/02_salaires_par_poste.png)

### Répartition géographique
![Villes](reports/figures/03_repartition_villes.png)

### Évolution temporelle du marché
![Évolution](reports/figures/04_evolution_temporelle.png)

### Compétences les plus demandées (heatmap)
![Compétences](reports/figures/05_heatmap_competences.png)

### Conditions de travail
![Contrats](reports/figures/06_contrats_teletravail.png)

## 🛠️ Stack technique

- **Langage** : Python 3.12
- **Data** : Pandas, NumPy
- **Visualisation** : Matplotlib, Seaborn
- **Environnement** : PyCharm, Anaconda

## 📁 Structure du projet
```
france-job-market-analysis/
├── README.md
├── requirements.txt
├── data/
│   ├── raw/                  # Données brutes (non versionnées)
│   └── cleaned/              # Données nettoyées
├── src/
│   ├── collect.py            # Génération / collecte des données
│   ├── clean.py              # Pipeline de nettoyage
│   └── visualize.py          # Visualisations professionnelles
├── reports/
│   └── figures/              # Graphiques exportés (PNG, 300dpi)
└── notebooks/
    └── 01_exploration.ipynb  # (optionnel) EDA interactive
```

## 🔄 Pipeline de données
```
Collecte (collect.py) → Nettoyage (clean.py) → Visualisation (visualize.py)
     ↓                       ↓                         ↓
  data/raw/             data/cleaned/           reports/figures/
```

## 🚀 Installation & Utilisation
```bash
git clone https://github.com/Marco-ai-foundation/france-job-market-analysis.git
cd france-job-market-analysis
pip install -r requirements.txt

# Exécuter le pipeline complet
python src/collect.py      # Génère les données
python src/clean.py        # Nettoie les données
python src/visualize.py    # Génère les graphiques
```

## 📚 Ce que j'ai appris

- Construction d'un **pipeline de données** de bout en bout
- **Nettoyage de données** : gestion des NaN (imputation par médiane groupée), 
  doublons, outliers (méthode des quantiles)
- **Feature engineering** basique : extraction de colonnes temporelles
- **Data storytelling** : créer des visualisations orientées décision
- **Bonnes pratiques** : structure de projet, séparation raw/cleaned, 
  reproductibilité, documentation

## 🔮 Améliorations possibles

- [ ] Collecte via l'API Pôle Emploi / France Travail
- [ ] Dashboard interactif avec Power BI ou Streamlit
- [ ] Analyse NLP des descriptions de poste
- [ ] Modèle prédictif de salaire (Machine Learning)

## 👤 Auteur

**Marco** — Étudiant en ingénierie informatique (ESIEA), Future spécialisation IA & Data Science.
En recherche d'alternance Data Analyst / Data Scientist.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue)](https://www.linkedin.com/in/marc-olivier-rhamdi-emaleu-kakanou-44a954301/)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black)](https://github.com/Marco-ai-foundation)