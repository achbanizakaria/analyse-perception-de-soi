# Perception de soi chez 40 répondants

Projet d’analyse de données du cycle ingénieur à l’ENSAM Casablanca. À partir de 17 questions sur la perception de soi, l’étude cherchera quelles dimensions regroupent les réponses, comment les scores varient selon le sexe et la situation matrimoniale, et quels profils apparaissent lorsque les dimensions sont étudiées ensemble.

## État du projet

La phase 1 prépare l’environnement Python, les sources et les dossiers de travail. Les analyses, les notebooks et leurs résultats seront ajoutés aux phases correspondantes. L’étape suivante portera sur la lecture des deux feuilles Excel et les contrôles du schéma.

## Organisation

| Chemin | Rôle |
|---|---|
| `data/raw/DataSet1.xlsx` | Copie du classeur fourni. La feuille `Donnees_Originales` contient un identifiant, cinq variables sociodémographiques et 17 questions. La feuille `tout` documente les codes. |
| `docs/subject.docx` | Sujet du professeur et consignes d’interprétation. |
| `config/` | Chemins relatifs à la racine, seuils statistiques, décisions de recodage et dimensions validées. |
| `src/` | Fonctions réutilisables de chargement, de préparation et d’analyse. |
| `notebooks/` | Six notebooks prévus pour présenter la préparation, la description, l’ACP, les tests, l’AFC et l’ACM. |
| `data/processed/` | Exports intermédiaires identifiés par le numéro du répondant. |
| `results/` | Tableaux et figures par famille d’analyse. |
| `tests/` | Tests des fonctions et de l’enchaînement des étapes. |

## Environnement Python sous Windows

Depuis la racine du projet, utiliser PowerShell avec Python 3.13. Le chemin explicite vers l’interpréteur permet d’utiliser le même environnement pour les installations et les notebooks.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m notebook
```

La pile comprend Pandas et Openpyxl pour Excel, NumPy et SciPy pour les calculs, scikit-learn et Factor Analyzer pour l’ACP et Varimax, Prince pour les correspondances, Matplotlib et Seaborn pour les graphiques. Jupyter Notebook présente les résultats et Pytest vérifie les fonctions.

## Déroulement prévu

1. Charger les réponses et le dictionnaire, vérifier les types, les codes et les identifiants, puis documenter les inversions proposées.
2. Après validation du recodage, préparer les distributions et les corrélations. Examiner la cohérence interne lorsque la composition théorique d’un groupe est connue.
3. Standardiser les 17 items, examiner le KMO, choisir les composantes et comparer les charges avant et après Varimax. Documenter les charges croisées et valider la composition et l’orientation des dimensions.
4. Comparer par sexe les scores factoriels des deux premières composantes interprétables, avec le test de Welch et le d de Cohen.
5. Calculer, pour chaque dimension validée, la moyenne des réponses recodées, arrondir à deux décimales et attribuer le niveau faible, moyen ou élevé.
6. Croiser le niveau de la dimension 2 avec le sexe, puis avec la situation matrimoniale dans deux AFC. Pour l’ACM, utiliser les niveaux des dimensions 1 et 2 comme variables actives et projeter les deux variables sociodémographiques à titre supplémentaire.

La taille de l’échantillon et la présence de seulement trois personnes divorcées devront être prises en compte lors de l’interprétation des dimensions et des tableaux croisés.
