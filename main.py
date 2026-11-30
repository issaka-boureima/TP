BOUTIQUE = "ALIMENTATION AL BARAKA"
TAUX_REMISE = 5          
LARGEUR = 36
client = " ".join(input("Nom du client : ").split()).title()
article = input("Article : ").strip().upper()
prix = int(input("Prix unitaire (FCFA) : "))
quantite = int(input("Quantité : "))
brut = prix * quantite

remise = brut * TAUX_REMISE // 100
net = brut - remise
print("=" * LARGEUR)
print(f"{BOUTIQUE:^{LARGEUR}}")
print("=" * LARGEUR)
print(f"Client : {client}")
print("-" * LARGEUR)
print(f"{'Article':<16}: {article:>18}")
print(f"{'Prix unitaire':<16}: {prix:>13} FCFA")
print(f"{'Quantité':<16}: {quantite:>18}")
print(f"{'Montant brut':<16}: {brut:>13} FCFA")
print(f"{f'Remise ({TAUX_REMISE} %)':<16}: {remise:>13} FCFA")
print("-" * LARGEUR)
print(f"{'NET À PAYER':<16}: {net:>13} FCFA")
print("=" * LARGEUR)
print(f"{'Jazakoumoullahou Khayran !':^{LARGEUR}}")