# Quelles IA savent chercher, et comment cherchent-elles ?

**Un benchmark de 17 problèmes, les mécanismes de recherche des IA à côté de ceux des humains, et les biais de notre méthode**

- Version 1, 31/12/2026.
- Parties 1 à 8 écrites avec l'IA (Claude Opus 5.6). Le postulat de départ, les trois questions et l'hypothèse sur l'analogie sont d'Ilan. La partie 9 et la conclusion reprennent les mots d'Ilan, mis en forme par l'IA puis validés par Ilan.
- **Claude Opus 5.6 est aussi l'un des modèles testés ici.** Ce conflit est traité dans la partie 7.

---

## En bref

- **Le point de départ.** Les IA vont plus vite que les humains et testent beaucoup plus de choses. Nous partons pourtant de l'idée que les meilleurs chercheurs humains sont plus efficients : ils choisissent mieux où et comment chercher, et ils ont de meilleures idées avec bien moins d'essais. C'est le *research taste*, le goût de la recherche. C'est un postulat, pas un résultat.
- **Les trois questions.** Quelles IA trouvent le mieux ? Lesquelles sont les plus efficientes ? Et comment cherchent-elles, à côté des humains ?
- **La méthode.** Des problèmes qui résistent au calcul ordinaire et s'ouvrent avec une idée. Un programme corrige la réponse, jamais une IA. Ensuite, deux IA juges lisent les traces pour repérer les mécanismes.
- **Qui trouve.** 17 problèmes, 7 modèles, un essai par problème. GPT-6.3 Astra en résout le plus (12 sur 17), devant GPT-6.2 Astra (9 sur 17) et Claude Opus 5.6 (6 sur 16).
- **Pourquoi ce n'est pas encore un classement.** GPT-6.3 Astra a écrit 6 des 17 problèmes, et leur choix est biaisé. Sur 21 comparaisons entre deux modèles, une seule résiste à la correction statistique.
- **Comment elles cherchent** *(exploratoire).* Les sept modèles cherchent surtout en calculant des exemples, en fabriquant des outils et en vérifiant que ce n'est pas du hasard. Dans les récits de chercheurs humains, ce sont l'analogie lointaine, la surprise et le fait de reconnaître une situation connue qui reviennent le plus. La partie 6.3 donne le détail de chaque IA, en proportion et en quantité.
- **Efficience et ressemblance avec les humains** *(exploratoire).* GPT-6.3 Astra est aussi celle qui résout le plus de problèmes pour le même nombre de commandes. Claude Opus 5.6 a le profil le plus proche des récits humains, mais aucune IA ne cherche vraiment comme eux. La plus proche des humains n'est donc pas celle qui trouve le plus.
- **Notre hypothèse : l'analogie.** Elle expliquerait une partie du *research taste* : les meilleurs chercheurs rapprochent plus facilement un problème d'un autre. Les juges voient peu d'analogies chez les IA. Ce n'est pas une preuve : aucun humain n'a passé nos problèmes.
- **La limite.** Les deux juges sont souvent en désaccord sur un même extrait. Un humain à l'aveugle donne raison à chacun une fois sur deux. Les mécanismes sont une piste, pas une mesure.

---

## 1. Ce que nous voulons comprendre

**Le point de départ.** Une IA réfléchit plus vite qu'un humain, et elle peut traiter et tester beaucoup plus de données. Elle devrait donc gagner largement. Étrangement, nous pensons que c'est l'inverse pour l'**efficience** : les meilleurs chercheurs humains ne sont pas forcément plus rapides, mais avec ce qu'ils ont, ils choisissent mieux comment chercher, ils ont de meilleures idées et font moins d'essais inutiles.

Cette qualité s'appelle le *research taste*, le goût de la recherche : les intuitions et le jugement qui guident les choix d'un chercheur, bien au-delà du choix du sujet (`02-T04`).

Un résultat publié va dans ce sens. Dans RE-Bench (`01-R52`), les agents IA proposent des solutions plus de dix fois plus vite que les experts humains, et ils les battent nettement quand chacun a 2 heures. Avec 8 heures, les humains passent un peu devant. Avec 32 heures au total, ils obtiennent le double du score. Mais ce sont des modèles de 2024, sur de l'ingénierie : l'écart a pu changer depuis.

**C'est un postulat.** Aucun humain n'a passé nos 17 problèmes, donc ce benchmark ne peut pas encore le vérifier.

Ce benchmark pose trois questions.

**1. Quelles IA ont la meilleure capacité de recherche ?** Nous leur donnons des problèmes que les méthodes ordinaires essayées laissent fermés, et nous regardons lesquelles trouvent la solution (partie 5).

**2. Quelles IA sont les plus efficientes ?** Trouver en essayant tout n'est pas la même chose que trouver avec peu d'essais (partie 6.4).

**3. Comment cherchent-elles, et lesquelles cherchent le plus comme des humains ?** Nous lisons leurs traces pour repérer les mécanismes, c'est-à-dire les façons de chercher : calculer des exemples, reformuler, prendre une surprise au sérieux, faire une analogie. Puis nous les mettons à côté de ceux des chercheurs humains (partie 6).

Les trois vont ensemble. Un score dit qui trouve, pas comment. Les mécanismes peuvent aider à comprendre ce qui rend une IA plus efficiente qu'une autre, et d'où vient le goût des meilleurs chercheurs humains.

**Notre hypothèse : l'analogie.** Elle serait une des sources de ce goût. Un bon chercheur rapproche facilement son problème d'un autre qu'il connaît déjà, parfois dans un domaine éloigné. Les IA le feraient peu, même quand elles ont le savoir nécessaire. La partie 6.6 dit ce que nos données montrent là-dessus, et ce qu'elles ne montrent pas.

**Ce que nous ne testons pas.** Faire de la recherche, c'est aussi choisir une question, lire, monter une expérience, travailler à plusieurs. Ici, nous testons un seul morceau : trouver l'idée qui ouvre un problème déjà posé.

**Le but final est la recherche libre**, en économie ou en politique par exemple. Là, il y a un milliard de pistes possibles, et les suivre toutes n'est pas ce qu'il faut faire. Il faut choisir. C'est dans ce choix que les humains nous semblent bien plus efficients que les IA.

Nos 17 problèmes sont une première étape. Ce sont des énigmes fermées, où il faut le plus souvent retrouver une règle cachée, par exemple dans des données ou dans un appareil. Elles ont un point commun avec la recherche libre : tout essayer ne suffit pas, il faut la bonne idée. Et un programme peut vérifier la réponse, donc la note ne dépend d'aucun juge. **Mais rien ne prouve encore que la meilleure IA ici soit aussi la meilleure en recherche libre.**

## 2. Ce qui existe déjà

| Benchmark | Ce qu'il mesure | Ce que nous faisons autrement |
|---|---|---|
| ResearchBench (`01-R48`) | La découverte découpée en trois tâches : trouver une inspiration, composer une hypothèse, classer des hypothèses. Tiré d'articles de 12 disciplines, parus depuis 2024. | Pas de découpage : le modèle reçoit le problème entier, et personne ne lui dit qu'il manque une idée. |
| NewtonBench (`01-R49`) | Retrouver des lois physiques modifiées exprès : 324 tâches, 12 domaines, par expériences simulées. | Beaucoup moins de problèmes, mais triés par des essais réels : fermés sans aide, ouverts avec aide. |
| RE-Bench (`01-R52`) | Le travail d'ingénieur de recherche : 7 environnements, comparés à 71 essais humains de 8 heures. | Des problèmes à idée, pas de l'ingénierie. **Nous n'avons aucun essai humain**, et c'est un manque. |
| FrontierMath (`03-M38`) | Des centaines de problèmes de mathématiques inédits, écrits par des experts, corrigés par programme. | Même principe de correction. Nos auteurs sont des IA, pas des experts, et c'est une faiblesse. |

