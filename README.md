# Fournil & Co — Architecture Data Lakehouse & BI sur AWS

Pipeline analytique de bout en bout conçu sur **AWS** pour piloter les ventes 2025 d'un réseau de 10 boulangeries en France (**44 753 transactions**).

## Chiffres Clés (Dashboard QuickSight `Ventes 2025`)
* **Chiffre d'affaires total :** `271 565,20 €`
* **Panier moyen :** `6,07 €`
* **Top Magasin :** Fournil Bastille (`41 342,60 €`) | **Nouveau magasin (Rennes) :** Fournil Thabor (`12 459,90 €`)
* **Top Produit :** Formule déjeuner (`19 882,60 €`)
* **Canaux :** Sur place (`69,25 %`), Click & collect (`20,87 %`), Livraison (`9,88 %`)

## Architecture & Gouvernance Cloud
* **Amazon S3 (`eu-north-1`) :** Architecture Medallion cloisonnée (`brut/` CSV, `silver/` Apache Parquet partitionné par `mois`, `resultats-athena/`).
* **AWS Glue :** Crawler d'inférence de schéma (`fournil`) et Job ETL PySpark de jointure et nettoyage.
* **Amazon Athena :** Requêtage SQL serverless sur `fournil.ventes_silver`.
* **Amazon QuickSight (SPICE) :** Dashboard interactif avec filtres globaux (`mois`, `region`).
* **Sécurité & FinOps :** Adaptation aux restrictions de régions imposées par une SCP AWS Organizations, moindre privilège IAM, anonymisation RGPD et coût total inférieur à 1 €.