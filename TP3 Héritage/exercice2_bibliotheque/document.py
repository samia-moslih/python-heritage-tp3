from __future__ import annotations


class Document:
    def __init__(self, titre: str, annee: int) -> None:
        if not titre.strip():
            raise ValueError("Le titre ne peut pas être vide.")
        if not isinstance(annee, int) or isinstance(annee, bool):
            raise TypeError("L’année doit être un entier.")
        self.titre = titre
        self.annee = annee

    def afficher(self) -> str:
        return f"{self.titre} ({self.annee})"

    def est_recent(self, annee_reference: int = 2026, limite: int = 5) -> bool:
        """Indique si le document date d’au plus `limite` années."""
        return 0 <= annee_reference - self.annee <= limite

    def enregistrement(self) -> dict[str, str | int]:
        return {"type": "Document", "titre": self.titre, "annee": self.annee}
