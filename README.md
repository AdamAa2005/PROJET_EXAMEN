# GestionCommandes 
# Système de Gestion des Achats et Fournisseurs 🇸🇳

## 1. Présentation du projet
### Ce projet consiste à développer un système complet de gestion informatique des achats auprès des fournisseurs. Il s’inscrit dans le cadre du cours de développement d'applications et bases de données – Deuxième Année (L2) – **Institut Supérieur d'Informatique (ISI)**.

### L’objectif principal est de concevoir une application permettant de moderniser le processus d'achat d'une entreprise sénégalaise de distribution de matériel informatique en remplaçant la gestion manuelle sur papier afin de gérer efficacement :
### * Les fournisseurs et leurs coordonnées.
### * Les produits et le suivi des stocks.
### * Les commandes et le calcul automatique des montants.

### Le projet met un accent particulier sur l'architecture logicielle, la sécurité des données, la cohérence fonctionnelle et l’organisation professionnelle du code.

---

## 2. Fonctionnalités principales

### 👥 Gestion des fournisseurs (CRUD complet)
 ### * Création d'un nouveau fournisseur avec génération de code unique (ex : F001).
### * Affichage de la liste et détails complets d'un fournisseur (par ID ou code).
 ### * Modification et recherche multicritères (par code ou raison sociale).
  ### * Suppression sécurisée : un fournisseur ne peut être supprimé s'il a des commandes associées.

###  Gestion des produits (CRUD complet)
 * Ajout et modification des produits (désignation, prix unitaire, stock).
* Affichage de la liste, des détails (par ID ou référence) et recherche par désignation.
* Alerte de réapprovisionnement : affichage des produits dont le stock est inférieur à un seuil défini.
* Suppression sécurisée : un produit ne peut être supprimé s'il apparaît dans une commande.

### Gestion des commandes
* Création de commande avec numéro unique (ex : CMD001) et liaison à un fournisseur existant.
* Ajout multi-produits avec vérification automatique de la disponibilité des stocks.
* Calcul automatique du montant total à partir des lignes de commande.
* Cycle de vie et changement de statut linéaire (`EN_ATTENTE` ➔ `VALIDEE` ➔ `LIVREE`).
* Annulation de commande (statut `ANNULEE`) avec remise à jour automatique du stock.

###  Rapports et statistiques
* Liste des commandes filtrées par fournisseur.
* Extraction des commandes en attente de validation.
* Calcul de la valeur totale du stock en magasin ($\sum \text{prix\_unitaire} \times \text{stock}$).
* Top 5 des produits les plus commandés et calcul du Chiffre d'Affaires global.

---

## 3. Architecture générale du projet
Le projet est organisé de manière modulaire selon le modèle DAO (Data Access Object) afin de faciliter le travail en équipe et la maintenance :

`````text
gestion_commandes/
│
├── database/
│   ├── __init__.py
│   ├── config.py            # Configuration des accès à la base de données
│   └── connexion.py         # Implémentation du Pattern Singleton pour la connexion
│
├── models/
│   ├── __init__.py
│   ├── fournisseur.py       # Classe Métier Fournisseur
│   ├── produit.py           # Classe Métier Produit
│   └── commande.py          # Classe Métier Commande et Lignes de commande
│
├── dao/
│   ├── __init__.py
│   ├── base_dao.py          # Classe abstraite avec les méthodes génériques
│   ├── fournisseur_dao.py   # CRUD spécifique aux Fournisseurs
│   ├── produit_dao.py       # CRUD spécifique aux Produits
│   └── commande_dao.py      # CRUD spécifique aux Commandes et transactions
│
├── menu/
│   ├── __init__.py
│   └── interface.py         # Interface utilisateur sur console
│
├── create_tables.py         # Script d'initialisation et de création des tables
├── insert_test_data.py      # Script d'insertion de données de test cohérentes
├── main.py                  # Point d'entrée principal de l'application
└── README.md                # Documentation du projet
`````
## 4. Base de données
* **Système de gestion :** PostgreSQL (Hôte local : `127.0.0.1`)
* **Principe de versionnement :** La base de données n’est pas stockée directement sur GitHub. Seuls les scripts de structure et d'initialisation Python/SQL sont versionnés. Chaque membre du groupe recrée la base localement à l'aide des fichiers racine :
  * `create_tables.py` : Génération des tables avec clés primaires, uniques et étrangères.
  * `insert_test_data.py` : Remplissage des tables avec un jeu de données de test.

---

## 5. Sécurité
* **Requêtes SQL paramétrées :** Toutes les opérations en base de données utilisent des paramètres pour faire barrière aux injections SQL.
* **Gestion des erreurs :** Encapsulation complète des requêtes sensibles dans des blocs `try/except`.
* **Isolation des configurations :** Les identifiants personnels de connexion à la base de données (comme le mot de passe du serveur local) restent isolés dans le fichier de configuration.

---

## 6. Technologies utilisées
Les technologies sont choisies afin d’assurer stabilité, robustesse et cohérence avec les contraintes du cours :
* **Application :** Python 3.x (Respect strict des conventions de style **PEP 8**)
* **Base de données :** PostgreSQL (Port par défaut : `5432`)
* **Connecteur :** `psycopg2-binary` pour la communication Python-PostgreSQL

---

## 7. Organisation du travail en groupe
Le projet est découpé en modules fonctionnels pour permettre un développement collaboratif sur GitHub avec un minimum de conflits :
* **Module 1 :** Connexion BD, Singleton et création des tables.
* **Module 2 :** Classes Métiers et implémentation du CRUD Fournisseur et Produit.
* **Module 3 :** Logique des commandes, gestion des lignes et automatisation des stocks.
* **Module 4 :** Algorithmes de calcul des statistiques, rapports et interface console finale.

Chaque membre travaille sur des branches Git dédiées avant de fusionner le code sur la branche principale `main`.

---

## 8. Installation et exécution (résumé)
1. Installez **PostgreSQL** et vérifiez son bon fonctionnement en local.
2. Créez une base de données nommée `postgres` .
3. Installez les dépendances du projet : `pip install -r requirements.txt`.
4. Configurez vos accès dans `database/config.py` (Hôte, Utilisateur et Mot de passe).
5. Exécutez `python create_tables.py` puis `python insert_test_data.py`.
6. Lancez l'application avec la commande : `python main.py`.

---

## 9. Évaluation
Ce projet constitue la note finale de l’examen pratique. L’évaluation prend en compte :
* La mise en œuvre des principes de la POO (Héritage de `BaseDAO`, encapsulation).
* L'application rigoureuse du Design Pattern **Singleton**.
* La gestion stricte des transactions (`commit()` et `rollback()`).
* Le versionnage régulier et la clarté des messages de commit sur GitHub.

---

## 10. Auteurs
Projet réalisé par les étudiants de **L2 Informatique De Gestion** :
* **[DIALLO Adama Sadio]** - ISI Keur Massar



**Institut Supérieur d'Informatique (ISI)** *Année Académique : 2025-2026*



