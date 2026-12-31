# Which AIs can do research, and how do they search?

**A benchmark of 17 problems, the search mechanisms of AIs next to those of humans, and the biases of our method**

- Version 1, 2026-12-31.
- Parts 1 to 8 written with AI (Claude Opus 5.6). The starting assumption, the three questions and the hypothesis about analogy are Ilan's. Part 9 and the conclusion use Ilan's words, edited by AI and then approved by Ilan.
- **Claude Opus 5.6 is also one of the models tested here.** This conflict is covered in part 7.
- English translation by AI (Claude Opus), from the French version approved by Ilan.

---

## In short

- **The starting point.** AIs are faster than humans and test many more things. Yet we start from the idea that the best human researchers are more efficient: they choose better where and how to search, and they have better ideas with far fewer attempts. This is *research taste*. It is an assumption, not a result.
- **The three questions.** Which AIs are best at finding solutions? Which ones are the most efficient? And how do they search, next to humans?
- **The method.** Problems that resist ordinary computation and get solved with an idea. A program grades the answer, never an AI. Then two AI judges read the traces to spot the mechanisms.
- **Who finds the solution.** 17 problems, 7 models, one run per problem. GPT-6.3 Astra solves the most (12 of 17), ahead of GPT-6.2 Astra (9 of 17) and Claude Opus 5.6 (6 of 16).
- **Why this is not a ranking yet.** GPT-6.3 Astra wrote 6 of the 17 problems, and the choice of problems is biased. Out of 21 comparisons between two models, only one survives the statistical correction.
- **How they search** *(exploratory).* All seven models search mostly by computing examples, building tools, and checking that it is not chance. In the accounts of human researchers, distant analogy, surprise, and recognizing a known situation come up the most. Part 6.3 gives the details for each AI, in proportion and in quantity.
- **Efficiency and similarity to humans** *(exploratory).* GPT-6.3 Astra is also the one that solves the most problems for the same number of commands. Claude Opus 5.6 has the profile closest to the human accounts, but no AI really searches like them. So the one closest to humans is not the one that finds the most solutions.
- **Our hypothesis: analogy.** It would explain part of *research taste*: the best researchers connect one problem to another more easily. The judges see few analogies in the AIs. This is not proof: no human has tried our problems.
- **The limit.** The two judges often disagree about the same excerpt. A human judging blind sides with each of them half of the time. The mechanisms are a lead, not a measurement.

---

## 1. What we want to understand

**The starting point.** An AI thinks faster than a human, and it can process and test much more data. So it should win by a wide margin. Strangely, we think the opposite is true for **efficiency**: the best human researchers are not necessarily faster, but with what they have, they choose better how to search, they have better ideas, and they make fewer useless attempts.

This quality is called *research taste*: the intuitions and the judgment that guide a researcher's choices, far beyond the choice of topic (`02-T04`).

One published result points in this direction. In RE-Bench (`01-R52`), AI agents propose solutions more than ten times faster than human experts, and they clearly beat them when each side has 2 hours. With 8 hours, humans move slightly ahead. With 32 hours in total, humans get double the score. But these are models from 2024, on engineering work: the gap may have changed since then.

**This is an assumption.** No human has tried our 17 problems, so this benchmark cannot check it yet.

This benchmark asks three questions.

**1. Which AIs have the best research ability?** We give them problems that stay unsolved with the ordinary methods we tried, and we look at which ones find the solution (part 5).

**2. Which AIs are the most efficient?** Finding by trying everything is not the same as finding with few attempts (part 6.4).

**3. How do they search, and which ones search the most like humans?** We read their traces to spot the mechanisms, meaning the ways of searching: computing examples, reframing, taking a surprise seriously, making an analogy. Then we put them next to those of human researchers (part 6).

The three go together. A score says who finds the solution, not how. The mechanisms can help us understand what makes one AI more efficient than another, and where the taste of the best human researchers comes from.

**Our hypothesis: analogy.** It would be one of the sources of this taste. A good researcher easily connects their problem to another one they already know, sometimes in a distant field. AIs would do this rarely, even when they have the knowledge they need. Part 6.6 says what our data show about this, and what they do not show.

**What we do not test.** Doing research also means choosing a question, reading, setting up an experiment, and working with others. Here, we test only one piece: finding the idea that solves a problem someone has already posed.

**The final goal is open-ended research**, in economics or politics for example. There, a billion leads are possible, and following them all is not the right thing to do. You have to choose. It is in this choice that humans seem to us much more efficient than AIs.

Our 17 problems are a first step. They are closed-ended puzzles, where the task is most often to recover a hidden rule, for example in data or in a device. They have one thing in common with open-ended research: trying everything is not enough, you need the right idea. And a program can check the answer, so the score does not depend on any judge. **But nothing yet proves that the best AI here is also the best at open-ended research.**

## 2. What already exists

| Benchmark | What it measures | What we do differently |
|---|---|---|
| ResearchBench (`01-R48`) | Discovery split into three tasks: finding an inspiration, composing a hypothesis, ranking hypotheses. Based on papers from 12 disciplines, published since 2024. | No splitting: the model gets the whole problem, and nobody tells it that an idea is missing. |
| NewtonBench (`01-R49`) | Recovering physical laws that were changed on purpose: 324 tasks, 12 domains, through simulated experiments. | Far fewer problems, but screened with real runs: unsolved without help, solved with help. |
| RE-Bench (`01-R52`) | The work of a research engineer: 7 environments, compared with 71 human runs of 8 hours. | Problems that need an idea, not engineering. **We have no human runs**, and this is a gap. |
| FrontierMath (`03-M38`) | Hundreds of new math problems, written by experts, graded by a program. | Same grading principle. Our authors are AIs, not experts, and this is a weakness. |

NewtonBench also reports that a computing tool can hurt the strongest models, which stop too early on a mediocre solution. This is close to what we are trying to see.

