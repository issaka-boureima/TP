SEUIL_REMISE_10 = 50000
SEUIL_REMISE_5 = 20000
TAUX_REMISE_10 = 0.10
TAUX_REMISE_5 = 0.05
TAUX_FRAIS_MOBILE = 0.01
LARGEUR = 36
# partie A : ne pas utiliser input ni print
# le renvoie de 0.10 , 0.05 ou de 0
def calculer_taux_remise(montant: int) -> float:
    if montant >= SEUIL_REMISE_10:
     return TAUX_REMISE_10
    if montant >= SEUIL_REMISE_5:
     return TAUX_REMISE_5
    return 0.0
# calcule de la remise 
def calculer_remise(montant: int) -> int:
  return round(montant * calculer_taux_remise(montant))

# calcule des frais
def calculer_frais(net: int, mode: str) -> int:
  if mode == "M":
    return round(net * TAUX_FRAIS_MOBILE)
  return  0
def formater_montant(montant: int) -> str:
  return f"{montant:,}".replace(","," ") + " FCFA"

# Partie B saisie et affichage
 
def saisir_entier_positif(message: str) -> int:
  while True:
    try:
      valeur = int(input(message))
      if valeur > 0:
        return valeur
    except ValueError:
      pass
    print("Entre un entier strictement possitif .")

def saisir_mode_paiement() -> str:
  while  True:
       mode = input("Mode de paiement : ").strip().upper()
       if mode in ("E" ,"C" , "M"):     
            return mode
       print("Réponse invalide, tapez E, M ou C.")


def afficher_ligne(article: str, quantite: int, prix_unitaire: int) -> None:
    """Affiche une ligne alignée du ticket."""
    montant = quantite * prix_unitaire
    print(f"{article:<14}{quantite:>4} x {prix_unitaire:>7} = {montant:>8}")


def afficher_recapitulatif(nb_articles: int, brut: int, remise: int,
                           frais: int, net: int) -> None:
    """Affiche le bas du ticket."""
    print("=" * LARGEUR)
    print(f"{'Nombre d articles':<18}: {nb_articles:>16}")
    print(f"{'Montant brut':<18}: {formater_montant(brut):>16}")
    print(f"{'Remise':<18}: {formater_montant(remise):>16}")
    print(f"{'Frais':<18}: {formater_montant(frais):>16}")
    print(f"{'NET À PAYER':<18}: {formater_montant(net):>16}")
    print("=" * LARGEUR)


# ---------- Partie C : programme principal ----------
def main() -> None:
    """Enchaîne la saisie, les calculs et l'affichage."""
    total = 0
    nb_articles = 0

    while True:
        nom = input("Article (vide pour terminer) : ").strip().upper()
        if nom == "":
            break
        prix = saisir_entier_positif("Prix unitaire (FCFA) : ")
        quantite = saisir_entier_positif("Quantité : ")
        afficher_ligne(nom, quantite, prix)
        total += prix * quantite
        nb_articles += 1

    if nb_articles == 0:
        print("Aucun article saisi.")
        return

    remise = calculer_remise(total)
    net = total - remise
    mode = saisir_mode_paiement()
    frais = calculer_frais(net, mode)
    net += frais
    if mode == "C":
        print("Montant inscrit au cahier du client.")

    afficher_recapitulatif(nb_articles, total, remise, frais, net)


if __name__ == "_main_":
    main()
    
      
  
