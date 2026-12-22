# ============================================================
# magasin.py
# Système de gestion des ventes — GameZone Inc.
# ============================================================
# Ce code a été écrit par un stagiaire. Il fonctionne, mais il
# est difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================

from abc import ABC, abstractmethod


# ============================================================
# Registre des ventes (Singleton)
# ============================================================

class RegistreVentes:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._ventes = []
        return cls._instance

    def enregistrer(self, employe_nom: str, montant: float, categorie: str) -> None:
        self._ventes.append({
            "employe": employe_nom,
            "montant": montant,
            "categorie": categorie,
        })

    def total_par_categorie(self) -> dict:
        totaux = {}
        for v in self._ventes:
            totaux[v["categorie"]] = totaux.get(v["categorie"], 0.0) + v["montant"]
        return totaux

    def historique(self) -> list:
        return list(self._ventes)

    def ventes_par_employe(self, employe_nom: str) -> float:
        total = 0.0
        for v in self._ventes:
            if v["employe"] == employe_nom:
                total += v["montant"]
        return total

    def transaction_par_employe(self, employe_nom: str) -> int:
        count = 0
        for v in self._ventes:
            if v["employe"] == employe_nom:
                count += 1
        return count


# ============================================================
# ComposantVente (Interface / Classe abstraite — Composite)
# ============================================================

class ComposantVente(ABC):
    def __init__(self, nom: str):
        self._nom = nom

    @property
    def nom(self) -> str:
        return self._nom

    def ajouter(self, composant: "ComposantVente") -> None:
        raise TypeError(f"{type(self).__name__} ne peut pas contenir de sous-composants.")

    @abstractmethod
    def ventes_totales(self) -> float:
        pass

    @abstractmethod
    def nombre_transactions(self) -> int:
        pass

    @abstractmethod
    def afficher(self, indent: int = 0) -> None:
        pass


# ============================================================
# Employe (Feuille)
# ============================================================

class Employe(ComposantVente):
    def __init__(self, nom: str):
        super().__init__(nom)

    def ventes_totales(self) -> float:
        return RegistreVentes().ventes_par_employe(self._nom)

    def nombre_transactions(self) -> int:
        return RegistreVentes().transaction_par_employe(self._nom)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}👤 {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")


# ============================================================
# Composites : Succursale, Region, Compagnie
# ============================================================

class _CompositeVente(ComposantVente, ABC):
    def __init__(self, nom: str, icone: str, libelle: str):
        super().__init__(nom)
        self._enfants: list[ComposantVente] = []
        self._icone = icone
        self._libelle = libelle

    def ajouter(self, composant: ComposantVente) -> None:
        self._enfants.append(composant)

    def ventes_totales(self) -> float:
        return sum(enfant.ventes_totales() for enfant in self._enfants)

    def nombre_transactions(self) -> int:
        return sum(enfant.nombre_transactions() for enfant in self._enfants)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(
            f"{prefix}{self._icone} {self._libelle} : {self._nom} — "
            f"{self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)"
        )
        for enfant in self._enfants:
            enfant.afficher(indent + 1)


class Succursale(_CompositeVente):
    def __init__(self, nom: str):
        super().__init__(nom, "🏬", "Succursale")


class Region(_CompositeVente):
    def __init__(self, nom: str):
        super().__init__(nom, "🗺️", "Région")


class Compagnie(_CompositeVente):
    def __init__(self, nom: str):
        super().__init__(nom, "🏢", "Compagnie")


# ============================================================
# Programme principal — pour tester
# ============================================================

if __name__ == "__main__":
    registre = RegistreVentes()

    # Ventes
    registre.enregistrer("Alice", 59.99, "Jeux vidéo")
    registre.enregistrer("Alice", 24.50, "Cartes à collectionner")
    registre.enregistrer("Bob",   89.99, "Jeux vidéo")
    registre.enregistrer("Carol", 44.00, "Jeux de société")
    registre.enregistrer("Carol", 12.75, "Cartes à collectionner")

    # Employés
    alice = Employe("Alice")
    bob   = Employe("Bob")
    carol = Employe("Carol")

    # Succursales
    montreal = Succursale("Montréal-Centre")
    montreal.ajouter(alice)
    montreal.ajouter(bob)

    laval = Succursale("Laval")
    laval.ajouter(carol)

    # Région et compagnie
    quebec = Region("Québec")
    quebec.ajouter(montreal)
    quebec.ajouter(laval)

    gamezone = Compagnie("GameZone Inc.")
    gamezone.ajouter(quebec)

    # Affichage
    gamezone.afficher()
    print()
    print(f"Ventes totales : {gamezone.ventes_totales():.2f} $")
    print(f"Nombre de transactions : {gamezone.nombre_transactions()}")
    print(f"Totaux par catégorie : {registre.total_par_categorie()}")