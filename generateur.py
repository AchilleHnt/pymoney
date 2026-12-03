"""Générateur de fausses transactions pour tester et analyser PyMoney."""

from datetime import datetime, timedelta
import random

import config, donnees
from operations import calculer_frais_retrait, calculer_frais_transfert

TYPES = ["depot", "retrait", "transfert"]
POIDS = [50, 35, 15]
MONTANTS_TEST = [500, 1000, 2500, 5000, 10000, 20000]


def date_aleatoire(jours):
    """Renvoie une date ISO aléatoire dans les `jours` derniers jours."""
    maintenant = datetime.now()
    secondes_ecoulees = random.uniform(0, jours * 86400)
    date_tiree = maintenant - timedelta(seconds=secondes_ecoulees)
    return date_tiree.isoformat()


def generer_transactions(comptes, n, jours=30, graine=None):
    """Ajoute n transactions aléatoires aux historiques des comptes."""
    if graine is not None:
        random.seed(graine)

    numeros = list(comptes.keys())
    if not numeros:
        return

    for _ in range(n):
        type_op = random.choices(TYPES, weights=POIDS, k=1)[0]
        num_source = random.choice(numeros)
        compte = comptes[num_source]
        montant = random.choice(MONTANTS_TEST)
        date_iso = date_aleatoire(jours)

        if type_op == "depot":
            if (compte["solde"] + montant) <= config.SOLDE_MAX:
                compte["solde"] += montant
                compte["historique"].append({
                    "type": "Dépôt",
                    "montant": montant,
                    "frais": 0,
                    "date": date_iso,
                })

        elif type_op == "retrait":
            frais = calculer_frais_retrait(montant)
            if frais is not None and (montant + frais) <= compte["solde"]:
                compte["solde"] -= (montant + frais)
                compte["sorties_jour"] += montant
                compte["historique"].append({
                    "type": "Retrait",
                    "montant": montant,
                    "frais": frais,
                    "date": date_iso,
                })

        elif type_op == "transfert" and len(numeros) > 1:
            autres = [num for num in numeros if num != num_source]
            num_dest = random.choice(autres)
            dest = comptes[num_dest]
            frais = calculer_frais_transfert(montant)
            if (montant + frais) <= compte["solde"] and (dest["solde"] + montant) <= config.SOLDE_MAX:
                compte["solde"] -= (montant + frais)
                compte["sorties_jour"] += montant
                dest["solde"] += montant
                compte["historique"].append({
                    "type": f"Transfert à {dest['titulaire']}",
                    "montant": montant,
                    "frais": frais,
                    "contrepartie": num_dest,
                    "date": date_iso,
                })


if __name__ == "__main__":
    
    generer_transactions(donnees.comptes, n=200, jours=30, graine=42)
    for num, data in donnees.comptes.items():
        print(num, data["titulaire"], "solde:", data["solde"], "nb_ops:", len(data["historique"]))