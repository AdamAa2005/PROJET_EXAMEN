class Commande:
    def __init__(self, id=None, numero=None, date_commande=None, fournisseur_id=None, montant_total=0.0, statut='EN_ATTENTE', date_creation=None):
        self.id = id
        self.numero = numero
        self.date_commande = date_commande
        self.fournisseur_id = fournisseur_id
        self.montant_total = montant_total
        self.statut = statut
        self.date_creation = date_creation

    def __str__(self):
        return f"Commande N°{self.id} [{self.numero}] - Total: {self.montant_total} FCFA [{self.statut}]"