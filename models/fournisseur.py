class Fournisseur:
    def __init__(self, id=None, code=None, raison_sociale=None, email=None, telephone=None, adresse=None, date_creation=None):
        self.id = id
        self.code = code
        self.raison_sociale = raison_sociale
        self.email = email
        self.telephone = telephone
        self.adresse = adresse
        self.date_creation = date_creation

    def __str__(self):
        return f"Fournisseur N°{self.id} [{self.code}] : {self.raison_sociale}"