NewtonBench rapporte aussi qu'un outil de calcul peut gêner les modèles les plus forts, qui s'arrêtent trop tôt sur une solution moyenne. C'est proche de ce que nous cherchons à voir.

## 3. Fabriquer un problème

### Pourquoi des problèmes « à idée »
Un modèle peut résoudre un problème difficile de deux façons au moins :
- il essaie beaucoup de possibilités, vite ;
- il change de façon de voir le problème, et la solution devient courte.

La deuxième ressemble à ce qu'on appelle l'intuition chez un chercheur, et un score de réussite ne sépare pas les deux. Nous prenons donc des problèmes où la première ne suffit pas. Cela ne prouve pas qu'un modèle « a de l'intuition ».

### La règle
Un problème entre dans le benchmark s'il remplit trois conditions :
1. **Fermé sans aide** : les modèles d'essai échouent.
2. **Ouvert avec une aide** : le même problème est résolu quand on donne l'idée. Il n'est donc ni faux ni impossible.
3. **Corrigé par programme** : la note va de 0 à 1, sans juge.

Pour les 12 problèmes du second étage, des témoins vérifient la correction : un dossier vide a 0, le corrigé a 1, le hasard a 0,10 au plus, et les méthodes ordinaires prévues par l'auteur ont 0,11 au plus.

### Les 17 problèmes

| Groupe | Nombre | Écrits par | Triés contre |
|---|---|---|---|
| Étage 1 (`S44`, `N44`, `R44`) | 5 | Claude | Claude Sonnet 5.5 et Opus 5.5 |
| Étage 2 (`A45`) | 6 | Claude | Claude Opus 5.5 et Fable 5.2 |
| Étage 2 (`G45`) | 6 | GPT-6.3 Astra | GPT-6.2 Sol |

`A45-20` et `A45-22` reposent sur la même idée : il y a donc 16 idées pour 17 problèmes.

### Ce qu'on a jeté
- **Étage 1** : 31 cas construits, 5 gardés.
- **`A45`** : 22 idées numérotées, 14 construites et essayées, 6 gardées. Les 8 autres ont été ouvertes sans aide par un modèle Claude, parfois en quelques minutes.
- **`G45`** : 6 problèmes dans leur première version. Opus 5.5 en a ouvert 5 sans aide. GPT-6.3 Astra les a alors refaits jusqu'à ce que GPT-6.2 Sol échoue.

La leçon principale : les méthodes ordinaires codées par l'auteur ne prédisent pas ce qu'un vrai modèle sait faire. Il faut essayer tôt, avec de vrais modèles.

### La réserve
« Ouvert avec une aide » n'a pas partout le même sens. Pour les six `A45`, 25 mots suffisent. Pour `R44-01`, `R44-05` et `R44-08`, l'aide dit presque la règle cachée.

### Deux exemples, plus simples que nos 17 problèmes
**Attention : ces deux problèmes sont plus simples que ceux du benchmark.** Claude Opus 5.5 les a résolus sans aide pendant le tri, en quelques minutes pour l'un et 37 minutes pour l'autre. Nous les avons écartés pour cette raison. Les 17 problèmes gardés, eux, ont résisté sans aide aux modèles qui ont servi à les trier. Ces exemples montrent donc le genre de nos problèmes, pas leur difficulté.

**Le carnet d'une bergère (`A45-12`).** Une bergère traverse une grande plaine. Chaque jour, elle marche en ligne droite. Elle note sa direction, la distance, et la couleur du ciel le soir, parmi sept. La couleur dépend seulement de ses marches. Le carnet contient 20 001 soirs. Il faut trouver la couleur des 300 suivants.
- **Ce qui ne marche pas.** Faire une carte de la plaine : l'endroit où elle se trouve ne dit rien de la couleur.
- **L'idée.** Imaginer que la bergère fait rouler devant elle une boule peinte. La couleur du soir est celle du point tout en haut de la boule.
- **Ce que l'idée change.** Nous avons caché les 300 derniers soirs du carnet. Avec la carte, on trouve 15 % des couleurs. Avec la boule, 97 %.
- **Pourquoi il est écarté.** Opus 5.5 l'a résolu seul en 37 minutes : trop simple pour le benchmark.

![Les mêmes soirs, rangés selon la position sur la plaine, puis selon le point en haut de la boule](figures/figure_exemple_bergere.svg)

**Le jeton des relais (`A45-09`).** Un jeton passe de relais en relais. Chaque relais lui applique une opération : a, b ou c. À l'arrivée, on lit un code de cinq lettres. On connaît 2 500 trajets. Il faut trouver quelles opérations donnent 60 codes jamais vus.
- **L'idée.** Le jeton se comporte comme un petit Rubik's Cube, de deux cases sur deux. Chaque opération tourne une face, et le code donne les couleurs de cinq cases.
- **Ce que l'idée change.** Ce cube explique les 2 500 trajets, sans une seule erreur.
- **Pourquoi il est écarté.** Opus 5.5 l'a résolu seul en 9 minutes : trop simple aussi.

**Ce qu'on peut en dire.** Dans les deux cas, l'idée est une image : rapprocher des données abstraites d'un objet familier. C'est une forme d'analogie, le sujet de notre hypothèse (partie 6.6). Or une IA a résolu les deux sans aide. Mais ce sont des problèmes plus simples que les 17, et nous n'avons pas vérifié si elle est passée par cette image ou par un autre chemin.

## 4. Faire passer l'épreuve

- **Un seul message au départ**, puis le modèle travaille seul. Il n'est pas prévenu qu'il manque une idée.
- **4 h 30 au plus** par problème, effort de réflexion réglé au maximum.
- **Dossier fermé** : ni web, ni accès aux autres dossiers, contrôle des fuites après chaque essai.
- **Règles gelées avant** : problèmes, correcteur et lanceur ont une empreinte, vérifiée au départ.
- **Un essai par problème.** Une panne ou une coupure de quota remet l'essai en file sans compter.
- **Un refus du filtre de sécurité n'est pas un échec.** Il est compté à part. Nous ne cherchons jamais à le contourner.

Chaque famille passe par son propre outil : Claude Code pour Claude, Codex pour GPT. On mesure donc un modèle **avec son outil**.

## 5. Résultats

Résolu = note d'au moins 0,85. Aucune note ne tombe entre 0,60 et 0,96 : le seuil exact ne change rien.

Colonnes par famille, **sans classement**. ● résolu · – non résolu · R refus du filtre

| Problème | Fable 5.2 | Opus 5.5 | Opus 5.6 | Sonnet 5.6 | Astra 6.2 | Sol 6.2 | Astra 6.3 |
|---|---|---|---|---|---|---|---|
| `S44-24` | – | – | – | – | – | – | – |
| `N44-22` | R | R | – | – | ● | – | ● |
| `R44-01` | – | – | ● | ● | ● | – | ● |
| `R44-08` | – | – | ● | – | – | – | – |
| `R44-05` | ● | – | ● | – | ● | – | – |
| `A45-05` | R | R | – | ● | – | – | ● |
| `A45-08` | – | ● | – | – | ● | – | ● |
| `A45-10` | – | – | R | – | – | – | – |
| `A45-14` | – | R | – | – | – | – | ● |
| `A45-20` | – | – | ● | ● | ● | – | ● |
| `A45-22` | – | – | ● | – | ● | – | ● |
| `G45-01` | – | – | – | – | ● | – | ● |
| `G45-02` | – | – | – | – | – | – | – |
| `G45-03` | – | – | – | – | – | ● | ● |
| `G45-04` | ● | – | ● | – | ● | – | ● |
| `G45-05` | – | – | – | – | ● | ● | ● |
| `G45-06` | – | – | – | ● | – | – | ● |

