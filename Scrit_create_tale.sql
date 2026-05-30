SET SEARCH_PATH = "I_OPE";

DROP TABLE IF EXISTS "fournisseur ";
create table "fournisseur"
(
    id SERIAL  PRIMARY KEY,
    code VARCHAR(50) UNIQUE NOT NULL,
    raison_sociale VARCHAR(255) NOT NULL,
    email VARCHAR(150),
    telephone VARCHAR(50),
    adresse TEXT,
    date_creation DATE DEFAULT CURRENT_DATE
);



SET SEARCH_PATH = "I_OPE";

DROP TABLE IF EXISTS "Produit";

CREATE TABLE produit (
    id SERIAL PRIMARY KEY,
    reference VARCHAR(50) UNIQUE NOT NULL,
    designation VARCHAR(255) NOT NULL,
    prix_unitaire DECIMAL(10, 2) CHECK (prix_unitaire > 0),
    stock INTEGER CHECK (stock >= 0),
    date_creation DATE DEFAULT CURRENT_DATE
);


SET SEARCH_PATH = "I_OPE";

DROP TABLE IF EXISTS "Commande";

CREATE TABLE commande (
    id SERIAL PRIMARY KEY,
    numero VARCHAR(50) UNIQUE NOT NULL,
    date_commande DATE DEFAULT CURRENT_DATE,
    fournisseur_id INTEGER REFERENCES fournisseur(id),
    montant_total DECIMAL(10, 2),
    statut VARCHAR(20) CHECK (statut IN ('EN_ATTENTE', 'VALIDEE', 'LIVREE', 'ANNULEE')),
    date_creation DATE DEFAULT CURRENT_DATE
);



SET SEARCH_PATH = "I_OPE";

DROP TABLE IF EXISTS "ligne_Commande";

CREATE TABLE ligne_commande (
    id SERIAL PRIMARY KEY,
    commande_id INTEGER REFERENCES commande(id),
    produit_id INTEGER REFERENCES produit(id),
    quantite INTEGER CHECK (quantite > 0),
    prix_unitaire DECIMAL(10, 2)
);

-- Index de jointures (clés étrangères)
CREATE INDEX idx_commande_fournisseur ON commande USING btree (fournisseur_id);
CREATE INDEX idx_ligne_commande_parent ON ligne_commande USING btree (commande_id);
CREATE INDEX idx_ligne_commande_produit ON ligne_commande USING btree (produit_id);

-- Index de recherche textuelle
CREATE INDEX idx_fournisseur_raison_sociale ON fournisseur USING btree (raison_sociale);
CREATE INDEX idx_produit_designation ON produit USING btree (designation);