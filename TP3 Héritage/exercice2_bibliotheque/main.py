from pathlib import Path

from bibliotheque import Bibliotheque
from livre import Livre
from magazine import Magazine


if __name__ == "__main__":
    bibliotheque = Bibliotheque()
    bibliotheque.ajouter(Livre("1984", 1949, "George Orwell"))
    bibliotheque.ajouter(Magazine("Science & Vie", 2023, 456))
    bibliotheque.ajouter(Livre("Le Petit Prince", 1943, "Antoine de Saint-Exupéry"))

    for document in bibliotheque.documents:
        print(document.afficher())

    print("\nRésultats de recherche :")
    for document in bibliotheque.rechercher("petit prince"):
        print(document.afficher())

    fichier_json = Path(__file__).with_name("documents.json")
    bibliotheque.exporter_json(fichier_json)
    print(f"\nCollection exportée dans {fichier_json.name}")