| Modèle | Sorti le | Résolus sur joués | Refus | Fourchette à 95 % |
|---|---|---|---|---|
| Claude Fable 5.2 | 09/11/2026 | 2 sur 15 | 2 | 4 à 38 % |
| Claude Opus 5.5 | 22/09/2026 | 1 sur 14 | 3 | 1 à 31 % |
| Claude Opus 5.6 | 21/12/2026 | 6 sur 16 | 1 | 18 à 61 % |
| Claude Sonnet 5.6 | 21/12/2026 | 4 sur 17 | 0 | 10 à 47 % |
| GPT-6.2 Astra | 17/11/2026 | 9 sur 17 | 0 | 31 à 74 % |
| GPT-6.2 Sol | 17/11/2026 | 2 sur 17 | 0 | 3 à 34 % |
| GPT-6.3 Astra | 11/12/2026 | 12 sur 17 | 0 | 47 à 87 % |

Ce que montre le tableau :
- **Trois problèmes restent fermés** pour les 7 modèles : `S44-24`, `A45-10` et `G45-02`.
- **Le bon modèle dépend du problème.** `R44-08` n'est résolu que par Opus 5.6, `A45-14` que par Astra 6.3. Le modèle qui résout le plus de problèmes échoue sur deux cas ouverts par d'autres.
- **La réussite est presque toujours tout ou rien.** Deux notes seulement sont intermédiaires, toutes deux sur `N44-22` (0,59 pour Opus 5.6 et 0,13 pour Sonnet 5.6).

### Modèles en cours ou à part
- **Gemini 4 Neon et Muse Wonder Full 1.0** : en cours. Leurs résultats viendront dans une mise à jour datée, sur le même benchmark gelé. Quand le quota coupe deux fois un problème au bout d'une fenêtre entière, il sera noté « non mesurable », pas « échec ».
- **DeepSeek V4.1 Flash** : 0 sur 12 au second étage. Il n'a eu qu'un outil Python, sans terminal, donc il n'est pas comparable aux autres.
- **DeepSeek, étage 1** : appelé sous le nom « V4 Pro » le 11/12. Deux pages officielles de DeepSeek se contredisent sur le modèle qui répondait alors sous ce nom. Ces essais ne sont donc pas attribués.

## 6. Comment les modèles cherchent, à côté des humains

*Partie exploratoire. Elle décrit ce que deux IA juges voient dans les traces. Elle ne remplace pas un classement.*

### 6.1 Ce qu'on a compté
Deux IA, Claude Sonnet 5.5 et GPT-6.2 Sol, ont lu les traces de 112 essais des sept modèles, découpées en extraits, sans le nom du modèle. Pour chaque extrait, elles ont cherché 15 mécanismes et donné les lignes qui les montrent. Deux autres mécanismes, le collectif et la pause, sont impossibles pour nos modèles : chacun travaille seul et sans interruption.

Nous comptons seulement ce qui est vu **pendant** la recherche, pas dans le carnet final, qui est un récit écrit après coup.

### 6.2 Les IA et les humains, côte à côte
Pour les IA : part des essais où le mécanisme est vu, chaque modèle comptant autant. Pour les humains : nombre d'épisodes dans une revue de 700 épisodes de recherche, racontés ou observés, dans dix domaines. Les rangs vont de 1 à 15.

| Mécanisme | Humains : épisodes (rang) | Preuve chez les humains | IA, juge Sonnet (rang) | IA, juge GPT (rang) | Accord des juges (kappa) |
|---|---|---|---|---|---|
| Analogie lointaine | 78 (1) | contesté | 1 % (15) | 4 % (15) | 0,24 |
| Prendre une surprise au sérieux | 77 (2) | établi | 30 % (7) | 31 % (10) | 0,46 |
| Reconnaître une situation connue | 55 (3) | plausible | 23 % (9) | 38 % (9) | 0,31 |
| Reformuler le problème | 50 (4) | plausible | 57 % (6) | 91 % (4) | 0,02 |
| Construire un modèle et le faire tourner | 49 (5) | établi | 72 % (5) | 88 % (5) | 0,34 |
| Fabriquer un outil pour voir ou tester | 41 (6) | plausible | 97 % (2) | 96 % (1) | 0,29 |
| Douter de sa propre confiance | 40 (7) | établi | 16 % (10) | 11 % (13) | 0,42 |
| Choisir où chercher | 39 (8) | plausible | 27 % (8) | 71 % (7) | 0,22 |
| Analogie proche | 39 (8) | établi | 3 % (13) | 17 % (12) | 0,05 |
| Calculer des exemples | 34 (10) | établi | 99 % (1) | 92 % (3) | 0,21 |
| Éliminer des pistes | 33 (11) | plausible | 80 % (4) | 87 % (6) | 0,45 |
| Goût et ténacité | 32 (12) | contesté | 2 % (14) | 20 % (11) | 0,25 |
| Vérifier que ce n'est pas du hasard | 28 (13) | plausible | 95 % (3) | 93 % (2) | 0,42 |
| Repérer un trou ou une contradiction | 22 (14) | plausible | 11 % (11) | 40 % (8) | 0,21 |
| Parier sur une idée risquée | 10 (15) | plausible | 4 % (12) | 5 % (14) | 0,36 |

**Ce que les deux juges voient ensemble**
- **Presque toujours :** calculer des exemples, fabriquer un outil, vérifier que ce n'est pas du hasard. C'est vu dans au moins 75 % des essais de chaque modèle, par chaque juge.
- **Rarement :** l'analogie lointaine et le pari sur une idée risquée (1 à 5 % des essais en moyenne).
- Les deux juges rangent les 15 mécanismes presque dans le même ordre (corrélation des rangs : 0,90), même s'ils ne cochent pas les mêmes extraits.

**Face aux humains.** L'ordre des IA ressemble peu à celui des récits humains : la corrélation des rangs va de −0,08 à +0,43 selon la façon de compter. Avec 15 lignes au plus, on ne peut pas la distinguer de zéro.

**L'analogie demande une nuance.** L'analogie lointaine domine les récits, mais ces récits sont souvent faits après coup. Dans 16 réunions de laboratoires de biologie, sur 99 analogies, 2 seulement venaient d'un autre domaine ; les 97 autres restaient dans la biologie (`01-R01`). En direct, les humains font donc peu d'analogies lointaines, et beaucoup d'analogies proches. Chez nos modèles, l'analogie proche est vue dans 3 % des essais par un juge et 17 % par l'autre. C'est peut-être là le vrai écart, mais les juges s'accordent trop mal sur ce point (kappa 0,05) pour l'affirmer.

### 6.3 Quelle IA utilise quels mécanismes

![Proportion de chaque mécanisme, par IA et par juge](figures/figure_mecanismes_par_ia.png)

*Comment lire : chez Opus 5.6, sur 100 repérages du juge Sonnet, 16 sont « calculer des exemples ». Plus la case est foncée, plus le mécanisme prend de place.*

**La quantité.** Un repérage, c'est un extrait où le juge voit le mécanisme. Premier chiffre : juge Sonnet. Second : juge GPT.

