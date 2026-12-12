import json
from pathlib import Path

from document import Document


class Bibliotheque:
    def __init__(self) -> None:
        self.documents: list[Document] = []

    def ajouter(self, document: Document) -> None:
        if not isinstance(document, Document):
            raise TypeError("La bibliothèque accepte uniquement des documents.")
        self.documents.append(document)

    def rechercher(self, titre: str) -> list[Document]:
        terme = titre.casefold()
        return [doc for doc in self.documents if terme in doc.titre.casefold()]

    def exporter_json(self, chemin: str | Path) -> None:
        """Enregistre les documents dans un fichier JSON UTF-8."""
        donnees = [document.enregistrement() for document in self.documents]
        Path(chemin).write_text(
            json.dumps(donnees, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
