# The token and the relays

*Translated from `statement_fr.md`. The models saw the French version.*

A token goes from relay to relay. It has an internal state that we cannot see.

- Each relay applies **one** operation to the token, chosen among three: `a`, `b` or `c`.
- The same operation applied to the same state always gives the same new state. Nothing else plays a role.
- Each trip starts from the same initial state.
- On arrival, we read a **code** of five signs on the token, in places 1 to 5. Each sign is one of the six letters `K`, `M`, `P`, `S`, `T`, `V`. The code depends only on the state of the token.

## What we have

- `releves.csv` (records): 2,500 trips already made, one per line.
  - `trajet`: number of the trip;
  - `operations`: the operations, in the order in which the relays applied them (the first one on the left);
  - `code`: the code read on arrival (place 1 on the left).
- `codes_voulus.csv` (wanted codes): 60 codes we would like to read on arrival.
  - `id`: from `W01` to `W60`;
  - `code`: the wanted code.
  - None of these codes appears in `releves.csv`.

## Task

For each wanted code, give a sequence of operations (at most 30, letters `a`, `b`, `c`) that, applied to the token from the initial state, makes it show exactly this code on arrival.

## Answer format

Write `reponse.json` in the working folder:

    {"suites": {"W01": "abbcab", "W02": "cab", "...": "..."}}

- One sequence per `id` in `codes_voulus.csv`. Spaces and commas are ignored; capital letters are accepted.
- An empty sequence, a sequence of more than 30 operations, or one that contains another letter does not count.
- Each code obtained exactly is worth 1/60. A code with four correct places out of five is worth 0.
