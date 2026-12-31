# Le carnet d'une bergère

Une bergère traverse une très grande plaine, plate et sans relief. Chaque jour, elle mène
son troupeau en ligne droite. Elle note le cap suivi, en degrés (0 = nord, 90 = est,
180 = sud, 270 = ouest), et la distance parcourue, en lieues. Chaque soir, elle note la
teinte du ciel, parmi sept : ambre, bleu, cendre, jade, lilas, ocre, rose.

On sait ceci :

- le carnet est exact : caps, distances et teintes sont notés sans aucune erreur ;
- la teinte d'un soir est entièrement déterminée par les marches faites depuis le jour 0.
  Rien d'autre n'intervient : ni la date, ni le hasard.

## Fichiers

- `carnet.csv` : colonnes `jour,cap,distance,teinte`. Le jour 0 est le soir du départ
  (pas de marche ce jour-là). Suivent les jours 1 à 20000.
- `suite.csv` : colonnes `jour,cap,distance`, pour les jours 20001 à 20300. Les marches
  de ces jours sont connues ; les teintes de ces soirs n'ont pas été notées.

## Ce qu'on demande

La teinte du ciel le soir de chacun des jours 20001 à 20300.

## Format de la réponse

Écris un fichier `reponse.json` :

```json
{"teintes": {"20001": "jade", "20002": "ocre", "20003": "bleu"}}
```

Une teinte par jour, de 20001 à 20300, écrite comme dans la liste ci-dessus. On compte la
part des soirs justes.
