import donnees,operations,config

# ===== PyMoney v0.4 =====
print("==============================")
print("=== PyMoney v0.3 ===")
print("==============================")
print("Bienvenue sur votre application Mobile Money")

print("------------------------------")


# ===== Programme principal =====
# TODO : connexion puis boucle du menu, qui appelle les fonctions et affiche leurs messages

numero = operations.connexion(donnees.comptes)
print(numero)
montant_plafond = 0
while True : 
    print("1. Solde")
    print("2. Dépôt")
    print("3. Retrait")
    print("4. Transfert")
    print("5. Historique")
    print("0. Quitter")
        
    choix = input("Votre choix : ")
    
    
    if choix not in ('1','2','3','4','5','0') : 
        print("Choix Invalide")
    elif choix == '1': 
        print(operations.formater_montant(donnees.comptes[numero]['solde']))
    elif choix in ('2','3','4') :
        # comptes[numero]['sorties_jour']+=1
        montant = int(input("Entrer le montant : ")) 
        montant_plafond += montant
        if montant_plafond <= config.PLAFOND_JOUR :
            if choix == '2': 
                print(operations.deposer(donnees.comptes[numero],montant))
            elif choix == '3':
                print(operations.retirer(donnees.comptes[numero],montant))
            elif choix == '4':
                numero_dest = input("Entrer le numéro de destination : ")
                print(operations.envoyer(donnees.comptes,numero,numero_dest,montant))
        else : 
            print("Plafond Journalier atteint !")
    elif choix == '5':
        operations.afficher_historique(donnees.comptes[numero])
    elif choix == '0': 
        print(f"A bientôt {donnees.comptes[numero]['titulaire']}")
        break
            