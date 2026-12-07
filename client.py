# client.py
# Représente la table 'Client'

class Client:
    def __init__(self, id_client, nom, email):
        self.id_client = id_client
        self.nom = nom
        self.email = email
        self.article_achete = None  # Lien direct vers l'objet Article

    def __str__(self):
        article_info = self.article_achete.nom if self.article_achete else "Aucun"
        return f"Client(ID: {self.id_client}, Nom: {self.nom}, Article: {article_info})"

# Exemple d'utilisation basique
if __name__ == "__main__":
    client1 = Client(1, "Alice", "alice@email.com")
    print(client1)