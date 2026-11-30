

Article = tuple[str, int, int]  # (nom, prix_unitaire, quantite)


# ---------- Partie A : données et affichage ----------

def creer_stock_initial() -> list[Article]:
    """Renvoie une liste de six articles (dont deux avec quantité < 5)."""
    return [
        ("Riz 25kg", 12000, 20),
        ("Huile 5L", 6500, 3),
        ("Sucre 1kg", 800, 50),
        ("Savon", 300, 100),
        ("Lait en poudre", 2500, 4),
        ("Pâtes 500g", 450, 35),
    ]


def afficher_stock(stock: list[Article]) -> None:
    """Affiche le stock en colonnes alignées (n°, nom, prix, quantité, valeur)."""
    print(f"{'N°':<4}{'Nom':<18}{'Prix':>10}{'Qté':>6}{'Valeur':>12}")
    print("-" * 50)
    for i, (nom, prix, qte) in enumerate(stock, start=1):
        print(f"{i:<4}{nom:<18}{prix:>10}{qte:>6}{prix * qte:>12}")


# ---------- Partie B : calculs ----------

def valeur_totale(stock: list[Article]) -> int:
    """Renvoie la valeur de tout le stock (somme prix x quantité)."""
    return sum(prix * qte for _, prix, qte in stock)


def articles_a_commander(stock: list[Article], seuil: int) -> list[str]:
    """Renvoie les noms des articles dont la quantité est inférieure au seuil."""
    return [nom for nom, _, qte in stock if qte < seuil]


def trier_par_valeur(stock: list[Article]) -> list[Article]:
    """Renvoie une NOUVELLE liste triée par valeur décroissante (stock inchangé)."""
    return sorted(stock, key=lambda a: a[1] * a[2], reverse=True)


def chercher(stock: list[Article], nom: str) -> int | None:
    """Renvoie la position de l'article portant ce nom (insensible à la casse), ou None."""
    for i, (n, _, _) in enumerate(stock):
        if n.lower() == nom.lower():
            return i
    return None


# ---------- Partie C : modifications ----------

def ajouter_article(stock: list[Article], article: Article) -> None:
    """Ajoute l'article au stock, sauf si un article du même nom existe déjà.

    Modifie la liste reçue.
    """
    if chercher(stock, article[0]) is None:
        stock.append(article)


def vendre(stock: list[Article], nom: str, quantite: int) -> bool:
    """Diminue la quantité de l'article.

    Renvoie True si la vente a eu lieu, False si l'article est inconnu ou
    la quantité insuffisante. MODIFIE la liste reçue (remplace le tuple).
    """
    i = chercher(stock, nom)
    if i is None:
        return False
    n, prix, qte = stock[i]
    if quantite <= 0 or quantite > qte:
        return False
    stock[i] = (n, prix, qte - quantite)  # un tuple est immuable : on le remplace
    return True


# ---------- Partie D : programme principal ----------

def main() -> None:
    """Menu interactif de gestion du stock."""
    stock = creer_stock_initial()
    while True:
        print("\n=== MENU ===")
        print("1. Afficher le stock")
        print("2. Afficher le stock trié par valeur")
        print("3. Articles à commander")
        print("4. Enregistrer une vente")
        print("5. Ajouter un article")
        print("6. Quitter")
        choix = input("Votre choix : ").strip()

        if choix == "1":
            afficher_stock(stock)
            print(f"Valeur totale : {valeur_totale(stock)}")
        elif choix == "2":
            afficher_stock(trier_par_valeur(stock))
        elif choix == "3":
            seuil = int(input("Seuil : "))
            print(articles_a_commander(stock, seuil) or "Rien à commander.")
        elif choix == "4":
            nom = input("Nom de l'article : ")
            try:
                qte = int(input("Quantité vendue : "))
            except ValueError:
                print("Quantité invalide.")
                continue
            print("Vente enregistrée." if vendre(stock, nom, qte) else "Vente impossible.")
        elif choix == "5":
            try:
                art = (input("Nom : "), int(input("Prix : ")), int(input("Quantité : ")))
            except ValueError:
                print("Valeur invalide.")
                continue
            avant = len(stock)
            ajouter_article(stock, art)
            print("Article ajouté." if len(stock) > avant else "Article déjà existant.")
        elif choix == "6":
            print("Au revoir.")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()