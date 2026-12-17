# Analyse de la perception de soi

Projet académique du cycle ingénieur à l’ENSAM Casablanca. L’étude porte sur les réponses de 40 personnes à 17 questions sur la perception de soi. Elle cherche à dégager des dimensions à partir des réponses, à les étudier en lien avec le sexe et la situation matrimoniale, et à décrire les profils présents dans l’échantillon.

## Installer et ouvrir le projet

Dans PowerShell, depuis le dossier contenant ce README, utiliser Python 3.13. Les versions des bibliothèques correspondent à l’environnement vérifié sous Windows avec Python 3.13.7. La première commande est nécessaire si le dossier `.venv` n’existe pas encore.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Dans VS Code, ouvrir le dossier du projet avec les extensions Python et Jupyter. Ouvrir les quatre notebooks dans l’ordre ci-dessous. Pour chacun, sélectionner le noyau Python de `.venv` et cliquer sur **Run All**. Attendre la fin du notebook avant de lancer le suivant. Les sorties enregistrées permettent de consulter les figures et leurs interprétations dès l’ouverture.

## Arborescence

- `data/` contient le classeur original et les deux CSV intermédiaires.
- `notebooks/` contient les quatre notebooks numérotés.
- `results/figures/` et `results/tables/` contiennent les fichiers produits.
- `requirements.txt` fixe les dépendances.

## Retrouver les 29 consignes

| Ordre et notebook | Consignes et contenu |
|---|---|
| [01 · Préparation et descriptive](notebooks/01_Preparation_Descriptive.ipynb) | Q1 recodage. Q2 distributions. Q3 corrélations et diagnostic des questions peu informatives. Q4 cohérence interne sous réserve de groupes théoriques connus. |
| [02 · ACP](notebooks/02_ACP.ipynb) | Q5 standardisation. Q6 corrélations et KMO. Q7 valeurs propres. Q8 choix des axes. Q9 charges initiales. Q10 Varimax. Q11 comparaison des charges. Q12 groupes au seuil de 0,40. Q13 charges croisées. Q14 contributions et cos². Q15 cercle et carte des individus sur F1–F2, avec un plan de charges tournées R1–R3. Q16 dimensions retenues. Q17 test de Welch, d de Cohen et boxplots. La sensibilité au retrait de JDP et la cohérence interne sont des compléments exploratoires. La dernière partie calcule les scores moyens et les niveaux. |
| [03 · AFC](notebooks/03_AFC.ipynb) | Q18 effectifs observés et attendus. Q19 écarts à l’indépendance. Q20 profils et masses. Q21 valeurs propres, inerties et cartes. Q22 coordonnées, contributions et cos². Q23 interprétation des deux croisements. |
| [04 · ACM](notebooks/04_ACM.ipynb) | Q24 tableau disjonctif. Q25 tableau de Burt. Q26 ACM et courbe des valeurs propres. Q27 choix des axes. Q28 cartes et projection des modalités supplémentaires. Q29 nom des axes, profils et conclusion générale. |

## Fichiers et résultats

- [data/](data/) contient le classeur original, le CSV recodé produit par le notebook 01 et le CSV des niveaux produit par le notebook 02. Les deux CSV conservent le numéro du répondant `N`.
- [results/tables/](results/tables/) contient les tableaux CSV, les données standardisées, les scores et les moyennes. Les notebooks 03 et 04 utilisent aussi les libellés de `descriptive_demographic_frequencies.csv`.
- [results/figures/](results/figures/) contient les graphiques PNG. Les préfixes `descriptive_`, `acp_`, `welch_`, `afc_sexe_`, `afc_situation_` et `acm_` indiquent leur analyse. La courbe des valeurs propres de l’ACP s’appelle par exemple `acp_spectrum.png`.

## Repères pour l’interprétation

Les inversions validées concernent JSA, JSM, ASI et JDP. Les distributions décrivent les réponses originales. Les corrélations et l’ACP utilisent les réponses recodées. La Q4 s’applique lorsque les groupes théoriques sont connus. Le classeur décrit les questions une à une, et aucun groupe théorique n’y est défini.

L’ACP retient six axes (67,81 % de la variance) et le KMO global vaut 0,346. Les deux dimensions interprétées sont le bien-être physique perçu et l’attention à l’apparence. Les comparaisons de Welch utilisent les scores factoriels de R1 et R3. Les AFC et l’ACM utilisent les catégories issues des moyennes des réponses recodées. Les faibles effectifs attendus des deux AFC motivent la simulation à marges fixes. Les tests AFC donnent p ≈ 0,548 et p = 1,000. Le premier plan de l’ACM représente 59,48 % de l’inertie et huit combinaisons sont observées, dont trois de huit personnes chacune. Ces constats restent exploratoires pour cet échantillon de 40 personnes.

Le retrait exploratoire de JDP porte le KMO à 0,417. Les items interprétés sur R1 et R3 se retrouvent dans cette variante. L’analyse principale reste fondée sur les 17 questions. Les alphas valent 0,734 pour le bien-être physique et 0,617 pour l’attention à l’apparence. La corrélation de Pearson entre JAL et JAP vaut 0,450. Ces coefficients sont estimés sur les mêmes 40 personnes que l’ACP. Les compléments sont consultables dans le [notebook ACP](notebooks/02_ACP.ipynb), le [tableau de sensibilité](results/tables/acp_sensibilite_jdp.csv) et le [tableau de cohérence interne](results/tables/acp_coherence_interne.csv).
