import psycopg2
from psycopg2 import pool
from contextlib import contextmanager
from PROJET_EXAMEN.database.config import connexion_database

class DatabaseConnection:
    """Classe singleton pour gérer la connexion à PostgreSQL (Code du cours)"""

    _instance = None
    _connection_pool = None

    def __new__(cls):
        # On vérifie si l'instance unique existe déjà
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialiser_pool()
        return cls._instance


    @contextmanager
    def get_connection(self):
        """Context manager pour obtenir une connexion du pool"""
        conn = None
        try:
            conn = self._connection_pool.getconn()
            yield conn
        finally:
            if conn:
                self._connection_pool.putconn(conn)

    @contextmanager
    def get_cursor(self):
        """Context manager pour obtenir un curseur avec commit/rollback automatique"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            try:
                yield cursor
                conn.commit()  # Valide la transaction si tout est OK
            except Exception as e:
                conn.rollback()  # Annule tout en cas d'erreur
                print(f"Transaction annulée (Rollback) : {e}")
                raise
            finally:
                cursor.close()

# Création de l'instance globale utilisable partout dans l'application
db = DatabaseConnection()


# Utilisation simple pour vérifier que tout fonctionne au démarrage
with db.get_cursor() as cursor:
    # On précise bien le schéma I_OPE et le nom de la table en minuscules
    cursor.execute("SELECT COUNT(*) FROM \"I_OPE\".produit")
    count = cursor.fetchone()[0]
    print(f"Connexion validée ! Nombre de produits dans la table : {count}")