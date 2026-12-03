# PyMoney v0.2

Application CLI en Python simulant un service Mobile Money avec gestion de comptes, dépôts, retraits, calcul de frais par tranches et historique des opérations.

## Fonctionnalités

- **Connexion par numéro** : vérification de l'existence du numéro dans les comptes enregistrés.
- **Consultation du solde (`1`)** : affichage du solde actuel du compte connecté.
- **Dépôt (`2`)** : ajout d'un montant (minimum `100` FCFA) sans dépasser le plafond de `2 000 000` FCFA.
- **Retrait (`3`)** : calcul automatique des frais selon `GRILLE_RETRAIT` et vérification de la disponibilité du solde (`montant + frais`).
- **Historique (`4`)** : affichage formaté des opérations effectuées et calcul du total des frais payés.
- **Quitter (`0`)** : message de sortie avec le nom du titulaire.

## Comptes de test

- `0197123456` — Awa Kone (`25 000` FCFA)
- `0166554433` — Kofi Mensah (`8 000` FCFA)
- `0152223344` — Fatou Diallo (`150 000` FCFA)

## Exécution

```bash
cd /pymoney
python main.py