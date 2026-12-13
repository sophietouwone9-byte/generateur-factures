import streamlit as st
import pandas as pd
import io
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import date

aujourdhui = date.today()

tva = 0.18
NOM_ENTREPRISE = "Ma Boutique"
ADRESSE = "Dakar, Sénégal"
TELEPHONE = "+221 77 123 45 67"

def creer_facture(df, client, numero):
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    largeur, hauteur = A4

    lignes_client = df[df["client"] == client]

    total_ht = (lignes_client["quantite"] * lignes_client["prix_unitaire"]).sum()
    montant_tva = total_ht * tva
    total_ttc = total_ht + montant_tva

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
    return buffer.getvalue()

st.set_page_config(page_title="Générateur de factures PDF")
st.title("Générateur de factures")
st.write("Bienvenue !")

fichier = st.file_uploader("Choisis ton fichier ventes.csv", type="csv")

if fichier is not None:
    df = pd.read_csv(fichier)

    colonnes_requises = ["client", "produit", "quantite", "prix_unitaire"]
    for colonne in colonnes_requises:
        if colonne not in df.columns:
            st.error(f"Erreur : la colonne '{colonne}' est absente du fichier.")
            st.stop()

    if (df["quantite"] <= 0).any():
        st.error("Erreur : une quantité est négative ou nulle.")
        st.stop()


    st.write("Aperçu des données :")
    st.dataframe(df)

    clients = df["client"].unique()
    st.write(f"Le nombre de clients est de {len(clients)}")

    for numero, client in enumerate(clients, start=1):
        pdf = creer_facture(df, client, numero)
        st.download_button(
            label=f"Télécharger la facture de {client}",
            data=pdf,
            file_name=f"facture_{client}.pdf",
            mime="application/pdf",
            key=f"telechargement_{client}",
        )
 