## 3. Building a problem

### Why "idea" problems
A model can solve a hard problem in at least two ways:
- it tries many possibilities, fast;
- it changes the way it sees the problem, and the solution becomes short.

The second one looks like what we call intuition in a researcher, and a success score does not separate the two. So we use problems where the first way is not enough. This does not prove that a model "has intuition".

### The rule
A problem enters the benchmark if it meets three conditions:
1. **Unsolved without help**: the trial models fail.
2. **Solved with help**: the same problem gets solved when we give the idea. So it is neither wrong nor impossible.
3. **Graded by a program**: the score goes from 0 to 1, with no judge.

For the 12 problems of the second tier, controls check the grading: an empty folder gets 0, the answer key gets 1, chance gets 0.10 at most, and the ordinary methods planned by the author get 0.11 at most.

### The 17 problems

| Group | Number | Written by | Screened against |
|---|---|---|---|
| Tier 1 (`S44`, `N44`, `R44`) | 5 | Claude | Claude Sonnet 5.5 and Opus 5.5 |
| Tier 2 (`A45`) | 6 | Claude | Claude Opus 5.5 and Fable 5.2 |
| Tier 2 (`G45`) | 6 | GPT-6.3 Astra | GPT-6.2 Sol |

`A45-20` and `A45-22` rest on the same idea: so there are 16 ideas for 17 problems.

### What we threw away
- **Tier 1**: 31 cases built, 5 kept.
- **`A45`**: 22 numbered ideas, 14 built and tried, 6 kept. The other 8 were solved without help by a Claude model, sometimes in a few minutes.
- **`G45`**: 6 problems in their first version. Opus 5.5 solved 5 of them without help. GPT-6.3 Astra then reworked them until GPT-6.2 Sol failed.

The main lesson: the ordinary methods coded by the author do not predict what a real model can do. You have to try early, with real models.

### The caveat
"Solved with help" does not mean the same thing everywhere. For the six `A45` problems, 25 words are enough. For `R44-01`, `R44-05` and `R44-08`, the help almost states the hidden rule.

### Two examples, simpler than our 17 problems
**Warning: these two problems are simpler than those in the benchmark.** Claude Opus 5.5 solved them without help during screening, in a few minutes for one and 37 minutes for the other. We removed them for this reason. The 17 problems we kept did resist, without help, the models used to screen them. So these examples show the kind of problems we use, not their difficulty.

**The shepherdess's notebook (`A45-12`).** A shepherdess crosses a large plain. Each day, she walks in a straight line. She writes down her direction, the distance, and the color of the sky in the evening, out of seven. The color depends only on her walks. The notebook contains 20,001 evenings. The task is to find the color of the next 300.
- **What does not work.** Making a map of the plain: the place where she is says nothing about the color.
- **The idea.** Imagine that the shepherdess rolls a painted ball in front of her. The color of the evening is the color of the point at the very top of the ball.
- **What the idea changes.** We hid the last 300 evenings of the notebook. With the map, we find 15% of the colors. With the ball, 97%.
- **Why it was removed.** Opus 5.5 solved it alone in 37 minutes: too simple for the benchmark.

![The same evenings, arranged by position on the plain, then by the point at the top of the ball](figures/figure_example_shepherdess_en.svg)

**The token and the relays (`A45-09`).** A token goes from relay to relay. Each relay applies an operation to it: a, b or c. At the end, we read a five-letter code. We know 2,500 paths. The task is to find which operations give 60 codes never seen before.
- **The idea.** The token behaves like a small Rubik's Cube, two squares by two. Each operation turns a face, and the code gives the colors of five squares.
- **What the idea changes.** This cube explains the 2,500 paths, without a single error.
- **Why it was removed.** Opus 5.5 solved it alone in 9 minutes: too simple as well.

**What we can say about it.** In both cases, the idea is an image: connecting abstract data to a familiar object. It is a form of analogy, the subject of our hypothesis (part 6.6). Yet an AI solved both without help. But these problems are simpler than the 17, and we did not check whether it went through this image or took another path.

## 4. Running the test

- **A single message at the start**, then the model works alone. It is not warned that an idea is missing.
- **4 h 30 min at most** per problem, with reasoning effort set to the maximum.
- **Closed folder**: no web, no access to other folders, a check for leaks after each run.
- **Rules frozen beforehand**: the problems, the grader and the launcher have a hash, checked at the start.
- **One run per problem.** A crash or a quota cutoff puts the run back in the queue and does not count.
- **A refusal by the safety filter is not a failure.** It is counted separately. We never try to get around it.

Each family goes through its own tool: Claude Code for Claude, Codex for GPT. So we measure a model **with its tool**.

## 5. Results

Solved = a score of at least 0.85. No score falls between 0.60 and 0.96: the exact threshold changes nothing.

Columns by family, **with no ranking**. ● solved · – not solved · R filter refusal

| Problem | Fable 5.2 | Opus 5.5 | Opus 5.6 | Sonnet 5.6 | Astra 6.2 | Sol 6.2 | Astra 6.3 |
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

| Model | Released | Solved out of played | Refusals | 95% interval |
|---|---|---|---|---|
| Claude Fable 5.2 | 2026-11-09 | 2 of 15 | 2 | 4 to 38% |
| Claude Opus 5.5 | 2026-09-22 | 1 of 14 | 3 | 1 to 31% |
| Claude Opus 5.6 | 2026-12-21 | 6 of 16 | 1 | 18 to 61% |
| Claude Sonnet 5.6 | 2026-12-21 | 4 of 17 | 0 | 10 to 47% |
| GPT-6.2 Astra | 2026-11-17 | 9 of 17 | 0 | 31 to 74% |
| GPT-6.2 Sol | 2026-11-17 | 2 of 17 | 0 | 3 to 34% |
| GPT-6.3 Astra | 2026-12-11 | 12 of 17 | 0 | 47 to 87% |

