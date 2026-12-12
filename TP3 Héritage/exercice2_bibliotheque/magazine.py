from document import Document


class Magazine(Document):
    def __init__(self, titre: str, annee: int, numero: int) -> None:
        super().__init__(titre, annee)
        if not isinstance(numero, int) or isinstance(numero, bool) or numero <= 0:
            raise ValueError("Le numéro du magazine doit être un entier positif.")
        self.numero = numero

    def afficher(self) -> str:
        return f"Magazine: {self.titre} No. {self.numero} ({self.annee})"

    def enregistrement(self) -> dict[str, str | int]:
        return {
            "type": "Magazine",
            "titre": self.titre,
            "annee": self.annee,
            "numero": self.numero,
        }
