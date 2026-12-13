from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import pandas as pd
from datetime import date
import os

aujourdhui = date.today()
os.makedirs("factures", exist_ok=True)

tva = 0.18
NOM_ENTREPRISE = "Ma Boutique"
ADRESSE = "Dakar, Sénégal"
TELEPHONE = "+221 77 123 45 67"

try:
    df = pd.read_csv("ventes.csv")
except FileNotFoundError:
    print("Erreur : le fichier ventes.csv est introuvable.")
    exit()

colonnes_requises = ["client", "produit", "quantite", "prix_unitaire"]
for colonne in colonnes_requises:
    if colonne not in df.columns:
        print(f"Erreur : la colonne '{colonne}' est absente du fichier.")
        exit()

if (df["quantite"] <= 0).any():
    print("Erreur : une quantité est négative ou nulle.")
    exit()

clients = df["client"].unique()

def creer_facture(client, numero):

    lignes_client = df[df["client"] == client]

    total_ht = (lignes_client["quantite"] * lignes_client["prix_unitaire"]).sum()
    montant_tva = total_ht * tva
    total_ttc = total_ht + montant_tva

    chemin = os.path.join("factures", f"facture_{client}.pdf")
    c = canvas.Canvas(chemin, pagesize=A4)
    largeur, hauteur = A4

    c.setFont("Helvetica-Bold", 12)
    c.drawRightString(545, hauteur - 50, NOM_ENTREPRISE)
    c.setFont("Helvetica", 10)
    c.drawRightString(545, hauteur - 65, ADRESSE)
    c.drawRightString(545, hauteur - 80, TELEPHONE)
    c.setFont("Helvetica", 12)

    c.setFont("Helvetica-Bold", 25)
    c.drawString(50, hauteur - 50, "FACTURE")

    c.setFont("Helvetica-Bold", 15)
    c.drawString(50, hauteur - 70, f"N° {aujourdhui.year}-{numero:03d}")

    c.setFont("Helvetica", 12)
    c.drawString(50, hauteur - 100, f"Client : {client}")

    c.setFont("Helvetica", 12)
    c.drawString(50, hauteur - 120, f"Date : {aujourdhui}")

    c.line(50, hauteur - 130, 545, hauteur - 130)

    c.drawString(50, hauteur - 150 , "Produit")
    c.drawString(250, hauteur - 150 , "Quantité")
    c.drawString(350, hauteur - 150 , "Prix unitaire")

    y = hauteur - 170
    for index, ligne in lignes_client.iterrows():
        c.drawString(50, y, ligne["produit"])
        c.drawString(250, y, str(ligne["quantite"]))
        c.drawString(350, y, str(ligne["prix_unitaire"]))
        y = y - 20

    y = y - 10
    c.line(50, y, 545, y)

    y = y - 25
    c.drawString(350, y, f"Total HT : {total_ht:.0f}")

    y = y - 20
    c.drawString(350, y, f"TVA : {montant_tva:.0f}")

    y = y - 20
    c.drawString(350, y, f"Total TTC : {total_ttc:.0f}")

    c.save()

for numero, client in enumerate(clients, start=1):
    creer_facture(client, numero)