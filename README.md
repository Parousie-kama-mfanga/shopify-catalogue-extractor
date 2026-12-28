# Scraper Shopify (API JSON)

Script Python permettant d'extraire les produits, variantes (tailles), prix et stocks d'une boutique Shopify via l'endpoint `/products.json`.

Exemple configuré sur le site Allbirds, mais adaptable à la majorité des boutiques Shopify en modifiant simplement l'URL.

## Ce que fait le script
- Récupère les données JSON via `curl_cffi` (en simulant une requête navigateur standard pour éviter les erreurs 429).
- Extrait chaque variante (taille, prix exact, ancien prix, disponibilité) et reconstruit le lien du produit.
- Calcule automatiquement le pourcentage de réduction si l'article est en promotion.
- Vérifie les doublons et les valeurs manquantes via le module `Extraction_web` avant l'export.
- Exporte les données propres en CSV (compatible Excel) et en JSON.

## Note sur les données
- `ANCIEN PRIX` reste à `None` quand le produit n'est pas en promotion.
- `TYPE DE PRODUITS` affiche `Non categoriser` lorsque le champ est vide sur le site d'origine.

## Utilisation

Installer la dépendance :
```bash
pip install curl_cffi
```

Lancer le script :
```bash
python site_shopify.py
```