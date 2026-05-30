class Ligne_Commande:
    def __init__(self, id=None, commande_id=None, produit_id=None, quantite=0, prix_unitaire=0.0):
        self.id = id
        self.commande_id = commande_id
        self.produit_id = produit_id
        self.quantite = quantite
        self.prix_unitaire = prix_unitaire

    def __str__(self):
        return f"Ligne N°{self.id} : Commande {self.commande_id} -> Produit {self.produit_id} (Qté: {self.quantite})"