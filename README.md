# PyMoney v0.3

Application CLI en Python simulant un service Mobile Money (consultation de solde, dépôt, retrait, transfert et historique des opérations).

## Fonctionnalités

* **Connexion par numéro** : vérification d'un numéro de compte existant dans `comptes`.
* **Consultation du solde** : affichage formaté en `FCFA` avec séparateur d'espace pour les milliers.
* **Dépôt** : contrôle du montant minimum (`100 FCFA`) et du solde maximal (`2 000 000 FCFA`).
* **Retrait** : frais calculés selon `GRILLE_RETRAIT` (jusqu'à `500 000 FCFA`), vérification du solde disponible (`montant + frais`) et mise à jour de `sorties_jour`.
* **Transfert** : frais de `1 %` (arrondi inférieur), blocage de l'envoi vers soi-même, vérification du destinataire, du solde source et du plafond du destinataire.
* **Historique** : liste numérotée des transactions et calcul du total des frais.

## Règles métier principales

| Paramètre | Valeur | Rôle |
| :--- | :--- | :--- |
| `MONTANT_MIN` | `100` | Montant minimal par opération |
| `SOLDE_MAX` | `2 000 000` | Plafond maximal autorisé sur un compte |
| `PLAFOND_JOUR` | `1 000 000` | Seuil journalier contrôlé dans la boucle principale |
| `TAUX_TRANSFERT` | `1` (%) | Frais de transfert calculés avec `// 100` |
| `GRILLE_RETRAIT` | `50` à `1 000` | Paliers de frais selon le montant retiré |

## Comptes de test

* `0197123456` — Awa Kone (`25 000 FCFA`)
* `0166554433` — Kofi Mensah (`8 000 FCFA`)
* `0152223344` — Fatou Diallo (`150 000 FCFA`)

## Lancer le projet

Avec `uv` :

```bash
uv run python main.py