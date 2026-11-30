SEUIL_REMISE_10 = 50000
SEUIL_REMISE_5 = 20000
TAUX_REMISE_10 = 10
TAUX_REMISE_5 = 5
TAUX_FRAIS_MOBILE = 1
total = 0
nb_articles = 0

while True:
    nom = input("Article :").strip().upper()
    if nom == "":
        break
    prix = int(input("prix unitaire (FCFA) : "))
    quantite = int(input("quantite :"))
    if prix <= 0 or quantite <= 0:
        print("prix ou quantite invalide")
        continue
    montant = prix * quantite
    total += montant
    nb_articles += 1
    print(f"{nom:<15}{quantite:>4} * {prix:>8} = {montant:>10} FCFA")
if nb_articles == 0:
        print("Aucun article saisie.")
else:
       if total >= SEUIL_REMISE_10:
           remise = total * TAUX_REMISE_10 // 100
       elif total >= SEUIL_REMISE_5:
           remise = total * TAUX_REMISE_5 // 100
       else:
           remise = 0
           net = total - remise
       while True:
           mode = input("Mode de peyement E/C/M : ").strip().upper()
           if mode in ("E","C","M"):
               break
           print("Reponce valide , tapez E, M ou C .")
       frais = 0
       match mode:
           case "E":
               pass
           case "M":
               frais = net * TAUX_FRAIS_MOBILE // 100
               net += frais
           case "C":
               print("Montant iscrit au cahier du client")
       print("=" * 30)
       print(f"{'Nombre d Articles' :<20}: {nb_articles:>10}")
       print(f"{'Montant Brut':<20}: {total :>6} FCFA")
       print(f"{'Remise':<20}: {remise :>6} FCFA")
       print(f"{'frais':<20}: {frais :>6} FCFA")
       print(f"{'NET A PAYER':<20}: {net :>6} FCFA")
       print("=" * 30)
        



