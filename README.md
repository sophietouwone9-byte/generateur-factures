# Générateur de factures PDF

Script Python qui génère automatiquement une facture PDF par client
à partir d'un fichier CSV de ventes.

## Aperçu

![Exemple de facture](apercu.png)

## Fonctionnalités

- Lecture des ventes depuis un fichier CSV
- Calcul du total HT, de la TVA (18 %) et du total TTC
- Une facture PDF par client, avec numéro et date automatiques
- Vérification des erreurs (fichier absent, colonne manquante, quantité invalide)

## Technologies

Python, pandas, reportlab

## Installation et utilisation

1. Installer les bibliothèques : `pip install -r requirements.txt`
2. Placer le fichier `ventes.csv` dans le même dossier que le script
3. Lancer : `python generer_factures.py`

Les factures sont créées dans le dossier `factures/`.

## Format du CSV

Colonnes obligatoires : `client`, `produit`, `quantite`, `prix_unitaire`

## Ce que j'ai appris

J'ai appris à installer et importer des bibliothèques, à lire un fichier CSV avec pandas et à générer des PDF avec reportlab. J'ai aussi appris à regrouper des données avec groupby, à écrire une fonction et une boucle pour créer une facture par client, puis à publier mon projet avec Git et GitHub.

## Pistes d'amélioration

- Numérotation permanente des factures
- Ajout d'un logo
- Envoi des factures par e-mail