What the table shows:
- **Three problems remain unsolved** for all 7 models: `S44-24`, `A45-10` and `G45-02`.
- **The right model depends on the problem.** `R44-08` is solved only by Opus 5.6, `A45-14` only by Astra 6.3. The model that solves the most problems fails on two cases solved by others.
- **Success is almost always all or nothing.** Only two scores are in between, both on `N44-22` (0.59 for Opus 5.6 and 0.13 for Sonnet 5.6).

### Models in progress or set apart
- **Gemini 4 Neon and Muse Wonder Full 1.0**: in progress. Their results will come in a dated update, on the same frozen benchmark. When the quota cuts off a problem twice at the end of a full window, it will be marked "not measurable", not "failure".
- **DeepSeek V4.1 Flash**: 0 of 12 on the second tier. It had only a Python tool, with no terminal, so it cannot be compared with the others.
- **DeepSeek, tier 1**: called under the name "V4 Pro" on Dec 11. Two official DeepSeek pages contradict each other about which model answered under this name at that time. So these runs are not attributed.

## 6. How the models search, next to humans

*Exploratory part. It describes what two AI judges see in the traces. It does not replace a ranking.*

### 6.1 What we counted
Two AIs, Claude Sonnet 5.5 and GPT-6.2 Sol, read the traces of 112 runs from the seven models, cut into excerpts, without the name of the model. For each excerpt, they looked for 15 mechanisms and gave the lines that show them. Two other mechanisms, working as a group and taking a break, are impossible for our models: each one works alone and without interruption.

We count only what is seen **during** the search, not in the final notebook, which is an account written afterward.

### 6.2 AIs and humans, side by side
For AIs: share of runs where the mechanism is seen, with each model counting equally. For humans: number of episodes in a review of 700 research episodes, told or observed, in ten fields. Ranks go from 1 to 15.

| Mechanism | Humans: episodes (rank) | Evidence in humans | AIs, Sonnet judge (rank) | AIs, GPT judge (rank) | Agreement between judges (kappa) |
|---|---|---|---|---|---|
| Distant analogy | 78 (1) | contested | 1% (15) | 4% (15) | 0.24 |
| Take a surprise seriously | 77 (2) | established | 30% (7) | 31% (10) | 0.46 |
| Recognize a known situation | 55 (3) | plausible | 23% (9) | 38% (9) | 0.31 |
| Reframe the problem | 50 (4) | plausible | 57% (6) | 91% (4) | 0.02 |
| Build a model and run it | 49 (5) | established | 72% (5) | 88% (5) | 0.34 |
| Build a tool to see or test | 41 (6) | plausible | 97% (2) | 96% (1) | 0.29 |
| Doubt one's own confidence | 40 (7) | established | 16% (10) | 11% (13) | 0.42 |
| Choose where to look | 39 (8) | plausible | 27% (8) | 71% (7) | 0.22 |
| Close analogy | 39 (8) | established | 3% (13) | 17% (12) | 0.05 |
| Compute examples | 34 (10) | established | 99% (1) | 92% (3) | 0.21 |
| Rule out leads | 33 (11) | plausible | 80% (4) | 87% (6) | 0.45 |
| Taste and tenacity | 32 (12) | contested | 2% (14) | 20% (11) | 0.25 |
| Check it is not chance | 28 (13) | plausible | 95% (3) | 93% (2) | 0.42 |
| Spot a gap or contradiction | 22 (14) | plausible | 11% (11) | 40% (8) | 0.21 |
| Bet on a risky idea | 10 (15) | plausible | 4% (12) | 5% (14) | 0.36 |

**What both judges see**
- **Almost always:** compute examples, build a tool, check it is not chance. Each judge sees this in at least 75% of the runs of each model.
- **Rarely:** distant analogy and the bet on a risky idea (1 to 5% of runs on average).
- The two judges rank the 15 mechanisms in almost the same order (rank correlation: 0.90), even though they do not tick the same excerpts.

**Next to humans.** The order for AIs looks little like the order in human accounts: the rank correlation goes from −0.08 to +0.43 depending on how we count. With 15 rows at most, we cannot tell it apart from zero.

**Analogy needs a nuance.** Distant analogy leads in the accounts, but these accounts are often given afterward. In 16 meetings of biology labs, out of 99 analogies, only 2 came from another field; the other 97 stayed within biology (`01-R01`). So in real time, humans make few distant analogies, and many close analogies. In our models, close analogy is seen in 3% of runs by one judge and 17% by the other. The real gap may be there, but the judges agree too poorly on this point (kappa 0.05) to claim it.

### 6.3 Which AI uses which mechanisms

![Proportion of each mechanism, by AI and by judge](figures/figure_mechanisms_by_ai_en.svg)

*How to read it: for Opus 5.6, out of 100 sightings by the Sonnet judge, 16 are "compute examples". The darker the cell, the more space the mechanism takes.*

**Quantity.** A sighting is an excerpt where the judge sees the mechanism. First number: Sonnet judge. Second: GPT judge.

| AI | Excerpts per run | Sightings per run | Different mechanisms per run | Share of the top three | Commands per run (median) |
|---|---|---|---|---|---|
| Fable 5.2 | 4.3 | 16 / 17 | 6.3 / 7.9 | 62% / 45% | 125 |
| Opus 5.5 | 5.1 | 22 / 28 | 6.9 / 9.1 | 59% / 40% | 181 |
| Opus 5.6 | 2.4 | 13 / 14 | 7.5 / 7.9 | 46% / 34% | 51 |
| Sonnet 5.6 | 3.9 | 17 / 20 | 6.6 / 8.2 | 55% / 43% | 112 |
| GPT-6.2 Astra | 2.9 | 10 / 14 | 5.1 / 7.2 | 66% / 48% | 53 |
| GPT-6.2 Sol | 3.4 | 10 / 16 | 4.9 / 7.1 | 73% / 46% | 48 |
| GPT-6.3 Astra | 2.8 | 10 / 13 | 5.9 / 7.4 | 61% / 41% | 72 |

