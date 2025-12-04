# 📊 Data Preprocessing Tool

<div align="center">

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![PySide6](https://img.shields.io/badge/PySide6-6.7.0+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

Une application desktop moderne de preprocessing de données avec interface graphique intuitive.

</div>

---

## ✨ Fonctionnalités

### 📥 Import de Données
- Support des fichiers **CSV** et **Excel** (xlsx, xls)
- Visualisation interactive des données dans un tableau
- Contrôle du nombre de lignes affichées via SpinBox
- Redimensionnement automatique des colonnes et lignes

### 🔍 Data Understanding
- **Shape** : Dimensions du dataset (nombre de lignes et colonnes)
- **Data Types** : Types de données de chaque colonne
- **Statistics** : Statistiques descriptives complètes (describe)
- **Missing Values** : Détection et comptage des valeurs manquantes par colonne

### 🧪 Analyse Exploratoire (EDA)
Tests statistiques disponibles :
- ✅ **Skewness Test** - Test d'asymétrie de la distribution
- ✅ **Kurtosis Test** - Test d'aplatissement de la distribution
- ✅ **Normality Test** - Test de normalité (D'Agostino-Pearson)
- ✅ **Kolmogorov-Smirnov Test** - Test de conformité à une distribution
- ✅ **Pearson Correlation** - Corrélation linéaire entre deux colonnes
- ✅ **Spearman Correlation** - Corrélation de rang entre deux colonnes
- ✅ **ANOVA Test** - Analyse de variance entre deux colonnes

### 🧹 Data Cleaning

**Gestion des valeurs manquantes** :
- **Drop Method** : Supprime les lignes contenant des valeurs manquantes
- **Fill Mean** : Remplace par la moyenne de la colonne
- **Fill Median** : Remplace par la médiane de la colonne
- **Fill Mode** : Remplace par le mode (valeur la plus fréquente)

**Détection et suppression des outliers** :
- **Z-Score Method** : Détection par écart-type (seuil : 3σ, threshold configurable)
- **IQR Method** : Détection par intervalle interquartile (Q1 - 1.5×IQR, Q3 + 1.5×IQR)

### 🔄 Data Transformation

**Transformations numériques** :
- **Min-Max Normalization** : Mise à l'échelle entre 0 et 1
- **Z-score Standardization** : Standardisation (moyenne=0, écart-type=1)
- **Discretization** : Découpage en bins (10 bins par défaut, stratégie uniforme)
- **Robust Scaling** : Mise à l'échelle robuste aux outliers

**Encodage catégoriel** :
- **Binary Encoding** : Encodage binaire des variables catégorielles
- **Label Encoding** : Conversion en entiers (0, 1, 2, ...)
- **One-Hot Encoding** : Création de variables binaires (drop first column)
- **Ordinal Encoding** : Encodage ordinal des catégories

### 💾 Export
- Sauvegarde au format **CSV** ou **Excel** (xlsx, xls)
- Conservation de toutes les transformations appliquées
- Dialogue de sauvegarde intégré

---

## 🚀 Installation

### Prérequis
- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)

### Étapes

1. **Cloner le repository**
```bash
git clone https://github.com/sanber03/GUI-Data-Preprocessing.git
cd GUI-Data-Preprocessing
```

2. **Créer un environnement virtuel** (recommandé)
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

---

## 💻 Utilisation

### Lancement de l'application
```bash
python main.py
```

### Guide rapide

1. **Importer des données**
   - Cliquez sur le bouton "Add Data" dans la barre latérale
   - Sélectionnez votre fichier CSV ou Excel
   - Utilisez le SpinBox pour ajuster le nombre de lignes à afficher (0 = toutes les lignes)
   - Cliquez sur "Display" pour visualiser les données

2. **Explorer vos données**
   - Allez dans la section "Data Understanding"
   - Utilisez le menu déroulant pour choisir :
     - Shape (dimensions du dataset)
     - Data Types (types des colonnes)
     - Statistics (statistiques descriptives)
     - Missing Values (valeurs manquantes)

3. **Effectuer des tests statistiques (EDA)**
   - Allez dans la section "EDA"
   - Sélectionnez un test dans le menu déroulant
   - Choisissez la/les colonne(s) concernée(s)
   - Cliquez sur "Execute Test" pour voir les résultats

4. **Nettoyer les données**
   - Allez dans la section "Data Cleaning"
   - Sélectionnez une méthode pour les valeurs manquantes
   - Sélectionnez une méthode pour les outliers
   - Cliquez sur "Apply" pour appliquer les transformations
   - Les données sont automatiquement mises à jour

5. **Transformer les données**
   - Allez dans la section "Data Transformation"
   - Choisissez une transformation numérique ou catégorielle
   - La transformation s'applique automatiquement à la sélection
   - Cliquez sur "Update Table" pour visualiser les changements

6. **Sauvegarder**
   - Cliquez sur l'icône "Save" dans la barre supérieure
   - Choisissez le format (CSV ou Excel)
   - Sélectionnez l'emplacement de sauvegarde

---

## 🏗️ Structure du Projet

```
GUI_Data_Preprocessing/
│
├── main.py                          # Point d'entrée de l'application
├── design.py                        # Logique métier et contrôleurs (classe MySideBar)
├── ui_design_1.py                   # Interface générée par Qt Designer
├── design.ui                        # Fichier Qt Designer (interface brute)
├── Utils.py                         # Fonctions utilitaires (stats, transformations)
├── Resources_rc.py                  # Ressources Qt compilées (images, icônes)
├── Resources.qrc                    # Fichier de ressources Qt source
│
├── requirements.txt                 # Dépendances Python (à créer)
├── README.md                        # Documentation (ce fichier)
├── .gitignore                       # Fichiers à ignorer par Git
│
├── main.spec                        # Spécification PyInstaller (pour build)
├── historique_ventes_voitures.csv   # Dataset d'exemple
│
├── build/                           # Dossier de compilation PyInstaller
├── __pycache__/                     # Cache Python
│
└── Image/                           # Icônes et images de l'interface
    ├── dashboard.png
    ├── dashboard_white.png
    ├── data-cleaning.png
    ├── data-cleaning_White.png
    ├── eda.png
    ├── eda_White.png
    ├── data_Transformation.png
    ├── data_Transformation_White.png
    ├── add.png
    ├── save-64.png
    └── ... (autres icônes)
```

---

## 🛠️ Technologies Utilisées

| Technologie | Version | Utilisation |
|------------|---------|-------------|
| **PySide6** | 6.7.0+ | Framework GUI (Qt for Python) |
| **Pandas** | - | Manipulation et analyse de données |
| **NumPy** | - | Calculs numériques et tableaux |
| **Scipy** | - | Tests statistiques avancés (skewness, kurtosis, normaltest, kstest, f_oneway, etc.) |
| **Scikit-learn** | - | Transformations ML (StandardScaler, MinMaxScaler, RobustScaler, KBinsDiscretizer, PCA, SelectKBest, etc.) |
| **Matplotlib** | - | Visualisations de données (backend Qt5) |
| **Seaborn** | - | Visualisations statistiques avancées |
| **Category Encoders** | - | Encodage de variables catégorielles (BinaryEncoder) |

---

## 📸 Screenshots

### Interface Principale - Import de Données
![Import et visualisation des données](image-1.png)

### Data Understanding - Statistiques Descriptives
![Analyse statistique du dataset](image-2.png)

### EDA - Tests Statistiques
![Tests d'exploration de données](image-3.png)

### Data Cleaning - Nettoyage des Données
![Gestion des valeurs manquantes et outliers](image-4.png)

### Data Transformation - Transformations
![Transformations numériques et catégorielles](image-5.png)