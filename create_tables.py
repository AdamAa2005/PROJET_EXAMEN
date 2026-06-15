from database.config import TYPE_BD
from database.connexion import DatabaseConnection


def create_tables():
    db = DatabaseConnection()

    if not db.connect():
        print("Connexion échouée")
        return False

    try:
        # ===================== TABLE FOURNISSEUR =====================
        sql_fournisseur = """
        CREATE TABLE IF NOT EXISTS fournisseur (
            id INT AUTO_INCREMENT PRIMARY KEY,
            code VARCHAR(50) UNIQUE NOT NULL,
            raison_sociale VARCHAR(255) NOT NULL,
            email VARCHAR(150),
            telephone VARCHAR(50),
            adresse TEXT,
            date_creation TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """

        # ===================== TABLE PRODUIT =====================
        sql_produit = """
        CREATE TABLE IF NOT EXISTS produit (
            id INT AUTO_INCREMENT PRIMARY KEY,
            reference VARCHAR(50) UNIQUE NOT NULL,
            designation VARCHAR(255) NOT NULL,
            prix_unitaire DECIMAL(10, 2) CHECK (prix_unitaire > 0),
            stock INT CHECK (stock >= 0),
            date_creation TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """

        # ===================== TABLE COMMANDE =====================
        sql_commande = """
        CREATE TABLE IF NOT EXISTS commande (
            id INT AUTO_INCREMENT PRIMARY KEY,
            numero VARCHAR(50) UNIQUE NOT NULL,
            date_commande TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            fournisseur_id INT,
            montant_total DECIMAL(10, 2),
            statut VARCHAR(20) CHECK (statut IN ('EN_ATTENTE', 'VALIDEE', 'LIVREE', 'ANNULEE')),
            date_creation TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            CONSTRAINT fk_commande_fournisseur 
            FOREIGN KEY (fournisseur_id) 
            REFERENCES fournisseur(id)
            ON DELETE RESTRICT
        )
        """

        # ===================== TABLE LIGNE_COMMANDE =====================
        sql_ligne_commande = """
        CREATE TABLE IF NOT EXISTS ligne_commande (
            id INT AUTO_INCREMENT PRIMARY KEY,
            commande_id INT,
            produit_id INT,
            quantite INT CHECK (quantite > 0),
            prix_unitaire DECIMAL(10, 2) CHECK (prix_unitaire >= 0),

            CONSTRAINT fk_ligne_commande 
            FOREIGN KEY (commande_id) REFERENCES commande(id) 
            ON DELETE CASCADE,

            CONSTRAINT fk_ligne_produit 
            FOREIGN KEY (produit_id) REFERENCES produit(id) 
            ON DELETE RESTRICT 
        )
        """

        # ===================== INDEX DE RECHERCHE TEXTUELLE =====================
        sql_idx_fournisseur = """
        CREATE INDEX idx_fournisseur_raison_sociale ON fournisseur (raison_sociale) USING BTREE
        """

        sql_idx_produit = """
        CREATE INDEX idx_produit_designation ON produit (designation) USING BTREE
        """

        # ===================== EXECUTION =====================
        queries = [
            ("table fournisseur", sql_fournisseur),
            ("table produit", sql_produit),
            ("table commande", sql_commande),
            ("table ligne_commande", sql_ligne_commande),
            ("index fournisseur (raison_sociale)", sql_idx_fournisseur),
            ("index produit (designation)", sql_idx_produit),
        ]

        for name, sql in queries:
            print(f"→ Création / Vérification de : {name} ...")

            if not db.execute(sql):
                raise Exception(f"Erreur lors de l'exécution pour : {name}")

        db.commit()
        print("\nToutes les tables et index ont été configurés avec succès !")
        return True

    except Exception as e:
        print(f"Erreur globale : {e}")
        db.rollback()
        return False

    finally:
        db.disconnect()


if __name__ == "__main__":
    create_tables()