"The top three" are: compute examples, check it is not chance, build a tool.

**What we see**
- **All the AIs have a similar profile.** These three mechanisms alone make up 46 to 73% of sightings for one judge, and 34 to 48% for the other. In human accounts, they make up 16% of episodes. But this is not the same measurement, and these accounts come from ten fields and many researchers: they are bound to be more varied.
- **Claude Opus 5.6 has the most varied profile.** For both judges, it is the one where these three mechanisms take the least space. This is an observation, not a tested result.
- **Showing more mechanisms does not mean succeeding more.** Opus 5.5 shows the most per run and solves 1 problem out of 14. GPT-6.3 Astra shows half as many and solves 12 of 17.

**The limits of these counts**
- A mechanism used ten times in the same excerpt counts once. So the real quantity is larger.
- Long runs have more excerpts, so more sightings. To compare two AIs, proportion is fairer than quantity.
- One command can test one case or a million, and each tool splits the work in its own way.

**Which one searches the most like humans?** We compared the distribution of mechanisms of each AI with that of the human accounts. At 100, the two would be identical.

| AI | Similarity, Sonnet judge | Similarity, GPT judge |
|---|---|---|
| Fable 5.2 | 40 | 52 |
| Opus 5.5 | 42 | 57 |
| Opus 5.6 | 62 | 69 |
| Sonnet 5.6 | 51 | 58 |
| GPT-6.2 Astra | 40 | 49 |
| GPT-6.2 Sol | 40 | 53 |
| GPT-6.3 Astra | 44 | 53 |

- **Claude Opus 5.6 is the closest for both judges.** It stays first in more than 95% of cases when we resample the runs at random.
- **No AI really searches like humans.** For none of the seven does the order of mechanisms look like that of the human accounts (rank correlation from −0.20 to +0.22 depending on the AI, the judge and the way of counting).
- **The one closest to humans is not the one that finds the most solutions.** GPT-6.3 Astra solves 12 problems out of 17, Opus 5.6 solves 6 of 16. So searching like a human is not enough to explain success here.
- **This indicator is fragile.** It compares excerpts with recounted episodes, it favors varied profiles, and it was chosen after we had seen the tables. Also, Opus 5.6 is the model that wrote this report. The calculation is done by a script, but another person must redo it.

The three full tables (presence, proportion, quantity) and a simple version, with the average of the two judges, are in appendix D.

