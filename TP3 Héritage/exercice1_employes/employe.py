class Employe:
    """Employé standard d’une entreprise."""

    def __init__(self, nom: str, salaire_base: float) -> None:
        if not nom.strip():
            raise ValueError("Le nom ne peut pas être vide.")
        if not isinstance(salaire_base, (int, float)) or isinstance(salaire_base, bool):
            raise TypeError("Le salaire de base doit être un nombre.")
        if salaire_base < 0:
            raise ValueError("Le salaire de base ne peut pas être négatif.")
        self.nom = nom
        self.salaire_base = float(salaire_base)

    def salaire_total(self) -> float:
        return self.salaire_base

    def __str__(self) -> str:
        return f"{self.nom} gagne {self.salaire_total():g} €"
