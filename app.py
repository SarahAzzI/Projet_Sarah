import plotly.express as px
import pandas as pd

données = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')

figure = px.pie(données, values='qte', names='region', title='quantité vendue par région')

figure.write_html('ventes-par-region.html')

print('ventes-par-région.html généré avec succès !')

figure_deux = px.bar(données, y='qte', x='produit', title='Vente par produit')

figure_deux.write_html('des_ventes_des_produits.html')

données["vente_par_produit"] = données["qte"] * données["prix"]

données=données[["produit", "vente_par_produit"]].groupby("produit", as_index=False).sum()

figure_trois = px.bar(données, y='vente_par_produit', x='produit', title='chriffre d\'affaire par produit')

figure_trois.write_html('chriffre d\'affaire par produit.html')




