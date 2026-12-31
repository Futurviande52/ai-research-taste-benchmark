# A shepherdess's notebook

*Translated from `statement_fr.md`. The models saw the French version.*

A shepherdess crosses a very large plain, flat and featureless. Each day, she leads her flock in a straight line. She writes down the heading she followed, in degrees (0 = north, 90 = east, 180 = south, 270 = west), and the distance covered, in leagues. Each evening, she writes down the color of the sky, out of seven: `ambre` (amber), `bleu` (blue), `cendre` (ash), `jade` (jade), `lilas` (lilac), `ocre` (ochre), `rose` (pink).

We know this:

- the notebook is exact: headings, distances and colors are written down without any error;
- the color of an evening is fully determined by the walks made since day 0. Nothing else plays a role: neither the date nor chance.

## Files

- `carnet.csv` (the notebook): columns `jour,cap,distance,teinte` (day, heading, distance, color). Day 0 is the evening of the departure (no walk that day). Then come days 1 to 20000.
- `suite.csv` (what follows): columns `jour,cap,distance`, for days 20001 to 20300. The walks of these days are known; the colors of these evenings were not written down.

## Task

Give the color of the sky on the evening of each day from 20001 to 20300.

## Answer format

A file `reponse.json`:

```json
{"teintes": {"20001": "jade", "20002": "ocre", "20003": "bleu"}}
```

One color per day, from 20001 to 20300, written as in the list above. The score counts the share of correct evenings.