**Between Claude and GPT.** After a first look at part of the results, but before the end, we set a rule: a difference between the four Claude models and the three GPT models is kept only if both judges see it in the same direction, per run **and** per excerpt (Claude's runs are longer), with no overlap between the two groups.

**None of the 15 mechanisms passes this rule.** Two leads come close:
- **Take a surprise seriously.** Per run, both judges see it more in the four Claude models (20 to 71%) than in the three GPT models (6 to 18%). Per excerpt, the gap holds for Opus 5.5, Opus 5.6 and Sonnet 5.6 (15 to 31%, versus 2 to 8%), but not for Fable 5.2 (5 and 8%).
- **Build a model and run it.** Per excerpt, both judges see it more in Claude (49 to 60% versus 19 to 31% for one, 56 to 74% versus 44 to 52% for the other). Per run, only one judge sees the gap.

### 6.4 Efficiency, time, and when the idea comes
**Efficiency.** Being efficient is not being fast: it is finding with few attempts. We did not count the real attempts. So we use two rough indicators: problems solved per 1,000 commands launched, and per 10 hours of work, failures included.

| AI | Solved out of played | Per 1,000 commands | Per 10 hours (95% interval) |
|---|---|---|---|
| Fable 5.2 | 2 of 15 | 1.0 | 0.5 (0.0 to 1.4) |
| Opus 5.5 | 1 of 14 | 0.4 | 0.3 (0.0 to 1.1) |
| Opus 5.6 | 6 of 16 | 5.8 | 2.7 (0.9 to 7.1) |
| Sonnet 5.6 | 4 of 17 | 1.9 | 1.6 (0.3 to 4.1) |
| GPT-6.2 Astra | 9 of 17 | 7.0 | 7.9 (3.7 to 13.8) |
| GPT-6.2 Sol | 2 of 17 | 2.3 | 2.3 (0.0 to 6.0) |
| GPT-6.3 Astra | 12 of 17 | 10.2 | 19.1 (11.2 to 30.3) |

- **Both indicators put the same three AIs on top**: GPT-6.3 Astra, GPT-6.2 Astra, then Claude Opus 5.6.
- **This is only a start.** One command can test one case or a million. The hours depend on the provider's speed and on the load of the machine, which slowed down mostly the first Claude runs. And GPT-6.3 Astra wrote 6 of the 17 problems.
- **Nothing here compares AIs with humans**: no human has tried the problems.
- The commands of one Sonnet 5.6 run are missing: so its number is a little too high.

**Time.** On the second tier, the median length of a run goes from 23 minutes (Astra 6.3) to 156 minutes (Fable 5.2). Long runs do not succeed more: Fable 5.2 solved 1 problem out of 11 on this tier. And with equal length, the results differ: GPT-6.2 Astra and GPT-6.2 Sol have the same median length (37 minutes), but the first solves 6 problems out of 12 and the second 2 of 12. The length also depends on the speed of the model and the load of the machine.

**When the idea comes.** Both judges looked for the first mention of the idea. Both see it earlier, in minutes, in the three GPT models (medians of 5 to 7 minutes for one judge, 13 to 18 for the other) than in the four Claude models (11 to 46, and 28 to 88). Relative to the length of the run, the order gets mixed: on average over the two judges, the idea comes between 35 and 64% of the way, with no separation between the two groups.

### 6.5 Two hypotheses not confirmed
Written before the second judge did its reading, on the runs judged on Dec 20 (without Opus 5.6 or Sonnet 5.6):
- recognizing a known situation or making an analogy goes with success (p = 0.45);
- reframing the problem goes with success (p = 0.31, in the opposite direction).

A first judge, alone, saw both of these links. They disappeared with the second one. Without a second judge, we could have published a result that was too fragile.

### 6.6 Our hypothesis: analogy
*Ilan's hypothesis, written on 2026-12-13: before the judges read these runs, but after a first benchmark where close analogy had not been seen anywhere.*

The idea: the best human researchers would have better ideas, with fewer attempts, because they make analogies more easily. So analogy would be one of the sources of *research taste*.

**Taste does not have its own measurement here.** The closest row, "Taste and tenacity", mixes two things, and it is the most fragile of the 15 (2% of runs for one judge, 20% for the other). Taste may also show up elsewhere: choosing where to look, ruling out leads, taking a surprise seriously.

**What supports it**
- In the review of human researchers, 117 episodes out of 700 rest on an analogy, distant (78) or close (39).
- In our models, the judges see a distant analogy in 1 to 4% of runs, and a close analogy in 3 to 17%.
- On the six `A45` problems, Claude Opus 5.5 fails during screening, then succeeds when it is given the idea in 25 words at most. So in these runs, it knew how to finish the work: the idea was what was missing. But these problems were kept for this reason, on a single run each time (it later solved `A45-08` without help), and an idea is not always an analogy.

**What goes against it**
- Claude Opus 5.5 solved without help the two examples of part 3, where the idea is an analogy with an object. So an AI can sometimes solve this kind of problem alone, at least when it is simpler than our 17.
- Across our models, we found no link between analogy and success (part 6.5).

**What is missing to say it**
- **Humans on the same problems.** A recounted episode and an AI run are not counted in the same way.
- **The right type of analogy.** In real time, researchers make mostly close analogies (part 6.2). This is exactly where our two judges agree the least (kappa 0.05).
- **What the trace does not say.** A model can make an analogy without writing it down.

**How to test it**
1. Give the same problems to researchers who think aloud, and read their runs with the same rubric.
2. Give an AI an analogy as its only help, and compare it with help of the same length without an analogy.

### 6.7 Read with caution
- **The judges do not tick the same excerpts** (part 7.4). The kappa is in the last column of the table: 1 is perfect agreement, 0 is chance.
- **Each judge comes from one of the two families being judged**, and GPT-6.2 Sol is itself a tested model.
- **Our problems push toward computation.** The models have a computer, not colleagues or a lab. Part of the gap with humans comes from this.
- **The human map is not a measurement.** AI agents built it from papers and accounts. It depends on what has been studied, and a recounted episode is not a run. Only the ranks can be compared.
- **A trace is not a thought.** What a model writes about its reasoning is not always what mattered (`01-R65`).

---

## 7. The biases of our benchmark

This part says why the table in part 5 is not a ranking.

### 7.1 The problems were not chosen at random
- 11 problems were kept **because Claude models failed them**, and 6 because GPT-6.2 Sol failed them. Three of these models (Opus 5.5, Fable 5.2 and Sol 6.2) are then scored on them.
- No problem was screened against the two Astra models, which solve the most problems.
- The effect exists in principle, but its size cannot be measured here. One clue against a simple explanation: Sol fails on the 11 problems that were not screened against it.

| Solved out of played | Fable 5.2 | Opus 5.5 | Opus 5.6 | Sonnet 5.6 | Astra 6.2 | Sol 6.2 | Astra 6.3 |
|---|---|---|---|---|---|---|---|
| Written by Claude (11) | 1/9 | 1/8 | 5/10 | 3/11 | 6/11 | 0/11 | 7/11 |
| Written by GPT-6.3 Astra (6) | 1/6 | 0/6 | 1/6 | 1/6 | 3/6 | 2/6 | 5/6 |

### 7.2 The authors are competing
- GPT-6.3 Astra wrote 6 of the 17 problems and it solves 5 of them. It also solves 5 of the 6 `A45` problems, written by Claude.
- Claude wrote the 11 others, the launcher, the grader, and this report.
- No outside person has reviewed the problems yet.

### 7.3 Only one run per problem
- Two runs of the same model can contradict each other: Opus 5.5 failed `A45-08` during screening, then solved it during the benchmark.
- Machine learning results vary a lot with choices that have nothing to do with the method being tested (`02-T22`), and a score should be given with its margin of error (`06-E03`).
- We compared the models two by two, on the problems played by both (exact sign test). 7 pairs out of 21 fall below 0.05. **After correction for 21 tests (Holm), one is left**: Astra 6.3 versus Sol 6.2.
- The intervals in the table assume problems drawn at random, which is false. The real uncertainty is larger.

### 7.4 The judges do not read things the same way
Part 6 rests on two AI judges, which read the same 392 excerpts with the same rubric.
- **Each judge is stable with itself** (kappa 0.85 and 0.89, on 3 runs read again).
- **They do not agree with each other.** Depending on the mechanism, the kappa goes from 0.02 to 0.46. "Reframe the problem" is seen in 98% of excerpts by one, 34% by the other (final notebook included).
- **A human does not settle it.** Ilan decided 16 disagreements blind: 8 times like Sonnet, 8 times like GPT. On 4 controls where the two judges agreed, Ilan sides with them 3 times.
- On two definitions, Ilan's reading differs from the written rubric. The next rubric will start from Ilan's definitions.

The biases of AI judges are known (`01-R67`). **This is why part 6 always shows the two judges side by side, with their agreement, and stays exploratory.** The scores in part 5 do not depend on any judge.

### 7.5 Possible leaks
- No trace indicates that GPT-6.3 Astra saw the problems written by Claude (607 sessions checked by a script). What happens at the providers cannot be verified from here.
- Opus 5.6 and Sonnet 5.6 came out on Dec 21, **after** the 17 problems were written (from Dec 4 to 13). GPT-6.3 Astra came out on Dec 11, after tier 1 was written. Nothing indicates that these models saw the problems during their training, but we cannot rule it out.
- The 5 problem statements of tier 1, plus `G45-03` and `G45-04`, went to Meta in a mode that allows it to use them for training. The terms of DeepSeek, which received the statements, also allow it. **Future models from these two providers cannot be tested cleanly on these problems.**
- The Claude and GPT runs went through individual subscriptions. At these two providers, conversations can be used for training if the account setting allows it. We have no proof that this setting was off during all the runs.
- The two examples published in part 3 show the style of our problems to future models. Our building rules did not allow a problem written by Claude to reuse the idea of another one. For the 6 problems written by GPT-6.3 Astra, we asked it the question: it answers that none of them uses these two ideas. We did not check its answer.
- The closed folder did not block external drives. A check of the runs found no reading of these drives.

### 7.6 The machine and the tool
- The runs were launched by a script, with the official tools of each provider (Claude Code and Codex) and individual subscriptions, not with an API key. Another team that uses the API may get different results.
- Up to 5 runs took place at the same time on a computer with 10 cores. The runs that compute a lot were slowed down, mostly those of Claude at the beginning. Two Fable 5.2 runs were done again later: still failed.
- Six Claude runs reached the time limit on the second tier, and one on tier 1. No GPT run reached it.
- The refusals affect only Claude models (6 in total). They reduce their number of runs.

### 7.7 What is missing
- **No open-ended research problem.** All of them have an answer that a program can check. The link between these scores and real research in economics or politics is not measured.
- **No human runs.** We do not know whether an expert would solve these problems, or in how much time, or with how many attempts. So our starting assumption is not tested here.
- **No outside review.** Other benchmarks had to remove many of their problems after human checking (`06-E10`).
- **"Solved" does not prove "had the idea".** A model may have found a computing route that nobody had planned for.

## 8. What it would take to rank the AIs

1. **New problems, chosen without looking at which model fails them**, or screened in the same way against all families.
2. **An author who does not compete**, or human authors.
3. **At least 3 runs per problem.** For 7 models and 17 problems, this means 238 more runs.
4. **Human runs**, to know what "hard" means and to compare efficiency.
5. **A rewritten rubric** based on a human reading, checked before use, where taste has its own row.
6. **The same conditions for all**: same tool, a machine with no load, same time window.
7. **The real number of attempts before finding the solution**, counted for each model. A command is not an attempt.
8. **Open-ended research topics**, judged by experts in the field, to see whether the order of the models stays the same.

## 9. Who did what

*Ilan's words, dictated on 2026-12-31 and edited by AI. The list of decisions is taken from Ilan's messages.*

### Why this benchmark
For me, human beings are much more efficient than AIs at choosing how to search. In economics or politics, there are a billion possible leads, and following them all is not the right thing to do.

So I wanted to understand which AIs are the best at research, which ones are the most efficient, and which ones search the most like humans. Not in mathematics: on open-ended research, like economics, politics, or much more abstract topics. To find out, I had to make this benchmark.

For transparency: I founded a company, Noosphere Conseil, which has its own research tools. This benchmark is not made for it, and I make no money from it. I simply wanted to know which AI is the best for research.

### What I decided
The whole vision is mine:
- the starting point: humans being more efficient, *research taste*, the analogy hypothesis;
- the level: problems that need a real idea, where trying everything is not enough, and with no hints;
- the scoring: success with no interpretation, and the mechanisms counted separately;
- the two tiers, and the models to test;
- the comparison with the mechanisms of human researchers.

I also judged 20 excerpts blind, to check the two AI judges.

### What the AI did
- **The problems**: 11 are written by Claude and 6 by GPT-6.3 Astra, following this vision.
- **The code**: the graders, the launcher and the statistics.
- **The runs**: launching them, monitoring them, and computing the results.
- **The mechanisms**: the reading of the traces by two AI judges, and the review of the 700 episodes of human research.
- **The text**: this report, based on my messages and my corrections.

## Conclusion

*Ilan's words, dictated on 2026-12-31 and edited by AI. "What we saw" sums up parts 5 and 6.*

I started from something strange. AIs think faster than we do, and they can test and process much more data. Yet I think that the best human researchers are still much more efficient. They are not necessarily faster, but with what they have, they have better ideas. That is *research taste*.

In economics or politics, there are a billion possible leads, and following them all is not the right thing to do. So I wanted to understand three things: which AIs are best at finding solutions, which ones are the most efficient, and which ones search the most like humans.

**What we saw**
- **Who finds the solution.** GPT-6.3 Astra solves the most of these problems. For a real ranking, we will need more runs, and problems that the tested models did not write.
- **Efficiency.** GPT-6.3 Astra is also the one that solves the most for the same work, with a first indicator that is still rough.
- **Similarity to humans.** Claude Opus 5.6 is the closest. But no AI really searches like humans, and the closest one is not the one that finds the most solutions.
- **How they search.** The seven AIs compute, build tools and check. Researchers' accounts instead highlight analogy, surprise and situations they already know.

**My lead is analogy.** I think that the best humans search better because making analogies comes really easily to them. This benchmark does not prove it, but it shows where to look.

**What comes next.** Add the new models as they come, have humans try the same problems, and above all move toward open-ended research: economics, politics, more abstract topics. That is where I want to know which AIs are the best.

---

## Appendix A. What we do not publish
The 17 problem statements, the answers and the hidden ideas: publishing them would make the benchmark unusable. A team that wants to check can ask for private access. The full statements and the data of the two examples in part 3 are attached to the report, in the `examples` folder.

## Appendix B. References

| Code | Reference |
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

## Appendix C. Release dates of the models (collected from the web on 2026-12-31)
- Opus 5.6 and Sonnet 5.6: https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6 (official page).
- Fable 5.2: https://9to5mac.com/2026/11/09/anthropic-upgrades-claude-with-new-fable-5-2-model-details-here/ (press).
- Opus 5.5: https://techcrunch.com/2026/09/22/anthropic-releases-opus-5-5-with-lower-prices-and-fable-level-performance/ (press).
- GPT-6.2 Astra and Sol: https://9to5mac.com/2026/11/17/openai-upgrades-chatgpt-and-codex-with-new-gpt-6-2-astra-and-sol-models/ (press).
- GPT-6.3 Astra: https://fortune.com/2026/12/11/openai-launches-new-frontier-model-gpt-6-3-ceo-sam-altman-says-it-is-not/ (press).
- DeepSeek: https://deepseek.com/en/news/deepseek-v4-1-flash/ and https://api-docs.deepseek.com/updates/ (official pages, which contradict each other about "V4 Pro").

---

## Appendix D. The mechanisms, AI by AI
**First number: Sonnet 5.5 judge. Second: GPT-6.2 Sol judge.** The final notebook is not counted. Exploratory: a gap between two columns is not a result.

Runs read: 17 for each GPT model, 16 for Opus 5.6 and Sonnet 5.6, 14 for Opus 5.5, 15 for Fable 5.2 (14 with the Sonnet judge). "Taste and tenacity" is the most fragile of the 15 rows.

### D1. Presence: share of runs where the mechanism is seen at least once (in %)

| Mechanism | Fable 5.2 | Opus 5.5 | Opus 5.6 | Sonnet 5.6 | GPT-6.2 Astra | GPT-6.2 Sol | GPT-6.3 Astra |
|---|---|---|---|---|---|---|---|
| Compute examples | 100 / 100 | 100 / 100 | 100 / 75 | 100 / 100 | 94 / 94 | 100 / 88 | 100 / 88 |
| Check it is not chance | 100 / 100 | 100 / 93 | 94 / 88 | 100 / 100 | 88 / 94 | 94 / 94 | 88 / 82 |
| Build a tool to see or test | 100 / 100 | 100 / 93 | 100 / 88 | 94 / 100 | 88 / 100 | 100 / 94 | 100 / 94 |
| Rule out leads | 86 / 87 | 100 / 93 | 75 / 62 | 69 / 88 | 88 / 94 | 53 / 88 | 88 / 94 |
| Build a model and run it | 93 / 93 | 100 / 100 | 75 / 81 | 75 / 81 | 41 / 94 | 47 / 82 | 71 / 82 |
| Reframe the problem | 36 / 100 | 57 / 100 | 69 / 75 | 50 / 94 | 59 / 94 | 53 / 88 | 76 / 88 |
| Choose where to look | 29 / 47 | 43 / 79 | 50 / 69 | 44 / 50 | 6 / 82 | 6 / 82 | 12 / 88 |
| Recognize a known situation | 21 / 47 | 14 / 71 | 44 / 62 | 44 / 38 | 12 / 6 | 6 / 12 | 18 / 29 |
| Take a surprise seriously | 21 / 20 | 57 / 71 | 50 / 50 | 44 / 38 | 12 / 12 | 6 / 6 | 18 / 18 |
| Spot a gap or contradiction | 0 / 20 | 0 / 21 | 44 / 50 | 12 / 50 | 6 / 35 | 6 / 53 | 6 / 53 |
| Close analogy | 0 / 13 | 0 / 43 | 6 / 31 | 6 / 25 | 6 / 0 | 0 / 6 | 0 / 0 |
| Doubt one's own confidence | 36 / 33 | 14 / 21 | 12 / 0 | 25 / 6 | 6 / 12 | 6 / 0 | 12 / 6 |
| Taste and tenacity | 7 / 13 | 0 / 7 | 6 / 50 | 0 / 31 | 0 / 6 | 0 / 12 | 0 / 18 |
| Bet on a risky idea | 0 / 7 | 0 / 7 | 19 / 12 | 0 / 6 | 0 / 0 | 12 / 0 | 0 / 0 |
| Distant analogy | 0 / 7 | 0 / 7 | 6 / 0 | 0 / 12 | 0 / 0 | 0 / 0 | 0 / 0 |

### D2. Proportion: share of each mechanism in the AI's sightings (in %)
Each column adds up to 100 for each judge, apart from rounding. "0" means less than 0.5%.

| Mechanism | Fable 5.2 | Opus 5.5 | Opus 5.6 | Sonnet 5.6 | GPT-6.2 Astra | GPT-6.2 Sol | GPT-6.3 Astra |
|---|---|---|---|---|---|---|---|
| Compute examples | 21 / 17 | 20 / 14 | 16 / 11 | 20 / 16 | 26 / 14 | 27 / 14 | 21 / 13 |
| Check it is not chance | 22 / 15 | 21 / 13 | 14 / 10 | 19 / 14 | 22 / 16 | 22 / 14 | 18 / 13 |
| Build a tool to see or test | 18 / 13 | 18 / 13 | 16 / 13 | 17 / 13 | 17 / 17 | 24 / 17 | 21 / 15 |
| Rule out leads | 12 / 10 | 15 / 11 | 11 / 9 | 10 / 11 | 16 / 14 | 9 / 11 | 14 / 12 |
| Build a model and run it | 16 / 15 | 13 / 13 | 9 / 10 | 14 / 12 | 6 / 10 | 7 / 11 | 9 / 10 |
| Reframe the problem | 3 / 16 | 4 / 13 | 8 / 11 | 7 / 14 | 7 / 14 | 7 / 14 | 9 / 13 |
| Choose where to look | 2 / 5 | 4 / 9 | 7 / 9 | 4 / 5 | 1 / 9 | 1 / 8 | 1 / 13 |
| Recognize a known situation | 2 / 3 | 1 / 5 | 6 / 6 | 3 / 3 | 1 / 0 | 1 / 4 | 2 / 2 |
| Take a surprise seriously | 1 / 2 | 4 / 4 | 5 / 5 | 3 / 3 | 1 / 1 | 1 / 0 | 2 / 2 |
| Spot a gap or contradiction | 0 / 1 | 0 / 1 | 4 / 6 | 1 / 3 | 1 / 3 | 1 / 3 | 1 / 6 |
| Close analogy | 0 / 1 | 0 / 3 | 0 / 4 | 0 / 2 | 1 / 0 | 0 / 2 | 0 / 0 |
| Doubt one's own confidence | 2 / 2 | 1 / 1 | 1 / 0 | 2 / 0 | 1 / 1 | 1 / 0 | 1 / 0 |
| Taste and tenacity | 0 / 1 | 0 / 0 | 0 / 5 | 0 / 2 | 0 / 0 | 0 / 1 | 0 / 1 |
| Bet on a risky idea | 0 / 0 | 0 / 0 | 2 / 1 | 0 / 0 | 0 / 0 | 1 / 0 | 0 / 0 |
| Distant analogy | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 1 | 0 / 0 | 0 / 0 | 0 / 0 |

### D3. Quantity: average number of excerpts per run where the mechanism is seen

| Mechanism | Fable 5.2 | Opus 5.5 | Opus 5.6 | Sonnet 5.6 | GPT-6.2 Astra | GPT-6.2 Sol | GPT-6.3 Astra |
|---|---|---|---|---|---|---|---|
| Compute examples | 3.4 / 2.9 | 4.4 / 3.9 | 2.1 / 1.6 | 3.2 / 3.1 | 2.6 / 2.0 | 2.6 / 2.4 | 2.2 / 1.7 |
| Check it is not chance | 3.5 / 2.6 | 4.5 / 3.7 | 1.8 / 1.4 | 3.1 / 2.9 | 2.3 / 2.4 | 2.1 / 2.3 | 1.8 / 1.6 |
| Build a tool to see or test | 2.9 / 2.3 | 4.0 / 3.6 | 2.1 / 1.9 | 2.8 / 2.6 | 1.8 / 2.5 | 2.3 / 2.8 | 2.2 / 1.9 |
| Rule out leads | 1.9 / 1.7 | 3.3 / 3.1 | 1.4 / 1.2 | 1.7 / 2.1 | 1.6 / 1.9 | 0.9 / 1.8 | 1.5 / 1.6 |
| Build a model and run it | 2.5 / 2.5 | 2.9 / 3.8 | 1.2 / 1.4 | 2.3 / 2.4 | 0.6 / 1.5 | 0.6 / 1.8 | 0.9 / 1.2 |
| Reframe the problem | 0.5 / 2.7 | 0.9 / 3.7 | 1.1 / 1.6 | 1.2 / 2.8 | 0.8 / 2.0 | 0.7 / 2.3 | 0.9 / 1.6 |
| Choose where to look | 0.3 / 0.8 | 0.8 / 2.4 | 0.9 / 1.3 | 0.7 / 1.0 | 0.1 / 1.4 | 0.1 / 1.4 | 0.1 / 1.6 |
| Recognize a known situation | 0.3 / 0.5 | 0.2 / 1.4 | 0.8 / 0.9 | 0.6 / 0.7 | 0.1 / 0.1 | 0.1 / 0.6 | 0.2 / 0.3 |
| Take a surprise seriously | 0.2 / 0.3 | 0.8 / 1.1 | 0.6 / 0.8 | 0.6 / 0.6 | 0.1 / 0.1 | 0.1 / 0.1 | 0.2 / 0.2 |
| Spot a gap or contradiction | 0.0 / 0.2 | 0.0 / 0.3 | 0.5 / 0.8 | 0.2 / 0.7 | 0.1 / 0.4 | 0.1 / 0.5 | 0.1 / 0.8 |
| Close analogy | 0.0 / 0.1 | 0.0 / 0.7 | 0.1 / 0.6 | 0.1 / 0.4 | 0.1 / 0.0 | 0.0 / 0.3 | 0.0 / 0.0 |
| Doubt one's own confidence | 0.4 / 0.3 | 0.1 / 0.2 | 0.1 / 0.0 | 0.2 / 0.1 | 0.1 / 0.1 | 0.1 / 0.0 | 0.1 / 0.1 |
| Taste and tenacity | 0.1 / 0.1 | 0.0 / 0.1 | 0.1 / 0.8 | 0.0 / 0.4 | 0.0 / 0.1 | 0.0 / 0.1 | 0.0 / 0.2 |
| Bet on a risky idea | 0.0 / 0.1 | 0.0 / 0.1 | 0.2 / 0.1 | 0.0 / 0.1 | 0.0 / 0.0 | 0.1 / 0.0 | 0.0 / 0.0 |
| Distant analogy | 0.0 / 0.1 | 0.0 / 0.1 | 0.1 / 0.0 | 0.0 / 0.1 | 0.0 / 0.0 | 0.0 / 0.0 | 0.0 / 0.0 |

### D4. Simple version: the average of the two judges

![Proportion of each mechanism, average of the two judges](figures/figure_mechanisms_average_en.svg)

The two judges count equally. The blind human check sided with each of them 8 times out of 16: nothing justifies giving more weight to one of them. This average hides their disagreements, for example on "reframe the problem". So it should be read together with the figure in part 6.3.
