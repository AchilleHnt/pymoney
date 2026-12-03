print("==============================")
print("=== PyMoney v0.2 ===")
print("==============================")
print("Bienvenue sur votre application Mobile Money")

print("------------------------------")
# --- Règles métier ---
MONTANT_MIN = 100
SOLDE_MAX   = 2000000
GRILLE_RETRAIT = [
    (5000, 50),
    (20000, 150),
    (100000, 400),
    (500000, 1000),
]

# --- Données ---
comptes = {
    "0197123456": {"titulaire": "Awa Kone",    "solde": 25000,  "historique": []},
    "0166554433": {"titulaire": "Kofi Mensah", "solde": 8000,   "historique": []},
    "0152223344": {"titulaire": "Fatou Diallo", "solde": 150000, "historique": []},
}

while True : 
    numero = input("Entrer le numéro pour la connexion : ")
    
    if numero in comptes : 
        print('Connexion résusie')
        break
    else :
        print("Connexion Réfusé")
        
while True : 
    print("1. Solde")
    print("2. Dépôt")
    print("3. Retrait")
    print("4. Historique")
    print("0. Quitter")
        
    choix = input("Votre choix : ")
        
    if choix not in ('1','2','3','4','0') : 
        print("Choix Invalide")
    else : 
            
        if choix == '1': 
                print(f"Solde : {comptes[numero]['solde']}")
                    
        elif choix in ('2','3') : 
            montant = int(input("Entrer le montant : "))  
            if (montant >= MONTANT_MIN) :
                if choix == '2':
                    tmp = montant + comptes[numero]['solde']
                    if tmp <= 2000000 : 
                        comptes[numero]['solde'] = tmp 
                        comptes[numero]['historique'].append({'type': 'Dépot', 'montant' : montant, 'frais' : 0})                    
                    else :
                        print(f"Refusé {montant + comptes[numero]['solde']} > {SOLDE_MAX} (solde maximum)")    
                        
                elif choix == "3":
                    frais = 0
                    GRILLE_RETRAIT = [
                        (5000, 50),
                        (20000, 150),
                        (100000, 400),
                        (500000, 1000),
                    ]

                    for plafond, frais_tranche in GRILLE_RETRAIT:
                        if montant <= plafond:
                            frais = frais_tranche
                            break
                            
                    if (montant + frais) > comptes[numero]['solde'] : 
                        print(f"Refusé : {montant} + {frais} > {comptes[numero]['solde']}")
                    else : 
                        comptes[numero]['solde'] -= (montant + frais)
                        comptes[numero]['historique'].append({'type': 'Retrait', 'montant' : montant, 'frais' : frais})  
                        print(f"Retrait : de {montant} FCFA (frais : {frais} FCFA)")                                    
            else : 
                print('Refusé : montant minimum')
                
        elif choix == '4': 
            print("--- Historique ---")
            total_frais = 0
            for num,value in enumerate(comptes[numero]['historique'], start=1) : 
                montant_str = f"{value['montant']:,}".replace(",", " ")
                print(
                    f"{num}. {value['type']:<8} {montant_str:>9} FCFA"
                    f"   frais : {value['frais']}"
                )   
                total_frais = sum(f['frais'] for f in comptes[numero]['historique'])
            print(f"Total des frais : {total_frais} FCFA ")
        
        elif choix == '0': 
            print(f"A bientôt {comptes[numero]['titulaire']}")
            break
                
