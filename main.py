print("==============================")
print("PyMoney v0.1")
print("==============================")
print("Bienvenue sur votre application Mobile Money")

print("------------------------------")
# --- Données du compte ---
numero    = "0197123456"
titulaire = "Awa Kone"
solde     = 25000

actif = False
frais = 0

# --- Règles métier ---
MONTANT_MIN = 100
SOLDE_MAX   = 2000000

print(f'Titulaire : {titulaire}')
print(f'Compte : {numero[0:2]}****{numero[-4:]}')
print(f"Solde : {solde:,} FCFA".replace(",", " "))


print("1. Dépôt")
print("2. Retrait")
choix = int(input("Votre choix : "))


print("------------------------------")

if choix not in (1, 2):
    print("Choix invalide")
else : 
    montant = int(input("Entrer le montant : "))   
    if (montant >= MONTANT_MIN) : 
        
        if choix == 1 : 
            tmp = montant + solde
            if tmp <= 2000000 : 
                solde = tmp 
                actif = True
            else :
                print(f"Refusé {montant + solde} > {SOLDE_MAX} (solde maximum)")
        elif choix == 2 :
            if montant > 500000 : 
                print("❌ Réfusé")
            elif montant <= 5000 : 
                frais = 50
            elif montant <= 20000 : 
                frais = 150
            elif montant <= 100000 : 
                frais = 400
            else : 
                frais = 1000
            
            
            if (montant + frais) > solde : 
                print(f"Refusé : {montant} + {frais} > {solde}")
            else : 
                solde -= (montant + frais)
                actif = True
        else : 
            
            print("choix Invalide")
    else : 
        print('Refusé : montant minimum')            
        
if choix == 1 and actif: 
    print("RECU")
    print(f"Opération : Dépôt")
    print(f"Montant : {montant}")
    print(f"Solde : {solde:,}".replace(',',' '))
    
if choix == 2 and actif: 
    print("RECU")
    print(f"Opération : Retrait")
    print(f"Montant : {montant}")
    print(f"Frais : {frais}")
    print(f"Solde : {solde:,}".replace(',',' '))


