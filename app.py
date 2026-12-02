from flask import Flask, render_template, request
from catalogue import Catalogue
from strategie.affichage.affichagecompact import AffichageCompact
from strategie.affichage.affichagedetaille import AffichageDetaille
from strategie.tri.triparnom import TriParNom
from strategie.tri.triparpopularite import TriParPopularité
from strategie.tri.triparprix import TriParPrix

app = Flask(__name__)
catalogue = Catalogue("data/catalogue.json")


@app.route("/")
def index():
    tri = request.args.get("tri", "nom")
    affichage = request.args.get("affichage", "compact")

    strategies_tri = {
        "nom": TriParNom(),
        "prix": TriParPrix(),
        "popularite": TriParPopularité(),
    }
    strategies_affichage = {
        "compact": AffichageCompact(),
        "detaille": AffichageDetaille(),
    }
    strategie_tri = strategies_tri.get(tri, strategies_tri["nom"])
    strategie_affichage = strategies_affichage.get(
        affichage, strategies_affichage["compact"]
    )
    produits = catalogue.afficher_produits(strategie_tri, strategie_affichage)

    return render_template(
        "catalogue.html",
        produits=produits,
        tri_actif=tri,
        affichage_actif=affichage,
    )


@app.route("/produit/<int:id>")
def detail(id: int):
    produit = catalogue.obtenir(id)
    if produit is None:
        return "Produit introuvable", 404

    return render_template("produit.html", produit=produit)


if __name__ == "__main__":
    app.run(debug=True)
