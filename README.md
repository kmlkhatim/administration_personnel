# Administration du personnel — Tableau de bord KPI

Projet de pilotage et d'analyse des indicateurs clés de l'administration du personnel (**Effectifs, Temps de travail, Paie & coûts, Sanctions, Processus & conformité**), combinant **Excel / Power Query**, **Python** et un **tableau de bord HTML interactif (Chart.js)** sur un jeu de données d'exemple (`janv.–oct. 2026`).

---

## Aperçu du tableau de bord

### 1. Effectifs
![Effectifs](https://github.com/kmlkhatim/administration_personnel/blob/main/captures/effectifs.png)

### 2. Temps de travail
![Temps de travail](https://github.com/kmlkhatim/administration_personnel/blob/main/captures/temps_travail.png)

### 3. Paie & coûts
![Paie & coûts](https://github.com/kmlkhatim/administration_personnel/blob/main/captures/paie_cout.png)

### 4. Sanctions
![Sanctions](https://github.com/kmlkhatim/administration_personnel/blob/main/captures/Sanctions.png)

### 5. Processus & conformité
![Processus & conformité](https://github.com/kmlkhatim/administration_personnel/blob/main/captures/Processus_conformite%CC%81.png)

---

## Architecture du dépôt

* `sources_excel/` : fichiers Excel sources (`effectifs.xlsx`, `absences.xlsx`, `paie.xlsx`, `sanctions.xlsx`, `processus.xlsx`, `conformite.xlsx`, `support_demandes.xlsx`).
* `power_query/` : scripts Power Query (`.pq`) numérotés (`00` à `08`) pour l'extraction, la transformation et le calcul des KPI mensuels (absentéisme, turnover, etc.).
* `python/` : scripts de génération de données (`01_generer_donnees.py`), de compilation (`02_construire_dashboard.py`) et gabarit HTML (`template_dashboard.html`).
* `sortie/` : livrables générés (`kpi.json` et `dashboard.html`).
* `captures/` : captures d'écran des cinq onglets du tableau de bord.
* `LISEZ_MOI.txt` : notes d'origine sur le dossier.

---

## Exécution locale

1. Placez-vous à la racine du projet dans votre terminal.
2. Régénérez les données d'exemple si nécessaire :
   ```bash
   python3 python/01_generer_donnees.py
