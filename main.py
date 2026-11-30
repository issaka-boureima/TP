Vente = tuple[str, str, str, int, int]  # (jour, client, article, quantite, prix_unitaire)

SEUIL_FCFA = 3000


def creer_ventes() -> list[Vente]:
    """Renvoie les ventes de la semaine."""
    return [
        ("lundi", "Oumarou", "riz", 5, 600),
        ("lundi", "Mariama", "sucre", 2, 850),
        ("mardi", "Oumarou", "huile", 1, 1500),
        ("mardi", "Farida", "riz", 10, 600),
        ("mercredi", "Mariama", "riz", 3, 600),
        ("mercredi", "Oumarou", "sucre", 4, 850),
        ("jeudi", "Hamza", "lait", 6, 500),
        ("jeudi", "Farida", "huile", 2, 1500),
        ("vendredi", "Oumarou", "lait", 2, 500),
        ("vendredi", "Mariama", "huile", 1, 1500),
    ]


def montant(vente: Vente) -> int:
    """Renvoie le montant d'une vente (quantité x prix unitaire)."""
    _, _, _, quantite, prix = vente
    return quantite * prix


# ---------- Partie A : dictionnaires ----------

def chiffre_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total vendu pour chaque article."""
    resultat: dict[str, int] = {}
    for vente in ventes:
        article = vente[2]
        resultat[article] = resultat.get(article, 0) + montant(vente)
    return resultat


def chiffre_par_client(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total dépensé par chaque client."""
    resultat: dict[str, int] = {}
    for vente in ventes:
        client = vente[1]
        resultat[client] = resultat.get(client, 0) + montant(vente)
    return resultat


def articles_par_client(ventes: list[Vente]) -> dict[str, list[str]]:
    """Renvoie, pour chaque client, la liste triée sans doublon de ses articles."""
    temp: dict[str, set[str]] = {}
    for _, client, article, _, _ in ventes:
        temp.setdefault(client, set()).add(article)
    return {client: sorted(articles) for client, articles in temp.items()}


# ---------- Partie B : ensembles ----------

def clients_du_jour(ventes: list[Vente], jour: str) -> set[str]:
    """Renvoie l'ensemble des clients venus ce jour-là."""
    return {vente[1] for vente in ventes if vente[0] == jour}


def clients_fideles(ventes: list[Vente], jours: list[str]) -> set[str]:
    """Renvoie les clients venus chacun des jours de la liste."""
    if not jours:
        return set()
    resultat = clients_du_jour(ventes, jours[0])
    for jour in jours[1:]:
        resultat &= clients_du_jour(ventes, jour)
    return resultat


# ---------- Partie C : compréhensions ----------

def ventes_importantes(ventes: list[Vente], seuil: int = SEUIL_FCFA) -> list[Vente]:
    """Renvoie la liste des ventes dont le montant dépasse le seuil."""
    return [v for v in ventes if montant(v) > seuil]


def articles_vendus(ventes: list[Vente]) -> set[str]:
    """Renvoie l'ensemble des articles vendus."""
    return {v[2] for v in ventes}


def prix_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le dictionnaire article -> prix unitaire."""
    return {v[2]: v[4] for v in ventes}


def meilleur_client(ventes: list[Vente]) -> str:
    """Renvoie le nom du client qui a le plus dépensé."""
    totaux = chiffre_par_client(ventes)
    return max(totaux, key=totaux.get)


# ---------- Partie D : programme principal ----------

def main() -> None:
    """Affiche les résultats demandés."""
    ventes = creer_ventes()

    print("=== Chiffre d'affaires par article (décroissant) ===")
    ca = chiffre_par_article(ventes)
    for article, total in sorted(ca.items(), key=lambda x: x[1], reverse=True):
        print(f"  {article:<8} : {total:>6} FCFA")

    print("\n=== Meilleur client ===")
    meilleur = meilleur_client(ventes)
    print(f"  {meilleur} : {chiffre_par_client(ventes)[meilleur]} FCFA")

    print("\n=== Articles achetés par client ===")
    for client, articles in articles_par_client(ventes).items():
        print(f"  {client:<8} : {', '.join(articles)}")

    print("\n=== Clients venus lundi, mardi et mercredi ===")
    fideles = clients_fideles(ventes, ["lundi", "mardi", "mercredi"])
    print("  " + (", ".join(sorted(fideles)) if fideles else "Aucun"))


if __name__ == "__main__":
    main()