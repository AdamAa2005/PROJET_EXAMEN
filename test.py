from database.connexion import db

try:
    with db.get_cursor() as cursor:
        # Cette requête magique liste toutes les tables et leurs schémas
        cursor.execute("""
            SELECT table_schema, table_name 
            FROM information_schema.tables 
            WHERE table_schema NOT IN ('pg_catalog', 'information_schema');
        """)
        tables = cursor.fetchall()

        print("\n--- LISTE DES TABLES TROUVÉES DANS TA BASE ---")
        if not tables:
            print("Aucune table n'a été trouvée dans cette base de données !")
        else:
            for t in tables:
                print(f"Schéma : {t[0]}  |  Nom de la table : {t[1]}")
        print("--------------------------------------------------\n")

except Exception as e:
    print(f"Erreur lors de l'analyse : {e}")
    