class Produit:
    def __init__(self, id=None, reference=None, designation=None, prix_unitaire=0.0, stock=0, date_creation=None):
        self.id = id
        self.reference = reference
        self.designation = designation
        self.prix_unitaire = prix_unitaire
        self.stock = stock
        self.date_creation = date_creation

    def __str__(self):
        return f"Produit N°{self.id} [{self.reference}] : {self.designation} ({self.prix_unitaire} FCFA) - Stock: {self.stock}"
