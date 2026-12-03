import config

"""Fonctions utilitaires de PyMoney."""

def formater_montant(montant):
    """Formate un montant : 12000 -> '12 000 FCFA'."""
    return f"{montant:,}".replace(",", " ") + " FCFA"

def calculer_frais_retrait(montant):
    """Renvoie les frais d'un retrait selon la grille, ou None si le montant est trop élevé."""
    for plafond, frais in config.GRILLE_RETRAIT:
        if montant <= plafond:
            return frais
    return None


def calculer_frais_transfert(montant):
    """Renvoie les frais d'un transfert (1 %, arrondi inférieur)."""
    return (montant * config.TAUX_TRANSFERT) // 100


def ajouter_historique(compte, type_op, montant, frais, contrepartie=None):
    """Ajoute une transaction à l'historique du compte."""
    compte['historique'].append({'type': type_op, 'montant' : montant, 'frais' : frais})


def deposer(compte, montant):
    """Effectue un dépôt. Renvoie (succès, message)."""
    if(montant >= config.MONTANT_MIN) : 
        if (montant + compte['solde']) <= config.SOLDE_MAX  : 
            compte['solde']+=montant 
            ajouter_historique(compte,"Dépot",montant,0)
            return (True, "Dépôt efféctué")
        else :
            return (False, f"Refusé {montant + compte['solde']} > {config.SOLDE_MAX} (solde maximum)" )  
    else : 
        return(False, "Montant Réfusé (montant minimum)")



def retirer(compte, montant):
    """Effectue un retrait. Renvoie (succès, message)."""
    if montant < config.MONTANT_MIN:
        return (False, "Montant refusé (montant minimum)")

    frais = calculer_frais_retrait(montant)
    if frais is None:
        return (False, "Montant refusé (plafond de retrait dépassé)")

    if (montant + frais) > compte['solde']:
        return (False, f"Refusé : {montant} + {frais} > {compte['solde']}")

    compte['solde'] -= (montant + frais)
    compte['sorties_jour'] += montant
    ajouter_historique(compte, "Retrait", montant, frais)
    return (True, f"Retrait de {formater_montant(montant)} (frais : {formater_montant(frais)})")


def envoyer(comptes, num_source, num_dest, montant):
    """Effectue un transfert. Renvoie (succès, message)."""
    if montant < config.MONTANT_MIN:
        return (False, "Montant refusé (montant minimum)")
    if num_source == num_dest:
        return (False, "❌ Impossible d'envoyer de l'argent à soi-même")
    if num_dest not in comptes:
        return (False, "Numéro indisponible")

    frais = calculer_frais_transfert(montant)
    source = comptes[num_source]
    dest = comptes[num_dest]

    if (montant + frais) > source['solde']:
        return (False, f"Refusé : {montant} + {frais} > {source['solde']}")
    if (dest['solde'] + montant) > config.SOLDE_MAX:
        return (False, f"Refusé : {dest['solde'] + montant} > {config.SOLDE_MAX} (solde maximum destinataire)")

    source['solde'] -= (montant + frais)
    source['sorties_jour'] += montant
    dest['solde'] += montant
    ajouter_historique(source, f"Transfert à {dest['titulaire']}", montant, frais, contrepartie=num_dest)
    return (
        True,
        f"Transfert de {formater_montant(montant)} à {dest['titulaire']} "
        f"(frais : {formater_montant(frais)})"
    )


def afficher_historique(compte):
    """Affiche l'historique numéroté et le total des frais."""
    print("--- Historique ---")
    for num, value in enumerate(compte['historique'], start=1):
        montant_str = formater_montant(value['montant'])
        print(f"{num}. {value['type']:<25} {montant_str:>14}   frais : {value['frais']}")
    total_frais = sum(f['frais'] for f in compte['historique'])
    print(f"Total des frais : {formater_montant(total_frais)}")


def connexion(comptes):
    """Demande un numéro jusqu'à ce qu'il existe. Renvoie le numéro."""
    while True: 
        numero = input("Entrer le numéro pour la connexion : ")
        
        if numero in comptes : 
            return numero
        else :
            print("Connexion Réfusé")