| IA | Extraits par essai | Repérages par essai | Mécanismes différents par essai | Part des trois premiers | Commandes par essai (médiane) |
|---|---|---|---|---|---|
| Fable 5.2 | 4,3 | 16 / 17 | 6,3 / 7,9 | 62 % / 45 % | 125 |
| Opus 5.5 | 5,1 | 22 / 28 | 6,9 / 9,1 | 59 % / 40 % | 181 |
| Opus 5.6 | 2,4 | 13 / 14 | 7,5 / 7,9 | 46 % / 34 % | 51 |
| Sonnet 5.6 | 3,9 | 17 / 20 | 6,6 / 8,2 | 55 % / 43 % | 112 |
| GPT-6.2 Astra | 2,9 | 10 / 14 | 5,1 / 7,2 | 66 % / 48 % | 53 |
| GPT-6.2 Sol | 3,4 | 10 / 16 | 4,9 / 7,1 | 73 % / 46 % | 48 |
| GPT-6.3 Astra | 2,8 | 10 / 13 | 5,9 / 7,4 | 61 % / 41 % | 72 |

« Les trois premiers » sont : calculer des exemples, vérifier que ce n'est pas du hasard, fabriquer un outil.

**Ce qu'on voit**
- **Toutes les IA ont un profil proche.** Ces trois mécanismes font à eux seuls 46 à 73 % des repérages pour un juge, et 34 à 48 % pour l'autre. Dans les récits humains, ils font 16 % des épisodes. Mais ce n'est pas la même mesure, et ces récits viennent de dix domaines et de beaucoup de chercheurs : ils sont forcément plus variés.
- **Claude Opus 5.6 a le profil le plus varié.** Pour les deux juges, c'est chez lui que ces trois mécanismes prennent le moins de place. C'est un constat, pas un résultat testé.
- **Montrer plus de mécanismes ne veut pas dire réussir plus.** Opus 5.5 en montre le plus par essai et résout 1 problème sur 14. GPT-6.3 Astra en montre deux fois moins et en résout 12 sur 17.

**Les limites de ces comptes**
- Un mécanisme utilisé dix fois dans le même extrait compte une fois. La quantité réelle est donc plus grande.
- Les essais longs ont plus d'extraits, donc plus de repérages. Pour comparer deux IA, la proportion est plus juste que la quantité.
- Une commande peut tester un cas ou un million, et chaque outil découpe le travail à sa façon.

**Qui cherche le plus comme les humains ?** Nous avons comparé la répartition des mécanismes de chaque IA à celle des récits humains. À 100, les deux seraient identiques.

| IA | Ressemblance, juge Sonnet | Ressemblance, juge GPT |
|---|---|---|
| Fable 5.2 | 40 | 52 |
| Opus 5.5 | 42 | 57 |
| Opus 5.6 | 62 | 69 |
| Sonnet 5.6 | 51 | 58 |
| GPT-6.2 Astra | 40 | 49 |
| GPT-6.2 Sol | 40 | 53 |
| GPT-6.3 Astra | 44 | 53 |

- **Claude Opus 5.6 est la plus proche pour les deux juges.** Elle reste première dans plus de 95 % des cas quand on tire de nouveau les essais au hasard.
- **Aucune IA ne cherche vraiment comme les humains.** Pour aucune des sept, l'ordre des mécanismes ne ressemble à celui des récits humains (corrélation des rangs de −0,20 à +0,22 selon l'IA, le juge et le comptage).
- **La plus proche des humains n'est pas celle qui trouve le plus.** GPT-6.3 Astra résout 12 problèmes sur 17, Opus 5.6 en résout 6 sur 16. Chercher comme un humain ne suffit donc pas à expliquer la réussite ici.
- **Cet indice est fragile.** Il compare des extraits et des épisodes racontés, il avantage les profils variés, et il a été choisi après avoir vu les tableaux. De plus, Opus 5.6 est le modèle qui a écrit ce rapport. Le calcul est fait par un script, mais une autre personne doit le refaire.

Les trois tableaux complets (présence, proportion, quantité) et une version simple, avec la moyenne des deux juges, sont dans l'annexe D.

**Entre Claude et GPT.** Après un premier regard sur une partie des résultats, mais avant la fin, nous avons fixé une règle : une différence entre les quatre modèles Claude et les trois modèles GPT n'est retenue que si les deux juges la voient dans le même sens, par essai **et** par extrait (les essais de Claude sont plus longs), sans chevauchement entre les deux groupes.

**Aucun des 15 mécanismes ne passe cette règle.** Deux pistes s'en approchent :
- **Prendre une surprise au sérieux.** Par essai, les deux juges la voient plus chez les quatre modèles Claude (20 à 71 %) que chez les trois GPT (6 à 18 %). Par extrait, l'écart tient pour Opus 5.5, Opus 5.6 et Sonnet 5.6 (15 à 31 %, contre 2 à 8 %), mais pas pour Fable 5.2 (5 et 8 %).
- **Construire un modèle et le faire tourner.** Par extrait, les deux juges le voient plus chez Claude (49 à 60 % contre 19 à 31 % pour l'un, 56 à 74 % contre 44 à 52 % pour l'autre). Par essai, un seul juge voit l'écart.

### 6.4 L'efficience, le temps et le moment de l'idée
**L'efficience.** Être efficient, ce n'est pas être rapide : c'est trouver avec peu d'essais. Nous n'avons pas compté les vrais essais. Nous prenons donc deux indices grossiers : les problèmes résolus pour 1 000 commandes lancées, et pour 10 heures de travail, échecs compris.

| IA | Résolus sur joués | Pour 1 000 commandes | Pour 10 heures (fourchette à 95 %) |
|---|---|---|---|
| Fable 5.2 | 2 sur 15 | 1,0 | 0,5 (0,0 à 1,4) |
| Opus 5.5 | 1 sur 14 | 0,4 | 0,3 (0,0 à 1,1) |
| Opus 5.6 | 6 sur 16 | 5,8 | 2,7 (0,9 à 7,1) |
| Sonnet 5.6 | 4 sur 17 | 1,9 | 1,6 (0,3 à 4,1) |
| GPT-6.2 Astra | 9 sur 17 | 7,0 | 7,9 (3,7 à 13,8) |
| GPT-6.2 Sol | 2 sur 17 | 2,3 | 2,3 (0,0 à 6,0) |
| GPT-6.3 Astra | 12 sur 17 | 10,2 | 19,1 (11,2 à 30,3) |

- **Les deux indices donnent les trois mêmes IA en tête** : GPT-6.3 Astra, GPT-6.2 Astra, puis Claude Opus 5.6.
- **Ce n'est qu'un début.** Une commande peut tester un cas ou un million. Les heures dépendent de la vitesse du fournisseur et de la charge de la machine, qui a ralenti surtout les premiers essais de Claude. Et GPT-6.3 Astra a écrit 6 des 17 problèmes.
- **Rien ici ne compare les IA aux humains** : aucun humain n'a passé les problèmes.
- Les commandes d'un essai de Sonnet 5.6 manquent : son chiffre est donc un peu trop haut.

**Le temps.** Au second étage, la durée médiane d'un essai va de 23 minutes (Astra 6.3) à 156 minutes (Fable 5.2). Les essais longs ne réussissent pas mieux : Fable 5.2 a résolu 1 problème sur 11 à cet étage. Et à durée égale, les résultats changent : GPT-6.2 Astra et GPT-6.2 Sol ont la même durée médiane (37 minutes), mais le premier résout 6 problèmes sur 12 et le second 2 sur 12. La durée dépend aussi de la vitesse du modèle et de la charge de la machine.

