from employe import Employe


class Developpeur(Employe):
    def __init__(self, nom: str, salaire_base: float, technologie: str) -> None:
        super().__init__(nom, salaire_base)
        if not technologie.strip():
            raise ValueError("La technologie ne peut pas être vide.")
        self.technologie = technologie

    def salaire_total(self) -> float:
        bonus = 500 if self.technologie.casefold() == "python" else 300
        return self.salaire_base + bonus

    def __str__(self) -> str:
        return f"{self.nom} ({self.technologie}) gagne {self.salaire_total():g} €"
