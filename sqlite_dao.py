
import sqlite3
from Produit import Produit
from Client import Client


class SQLiteDAO:

    def __init__(self):
        self.conn = sqlite3.connect("boutique.db")
        self.cursor = self.conn.cursor()
        self.creer_tables()

    def creer_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS produits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                prix REAL NOT NULL
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS clients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL
            )
        """)

        self.conn.commit()

    # Ajouter un produit
    def ajouter_produit(self, produit):
        self.cursor.execute(
            "INSERT INTO produits (nom, prix) VALUES (?, ?)",
            (produit.nom, produit.prix)
        )
        self.conn.commit()

    # Lister les produits
    def lister_produits(self):
        self.cursor.execute("SELECT * FROM produits")
        lignes = self.cursor.fetchall()

        return [Produit(*ligne) for ligne in lignes]

    # Modifier le prix d'un produit
    def modifier_prix(self, id, nouveau_prix):
        self.cursor.execute(
            "UPDATE produits SET prix = ? WHERE id = ?",
            (nouveau_prix, id)
        )
        self.conn.commit()
        return self.cursor.rowcount > 0

    # Ajouter un client
    def ajouter_client(self, client):
        self.cursor.execute(
            "INSERT INTO clients (nom, email) VALUES (?, ?)",
            (client.nom, client.email)
        )
        self.conn.commit()

    # Lister les clients
    def lister_clients(self):
        self.cursor.execute("SELECT * FROM clients")
        lignes = self.cursor.fetchall()

        return [Client(*ligne) for ligne in lignes]

    # Rechercher un client par email
    def rechercher_client(self, email):
        self.cursor.execute(
            "SELECT * FROM clients WHERE email = ?",
            (email,)
        )

        ligne = self.cursor.fetchone()

        if ligne:
            return Client(*ligne)

        return None

    # Fermer la connexion
    def fermer(self):
        self.conn.close()