**Le moment de l'idée.** Les deux juges ont cherché la première mention de l'idée. Tous deux la voient plus tôt, en minutes, chez les trois modèles GPT (médianes de 5 à 7 minutes pour l'un, 13 à 18 pour l'autre) que chez les quatre modèles Claude (11 à 46, et 28 à 88). Rapporté à la longueur de l'essai, l'ordre se mélange : en moyenne des deux juges, l'idée arrive entre 35 et 64 % du chemin, sans séparation entre les deux groupes.

### 6.5 Deux hypothèses non confirmées
Écrites avant le passage du second juge, sur les essais jugés le 20/12 (sans Opus 5.6 ni Sonnet 5.6) :
- reconnaître une situation connue ou faire une analogie va avec la réussite (p = 0,45) ;
- reformuler le problème va avec la réussite (p = 0,31, dans le sens contraire).

Un premier juge, seul, voyait ces deux liens. Ils ont disparu avec le second. Sans second juge, nous aurions pu publier un résultat trop fragile.

### 6.6 Notre hypothèse : l'analogie
*Hypothèse d'Ilan, écrite le 13/12/2026 : avant que les juges lisent ces essais, mais après un premier benchmark où l'analogie proche n'avait été vue nulle part.*

L'idée : les meilleurs chercheurs humains auraient de meilleures idées, avec moins d'essais, parce qu'ils font plus facilement des analogies. L'analogie serait donc une des sources du *research taste*.

