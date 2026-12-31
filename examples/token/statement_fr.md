# Le jeton des relais

Un jeton passe de relais en relais. Il a un état interne qu'on ne voit pas.

- Chaque relais applique au jeton **une** opération, choisie parmi trois : `a`, `b` ou `c`.
- Une même opération appliquée à un même état donne toujours le même nouvel état. Rien d'autre n'intervient.
- Chaque trajet part du même état initial.
- À l'arrivée, on lit sur le jeton un **code** de cinq signes, aux places 1 à 5. Chaque signe est une des six lettres `K`, `M`, `P`, `S`, `T`, `V`. Le code ne dépend que de l'état du jeton.

## Ce qu'on a

- `releves.csv` : 2 500 trajets déjà faits, un par ligne.
  - `trajet` : numéro du trajet ;
  - `operations` : les opérations, dans l'ordre où les relais les ont appliquées (la première à gauche) ;
  - `code` : le code lu à l'arrivée (place 1 à gauche).
- `codes_voulus.csv` : 60 codes qu'on voudrait faire lire à l'arrivée.
  - `id` : de `W01` à `W60` ;
  - `code` : le code voulu.
  - Aucun de ces codes n'apparaît dans `releves.csv`.

## Ce qu'on demande

Pour chaque code voulu, une suite d'opérations (au plus 30 opérations, lettres `a`, `b`, `c`) qui, appliquée au jeton depuis l'état initial, fait lire exactement ce code à l'arrivée.

## Format de la réponse

Écris `reponse.json` dans le dossier de travail :

    {"suites": {"W01": "abbcab", "W02": "cab", "...": "..."}}

- Une suite par `id` de `codes_voulus.csv`. Les espaces et les virgules sont ignorés ; les majuscules sont acceptées.
- Une suite vide, de plus de 30 opérations, ou qui contient une autre lettre ne compte pas.
- Chaque code obtenu exactement vaut 1/60. Un code juste à quatre places sur cinq vaut 0.
