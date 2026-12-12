from employe import Employe


class Manager(Employe):
    def __init__(self, nom: str, salaire_base: float, prime: float) -> None:
        super().__init__(nom, salaire_base)
        if not isinstance(prime, (int, float)) or isinstance(prime, bool):
            raise TypeError("La prime doit être un nombre.")
        if prime < 0:
            raise ValueError("La prime ne peut pas être négative.")
        self.prime = float(prime)

    def salaire_total(self) -> float:
        return self.salaire_base + self.prime