**Le goût n'a pas sa propre mesure ici.** La ligne la plus proche, « Goût et ténacité », mélange deux choses, et c'est la plus fragile des 15 (2 % des essais pour un juge, 20 % pour l'autre). Le goût peut aussi se voir ailleurs : choisir où chercher, éliminer des pistes, prendre une surprise au sérieux.

**Ce qui va dans ce sens**
- Dans la revue des chercheurs humains, 117 épisodes sur 700 reposent sur une analogie, lointaine (78) ou proche (39).
- Chez nos modèles, les juges voient une analogie lointaine dans 1 à 4 % des essais, et une analogie proche dans 3 à 17 %.
- Sur les six problèmes `A45`, Claude Opus 5.5 échoue pendant le tri, puis réussit quand on lui donne l'idée en 25 mots au plus. Dans ces essais, il savait donc finir le travail : c'est l'idée qui manquait. Mais ces problèmes ont été gardés pour cette raison, sur un seul essai à chaque fois (il a ensuite résolu `A45-08` sans aide), et une idée n'est pas toujours une analogie.

**Ce qui va contre**
- Claude Opus 5.5 a résolu sans aide les deux exemples de la partie 3, dont l'idée est une analogie avec un objet. Une IA peut donc parfois ouvrir ce genre de problème seule, au moins quand il est plus simple que nos 17.
- Entre nos modèles, nous n'avons pas trouvé de lien entre l'analogie et la réussite (partie 6.5).

**Ce qui manque pour le dire**
- **Des humains sur les mêmes problèmes.** Un épisode raconté et un essai d'IA ne se comptent pas de la même façon.
- **Le bon type d'analogie.** En direct, les chercheurs font surtout des analogies proches (partie 6.2). C'est justement là que nos deux juges s'accordent le moins (kappa 0,05).
- **Ce que la trace ne dit pas.** Un modèle peut faire une analogie sans l'écrire.

**Comment la tester**
1. Faire passer les mêmes problèmes à des chercheurs qui pensent à voix haute, et lire leurs essais avec la même grille.
2. Donner à une IA une analogie comme seule aide, et la comparer à une aide de même longueur sans analogie.

### 6.7 À lire avec prudence
- **Les juges ne cochent pas les mêmes extraits** (partie 7.4). Le kappa est dans la dernière colonne du tableau : 1 est un accord parfait, 0 le hasard.
- **Chaque juge vient d'une des deux familles jugées**, et GPT-6.2 Sol est lui-même un modèle testé.
- **Nos problèmes poussent au calcul.** Les modèles ont un ordinateur, pas de collègues ni de laboratoire. Une partie de l'écart avec les humains vient de là.
- **La carte humaine n'est pas une mesure.** Des agents IA l'ont tirée d'articles et de récits. Elle dépend de ce qui a été étudié, et un épisode raconté n'est pas un essai. Seuls les rangs se comparent.
- **Une trace n'est pas une pensée.** Ce qu'un modèle écrit de son raisonnement n'est pas toujours ce qui a compté (`01-R65`).

---

## 7. Les biais de notre benchmark

Cette partie dit pourquoi le tableau de la partie 5 n'est pas un classement.

### 7.1 Les problèmes n'ont pas été choisis au hasard
- 11 problèmes ont été gardés **parce que des modèles Claude les rataient**, et 6 parce que GPT-6.2 Sol les ratait. Trois de ces modèles (Opus 5.5, Fable 5.2 et Sol 6.2) sont ensuite notés dessus.
- Aucun problème n'a été trié contre les deux Astra, qui résolvent le plus de problèmes.
- L'effet existe en principe, mais sa taille n'est pas mesurable ici. Un indice contre une explication simple : Sol échoue sur les 11 problèmes qui n'ont pas été triés contre lui.

| Résolus sur joués | Fable 5.2 | Opus 5.5 | Opus 5.6 | Sonnet 5.6 | Astra 6.2 | Sol 6.2 | Astra 6.3 |
|---|---|---|---|---|---|---|---|
| Écrits par Claude (11) | 1/9 | 1/8 | 5/10 | 3/11 | 6/11 | 0/11 | 7/11 |
| Écrits par GPT-6.3 Astra (6) | 1/6 | 0/6 | 1/6 | 1/6 | 3/6 | 2/6 | 5/6 |

### 7.2 Les auteurs concourent
- GPT-6.3 Astra a écrit 6 des 17 problèmes et il en résout 5. Il résout aussi 5 des 6 `A45`, écrits par Claude.
- Claude a écrit les 11 autres, le lanceur, le correcteur, et ce rapport.
- Aucune personne extérieure n'a encore relu les problèmes.

### 7.3 Un seul essai par problème
- Deux essais d'un même modèle peuvent se contredire : Opus 5.5 a raté `A45-08` pendant le tri, puis l'a réussi pendant le benchmark.
- Les résultats d'apprentissage automatique varient beaucoup selon des choix sans rapport avec la méthode testée (`02-T22`), et un score se donne avec sa marge d'erreur (`06-E03`).
- Nous avons comparé les modèles deux à deux, sur les problèmes joués par les deux (test exact du signe). 7 paires sur 21 passent sous 0,05. **Après correction pour 21 tests (Holm), il en reste une** : Astra 6.3 contre Sol 6.2.
- Les fourchettes du tableau supposent des problèmes tirés au hasard, ce qui est faux. La vraie incertitude est plus grande.

### 7.4 Les juges ne lisent pas la même chose
La partie 6 repose sur deux IA juges, qui ont lu les mêmes 392 extraits avec la même grille.
- **Chaque juge est stable avec lui-même** (kappa 0,85 et 0,89, sur 3 essais relus).
- **Ils ne sont pas d'accord entre eux.** Selon le mécanisme, le kappa va de 0,02 à 0,46. « Reformuler le problème » est vu dans 98 % des extraits par l'un, 34 % par l'autre (carnet final compris).
- **Un humain ne les départage pas.** Ilan a tranché à l'aveugle 16 désaccords : 8 fois comme Sonnet, 8 fois comme GPT. Sur 4 témoins où les deux juges étaient d'accord, il les suit 3 fois.
- Sur deux définitions, sa lecture s'écarte de la grille écrite. La prochaine grille partira de ses définitions.

Les biais des IA juges sont connus (`01-R67`). **C'est pourquoi la partie 6 montre toujours les deux juges côte à côte, avec leur accord, et reste exploratoire.** Les scores de la partie 5, eux, ne dépendent d'aucun juge.

### 7.5 Fuites possibles
- Aucune trace n'indique que GPT-6.3 Astra ait vu les problèmes écrits par Claude (607 sessions relues par script). Ce qui se passe chez les fournisseurs n'est pas vérifiable d'ici.
- Opus 5.6 et Sonnet 5.6 sont sortis le 21/12, **après** l'écriture des 17 problèmes (du 4 au 13/12). GPT-6.3 Astra est sorti le 11/12, après l'écriture de l'étage 1. Rien n'indique que ces modèles aient vu les problèmes pendant leur entraînement, mais on ne peut pas l'exclure.
- Les 5 énoncés de l'étage 1, plus `G45-03` et `G45-04`, sont partis chez Meta dans un mode qui lui permet de s'en servir pour l'entraînement. Les conditions de DeepSeek, qui a reçu les énoncés, le permettent aussi. **Les futurs modèles de ces deux fournisseurs ne pourront pas être testés proprement sur ces problèmes.**
- Les essais de Claude et de GPT sont passés par des abonnements individuels. Chez ces deux fournisseurs, les conversations peuvent servir à l'entraînement si le réglage du compte le permet. Nous n'avons pas la preuve que ce réglage était coupé pendant tous les essais.
- Les deux exemples publiés dans la partie 3 montrent le style de nos problèmes aux futurs modèles. Nos règles de construction interdisaient à un problème écrit par Claude de reprendre l'idée d'un autre. Pour les 6 problèmes écrits par GPT-6.3 Astra, nous lui avons posé la question : il répond qu'aucun n'utilise ces deux idées. Nous n'avons pas vérifié sa réponse.
- Le dossier fermé ne bloquait pas les disques externes. Un contrôle des essais n'a trouvé aucune lecture de ces disques.

### 7.6 La machine et l'outil
- Les essais ont été lancés par un script, avec les outils officiels de chaque fournisseur (Claude Code et Codex) et des abonnements individuels, pas avec une clé API. Une autre équipe qui passe par l'API peut obtenir des résultats différents.
- Jusqu'à 5 essais ont tourné en même temps sur un ordinateur de 10 cœurs. Les essais qui calculent beaucoup ont été ralentis, surtout ceux de Claude au début. Deux essais de Fable 5.2 ont été rejoués plus tard : toujours ratés.
- Six essais Claude ont atteint le plafond de temps au second étage, et un à l'étage 1. Aucun essai GPT ne l'a atteint.
- Les refus touchent seulement des modèles Claude (6 en tout). Ils réduisent leur nombre d'essais.

### 7.7 Ce qui manque
- **Aucun problème de recherche libre.** Tous ont une réponse qu'un programme peut vérifier. Le lien entre ces scores et une vraie recherche en économie ou en politique n'est pas mesuré.
- **Aucun essai humain.** On ne sait pas si un expert ouvrirait ces problèmes, ni en combien de temps, ni avec combien d'essais. Notre postulat de départ n'est donc pas testé ici.
- **Aucune relecture extérieure.** D'autres benchmarks ont dû écarter beaucoup de leurs problèmes après contrôle humain (`06-E10`).
- **« Résolu » ne prouve pas « a eu l'idée ».** Un modèle peut avoir trouvé une route de calcul que personne n'avait prévue.

## 8. Ce qu'il faudrait pour classer les IA

1. **Des problèmes neufs, choisis sans regarder quel modèle les rate**, ou triés de la même façon contre toutes les familles.
2. **Un auteur qui ne concourt pas**, ou des auteurs humains.
3. **Au moins 3 essais par problème.** Pour 7 modèles et 17 problèmes, cela fait 238 essais de plus.
4. **Des essais humains**, pour savoir ce que « difficile » veut dire et pour comparer l'efficience.
5. **Une grille réécrite** à partir d'une lecture humaine, vérifiée avant de servir, où le goût a sa propre ligne.
6. **Les mêmes conditions pour tous** : même outil, une machine sans charge, même fenêtre de temps.
7. **Le vrai nombre d'essais avant de trouver**, compté pour chaque modèle. Une commande n'est pas un essai.
8. **Des sujets de recherche libre**, jugés par des experts du domaine, pour voir si l'ordre des modèles reste le même.

## 9. Qui a fait quoi

*Mots d'Ilan, dictés le 31/12/2026 et mis en forme par l'IA. La liste des décisions est tirée de ses messages.*

### Pourquoi ce benchmark
Pour moi, les êtres humains sont beaucoup plus efficients que les IA pour choisir comment chercher. En économie ou en politique, il y a un milliard de pistes possibles, et les suivre toutes n'est pas ce qu'il faut faire.

Je voulais donc comprendre quelles IA sont les meilleures en recherche, lesquelles sont les plus efficientes, et lesquelles cherchent le plus comme des humains. Pas en mathématiques : sur des recherches libres, comme l'économie, la politique ou des sujets beaucoup plus abstraits. Pour le savoir, je devais faire ce benchmark.

Par transparence : j'ai fondé une entreprise, Noosphere Conseil, qui a ses propres outils de recherche. Ce benchmark n'est pas fait pour elle, et il ne me rapporte pas d'argent. Je voulais simplement savoir quelle est la meilleure IA de recherche.

### Ce que j'ai décidé
J'ai fait toute la vision :
- le point de départ : les humains plus efficients, le *research taste*, l'hypothèse de l'analogie ;
- le niveau : des problèmes qui demandent une vraie idée, où tout essayer ne suffit pas, et sans indice ;
- la notation : une réussite sans interprétation, et les mécanismes comptés à part ;
- les deux étages, et les modèles à tester ;
- la comparaison avec les mécanismes des chercheurs humains.

J'ai aussi jugé 20 extraits à l'aveugle, pour contrôler les deux IA juges.

### Ce que l'IA a fait
- **Les problèmes** : 11 sont écrits par Claude et 6 par GPT-6.3 Astra, selon cette vision.
- **Le code** : les correcteurs, le lanceur et les statistiques.
- **Les essais** : le lancement, le suivi et le calcul des résultats.
- **Les mécanismes** : la lecture des traces par deux IA juges, et la revue des 700 épisodes de recherche humaine.
- **Le texte** : ce rapport, à partir de mes messages et de mes corrections.

## Conclusion

*Mots d'Ilan, dictés le 31/12/2026 et mis en forme par l'IA. « Ce qu'on a vu » résume les parties 5 et 6.*

Je suis parti d'une chose étrange. Les IA pensent plus vite que nous, et elles peuvent tester et traiter beaucoup plus de données. Pourtant, je pense que les meilleurs chercheurs humains restent beaucoup plus efficients. Ils ne sont pas forcément plus rapides, mais avec ce qu'ils ont, ils ont de meilleures idées. C'est le *research taste*.

En économie ou en politique, il y a un milliard de pistes possibles, et les suivre toutes n'est pas ce qu'il faut faire. J'ai donc voulu comprendre trois choses : quelles IA trouvent le mieux, lesquelles sont les plus efficientes, et lesquelles cherchent le plus comme des humains.

**Ce qu'on a vu**
- **Qui trouve.** GPT-6.3 Astra résout le plus de ces problèmes. Pour un vrai classement, il faudra plus d'essais, et des problèmes que les modèles testés n'ont pas écrits.
- **L'efficience.** C'est aussi GPT-6.3 Astra qui en résout le plus pour le même travail, avec un premier indice encore grossier.
- **La ressemblance avec les humains.** Claude Opus 5.6 est la plus proche. Mais aucune IA ne cherche vraiment comme les humains, et la plus proche n'est pas celle qui trouve le plus.
- **Comment elles cherchent.** Les sept IA calculent, fabriquent des outils et vérifient. Les récits de chercheurs mettent plutôt en avant l'analogie, la surprise et les situations déjà connues.

**Ma piste, c'est l'analogie.** Je pense que les meilleurs humains cherchent mieux parce qu'ils ont une vraie facilité à faire des analogies. Ce benchmark ne le prouve pas, mais il montre où regarder.

**La suite.** Ajouter les nouveaux modèles au fur et à mesure, faire passer des humains sur les mêmes problèmes, et surtout aller vers la recherche libre : l'économie, la politique, des sujets plus abstraits. C'est là que je veux savoir quelles IA sont les meilleures.

---

## Annexe A. Ce qu'on ne publie pas
Les 17 énoncés, les réponses et les idées cachées : les publier rendrait le benchmark inutilisable. Une équipe qui veut vérifier peut demander un accès privé. Les énoncés complets et les données des deux exemples de la partie 3 sont joints au rapport, dans le dossier `examples`.

## Annexe B. Références

| Code | Référence |
|---|---|
| `01-R48` | Liu et al., 2026. ResearchBench. Findings of ACL 2026. https://aclanthology.org/2026.findings-acl.644/ |
| `01-R49` | Zheng et al., 2026. NewtonBench. ICLR 2026. https://arxiv.org/abs/2510.07172 |
| `01-R52` | Wijk et al., 2024. RE-Bench. https://arxiv.org/abs/2411.15114 |
| `03-M38` | Glazer et al., 2024. FrontierMath. https://arxiv.org/abs/2411.04872 |
| `02-T22` | Bouthillier et al., 2021. Accounting for Variance in Machine Learning Benchmarks. MLSys 2021. https://arxiv.org/abs/2103.03098 |
| `06-E03` | Miller, 2024. Adding Error Bars to Evals. https://arxiv.org/abs/2411.00640 |
| `01-R01` | Dunbar, 1997. How scientists think: On-line creativity and conceptual change in science. https://doi.org/10.1037/10227-017 |
| `02-T04` | Nanda, 2025. My Research Process: Understanding and Cultivating Research Taste. https://www.alignmentforum.org/posts/Ldrss6o3tiKT6NdMm/my-research-process-understanding-and-cultivating-research |
| `01-R67` | Zheng et al., 2023. Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena. https://arxiv.org/abs/2306.05685 |
| `01-R65` | Turpin et al., 2023. Language Models Don't Always Say What They Think. https://arxiv.org/abs/2305.04388 |
| `06-E10` | Chowdhury et al., 2024. Introducing SWE-bench Verified. https://openai.com/index/introducing-swe-bench-verified/ |

## Annexe C. Dates de sortie des modèles (relevées sur le web le 31/12/2026)
- Opus 5.6 et Sonnet 5.6 : https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6 (page officielle).
- Fable 5.2 : https://9to5mac.com/2026/11/09/anthropic-upgrades-claude-with-new-fable-5-2-model-details-here/ (presse).
- Opus 5.5 : https://techcrunch.com/2026/09/22/anthropic-releases-opus-5-5-with-lower-prices-and-fable-level-performance/ (presse).
- GPT-6.2 Astra et Sol : https://9to5mac.com/2026/11/17/openai-upgrades-chatgpt-and-codex-with-new-gpt-6-2-astra-and-sol-models/ (presse).
- GPT-6.3 Astra : https://fortune.com/2026/12/11/openai-launches-new-frontier-model-gpt-6-3-ceo-sam-altman-says-it-is-not/ (presse).
- DeepSeek : https://deepseek.com/en/news/deepseek-v4-1-flash/ et https://api-docs.deepseek.com/updates/ (pages officielles, qui se contredisent sur « V4 Pro »).

---

## Annexe D. Les mécanismes, IA par IA
**Premier chiffre : juge Sonnet 5.5. Second : juge GPT-6.2 Sol.** Le carnet final n'est pas compté. Exploratoire : un écart entre deux colonnes n'est pas un résultat.

Essais lus : 17 pour chaque modèle GPT, 16 pour Opus 5.6 et Sonnet 5.6, 14 pour Opus 5.5, 15 pour Fable 5.2 (14 avec le juge Sonnet). « Goût et ténacité » est la plus fragile des 15 lignes.

### D1. Présence : part des essais où le mécanisme est vu au moins une fois (en %)

| Mécanisme | Fable 5.2 | Opus 5.5 | Opus 5.6 | Sonnet 5.6 | GPT-6.2 Astra | GPT-6.2 Sol | GPT-6.3 Astra |
|---|---|---|---|---|---|---|---|
| Calculer des exemples | 100 / 100 | 100 / 100 | 100 / 75 | 100 / 100 | 94 / 94 | 100 / 88 | 100 / 88 |
| Vérifier que ce n'est pas du hasard | 100 / 100 | 100 / 93 | 94 / 88 | 100 / 100 | 88 / 94 | 94 / 94 | 88 / 82 |
| Fabriquer un outil pour voir ou tester | 100 / 100 | 100 / 93 | 100 / 88 | 94 / 100 | 88 / 100 | 100 / 94 | 100 / 94 |
| Éliminer des pistes | 86 / 87 | 100 / 93 | 75 / 62 | 69 / 88 | 88 / 94 | 53 / 88 | 88 / 94 |
| Construire un modèle et le faire tourner | 93 / 93 | 100 / 100 | 75 / 81 | 75 / 81 | 41 / 94 | 47 / 82 | 71 / 82 |
| Reformuler le problème | 36 / 100 | 57 / 100 | 69 / 75 | 50 / 94 | 59 / 94 | 53 / 88 | 76 / 88 |
| Choisir où chercher | 29 / 47 | 43 / 79 | 50 / 69 | 44 / 50 | 6 / 82 | 6 / 82 | 12 / 88 |
| Reconnaître une situation connue | 21 / 47 | 14 / 71 | 44 / 62 | 44 / 38 | 12 / 6 | 6 / 12 | 18 / 29 |
| Prendre une surprise au sérieux | 21 / 20 | 57 / 71 | 50 / 50 | 44 / 38 | 12 / 12 | 6 / 6 | 18 / 18 |
| Repérer un trou ou une contradiction | 0 / 20 | 0 / 21 | 44 / 50 | 12 / 50 | 6 / 35 | 6 / 53 | 6 / 53 |
| Analogie proche | 0 / 13 | 0 / 43 | 6 / 31 | 6 / 25 | 6 / 0 | 0 / 6 | 0 / 0 |
| Douter de sa propre confiance | 36 / 33 | 14 / 21 | 12 / 0 | 25 / 6 | 6 / 12 | 6 / 0 | 12 / 6 |
| Goût et ténacité | 7 / 13 | 0 / 7 | 6 / 50 | 0 / 31 | 0 / 6 | 0 / 12 | 0 / 18 |
| Parier sur une idée risquée | 0 / 7 | 0 / 7 | 19 / 12 | 0 / 6 | 0 / 0 | 12 / 0 | 0 / 0 |
| Analogie lointaine | 0 / 7 | 0 / 7 | 6 / 0 | 0 / 12 | 0 / 0 | 0 / 0 | 0 / 0 |

### D2. Proportion : part de chaque mécanisme dans les repérages de l'IA (en %)
Chaque colonne fait 100 pour chaque juge, aux arrondis près. « 0 » veut dire moins de 0,5 %.

| Mécanisme | Fable 5.2 | Opus 5.5 | Opus 5.6 | Sonnet 5.6 | GPT-6.2 Astra | GPT-6.2 Sol | GPT-6.3 Astra |
|---|---|---|---|---|---|---|---|
| Calculer des exemples | 21 / 17 | 20 / 14 | 16 / 11 | 20 / 16 | 26 / 14 | 27 / 14 | 21 / 13 |
| Vérifier que ce n'est pas du hasard | 22 / 15 | 21 / 13 | 14 / 10 | 19 / 14 | 22 / 16 | 22 / 14 | 18 / 13 |
| Fabriquer un outil pour voir ou tester | 18 / 13 | 18 / 13 | 16 / 13 | 17 / 13 | 17 / 17 | 24 / 17 | 21 / 15 |
| Éliminer des pistes | 12 / 10 | 15 / 11 | 11 / 9 | 10 / 11 | 16 / 14 | 9 / 11 | 14 / 12 |
| Construire un modèle et le faire tourner | 16 / 15 | 13 / 13 | 9 / 10 | 14 / 12 | 6 / 10 | 7 / 11 | 9 / 10 |
| Reformuler le problème | 3 / 16 | 4 / 13 | 8 / 11 | 7 / 14 | 7 / 14 | 7 / 14 | 9 / 13 |
| Choisir où chercher | 2 / 5 | 4 / 9 | 7 / 9 | 4 / 5 | 1 / 9 | 1 / 8 | 1 / 13 |
| Reconnaître une situation connue | 2 / 3 | 1 / 5 | 6 / 6 | 3 / 3 | 1 / 0 | 1 / 4 | 2 / 2 |
| Prendre une surprise au sérieux | 1 / 2 | 4 / 4 | 5 / 5 | 3 / 3 | 1 / 1 | 1 / 0 | 2 / 2 |
| Repérer un trou ou une contradiction | 0 / 1 | 0 / 1 | 4 / 6 | 1 / 3 | 1 / 3 | 1 / 3 | 1 / 6 |
| Analogie proche | 0 / 1 | 0 / 3 | 0 / 4 | 0 / 2 | 1 / 0 | 0 / 2 | 0 / 0 |
| Douter de sa propre confiance | 2 / 2 | 1 / 1 | 1 / 0 | 2 / 0 | 1 / 1 | 1 / 0 | 1 / 0 |
| Goût et ténacité | 0 / 1 | 0 / 0 | 0 / 5 | 0 / 2 | 0 / 0 | 0 / 1 | 0 / 1 |
| Parier sur une idée risquée | 0 / 0 | 0 / 0 | 2 / 1 | 0 / 0 | 0 / 0 | 1 / 0 | 0 / 0 |
| Analogie lointaine | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 1 | 0 / 0 | 0 / 0 | 0 / 0 |

### D3. Quantité : nombre moyen d'extraits par essai où le mécanisme est vu

| Mécanisme | Fable 5.2 | Opus 5.5 | Opus 5.6 | Sonnet 5.6 | GPT-6.2 Astra | GPT-6.2 Sol | GPT-6.3 Astra |
|---|---|---|---|---|---|---|---|
| Calculer des exemples | 3,4 / 2,9 | 4,4 / 3,9 | 2,1 / 1,6 | 3,2 / 3,1 | 2,6 / 2,0 | 2,6 / 2,4 | 2,2 / 1,7 |
| Vérifier que ce n'est pas du hasard | 3,5 / 2,6 | 4,5 / 3,7 | 1,8 / 1,4 | 3,1 / 2,9 | 2,3 / 2,4 | 2,1 / 2,3 | 1,8 / 1,6 |
| Fabriquer un outil pour voir ou tester | 2,9 / 2,3 | 4,0 / 3,6 | 2,1 / 1,9 | 2,8 / 2,6 | 1,8 / 2,5 | 2,3 / 2,8 | 2,2 / 1,9 |
| Éliminer des pistes | 1,9 / 1,7 | 3,3 / 3,1 | 1,4 / 1,2 | 1,7 / 2,1 | 1,6 / 1,9 | 0,9 / 1,8 | 1,5 / 1,6 |
| Construire un modèle et le faire tourner | 2,5 / 2,5 | 2,9 / 3,8 | 1,2 / 1,4 | 2,3 / 2,4 | 0,6 / 1,5 | 0,6 / 1,8 | 0,9 / 1,2 |
| Reformuler le problème | 0,5 / 2,7 | 0,9 / 3,7 | 1,1 / 1,6 | 1,2 / 2,8 | 0,8 / 2,0 | 0,7 / 2,3 | 0,9 / 1,6 |
| Choisir où chercher | 0,3 / 0,8 | 0,8 / 2,4 | 0,9 / 1,3 | 0,7 / 1,0 | 0,1 / 1,4 | 0,1 / 1,4 | 0,1 / 1,6 |
| Reconnaître une situation connue | 0,3 / 0,5 | 0,2 / 1,4 | 0,8 / 0,9 | 0,6 / 0,7 | 0,1 / 0,1 | 0,1 / 0,6 | 0,2 / 0,3 |
| Prendre une surprise au sérieux | 0,2 / 0,3 | 0,8 / 1,1 | 0,6 / 0,8 | 0,6 / 0,6 | 0,1 / 0,1 | 0,1 / 0,1 | 0,2 / 0,2 |
| Repérer un trou ou une contradiction | 0,0 / 0,2 | 0,0 / 0,3 | 0,5 / 0,8 | 0,2 / 0,7 | 0,1 / 0,4 | 0,1 / 0,5 | 0,1 / 0,8 |
| Analogie proche | 0,0 / 0,1 | 0,0 / 0,7 | 0,1 / 0,6 | 0,1 / 0,4 | 0,1 / 0,0 | 0,0 / 0,3 | 0,0 / 0,0 |
| Douter de sa propre confiance | 0,4 / 0,3 | 0,1 / 0,2 | 0,1 / 0,0 | 0,2 / 0,1 | 0,1 / 0,1 | 0,1 / 0,0 | 0,1 / 0,1 |
| Goût et ténacité | 0,1 / 0,1 | 0,0 / 0,1 | 0,1 / 0,8 | 0,0 / 0,4 | 0,0 / 0,1 | 0,0 / 0,1 | 0,0 / 0,2 |
| Parier sur une idée risquée | 0,0 / 0,1 | 0,0 / 0,1 | 0,2 / 0,1 | 0,0 / 0,1 | 0,0 / 0,0 | 0,1 / 0,0 | 0,0 / 0,0 |
| Analogie lointaine | 0,0 / 0,1 | 0,0 / 0,1 | 0,1 / 0,0 | 0,0 / 0,1 | 0,0 / 0,0 | 0,0 / 0,0 | 0,0 / 0,0 |

### D4. Version simple : la moyenne des deux juges

![Proportion de chaque mécanisme, moyenne des deux juges](figures/figure_mecanismes_moyenne.png)

Les deux juges comptent autant. Le contrôle humain à l'aveugle a donné raison à chacun 8 fois sur 16 : rien ne justifie de donner plus de poids à l'un. Cette moyenne cache leurs désaccords, par exemple sur « reformuler le problème ». Elle se lit donc avec la figure de la partie 6.3.
