from document import Document


class Livre(Document):
    def __init__(self, titre: str, annee: int, auteur: str) -> None:
        super().__init__(titre, annee)
        if not auteur.strip():
            raise ValueError("L’auteur ne peut pas être vide.")
        self.auteur = auteur

    def afficher(self) -> str:
        return f"Livre: {self.titre} par {self.auteur} ({self.annee})"

    def enregistrement(self) -> dict[str, str | int]:
        return {
            "type": "Livre",
            "titre": self.titre,
            "annee": self.annee,
            "auteur": self.auteur,
        }
