from developpeur import Developpeur
from employe import Employe
from manager import Manager


if __name__ == "__main__":
    employes = [
        Employe("Alice", 2000),
        Manager("Bob", 2500, 800),
        Developpeur("Charlie", 2200, "Python"),
    ]

    for personne in employes:
        print(personne)
