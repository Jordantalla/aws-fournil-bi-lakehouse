-- 1. Contrôle global : Nombre de ventes, CA total et panier moyen
SELECT 
    COUNT(*) AS nb_ventes,
    ROUND(SUM(montant), 2) AS ca_total,
    ROUND(AVG(montant), 2) AS panier_moyen
FROM fournil.ventes_silver;

-- 2. Classement des 10 magasins par chiffre d'affaires
SELECT 
    nom_magasin,
    region,
    ROUND(SUM(montant), 2) AS ca_magasin
FROM fournil.ventes_silver
GROUP BY nom_magasin, region
ORDER BY ca_magasin DESC;

-- 3. Top 5 des produits générateurs de CA
SELECT 
    nom_produit,
    ROUND(SUM(montant), 2) AS ca_produit
FROM fournil.ventes_silver
GROUP BY nom_produit
ORDER BY ca_produit DESC
LIMIT 5;

-- 4. Répartition en pourcentage par canal de vente
SELECT 
    canal,
    ROUND(SUM(montant), 2) AS ca_canal,
    ROUND(SUM(montant) * 100.0 / SUM(SUM(montant)) OVER (), 2) AS part_pourcent
FROM fournil.ventes_silver
GROUP BY canal
ORDER BY ca_canal DESC;