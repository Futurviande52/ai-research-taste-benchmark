# Which AIs can do research, and how do they search?

A small benchmark of 17 closed-ended research puzzles, run on 7 models. It asks three questions:

1. **Which AIs are best at finding solutions?**
2. **Which ones are the most efficient?**
3. **How do they search, and which ones search the most like humans?**

**Read the report:** [English](report_en.md) · [Français](rapport_fr.md)

## Results in short (version 1, 2026-12-31)

| Model | Solved / played | Refusals | 95% interval |
|---|---|---|---|
| GPT-6.3 Astra | 12 of 17 | 0 | 47 to 87% |
| GPT-6.2 Astra | 9 of 17 | 0 | 31 to 74% |
| Claude Opus 5.6 | 6 of 16 | 1 | 18 to 61% |
| Claude Sonnet 5.6 | 4 of 17 | 0 | 10 to 47% |
| GPT-6.2 Sol | 2 of 17 | 0 | 3 to 34% |
| Claude Fable 5.2 | 2 of 15 | 2 | 4 to 38% |
| Claude Opus 5.5 | 1 of 14 | 3 | 1 to 31% |

**This is not a ranking yet.** There is one run per problem, GPT-6.3 Astra wrote 6 of the 17 problems, and Claude wrote the other 11. Out of 21 comparisons between two models, only one survives the statistical correction. Part 7 of the report lists the biases.

- **How they search** (exploratory). All seven models mostly compute examples, build tools, and check that a result is not chance. Accounts of human researchers highlight analogy, surprise, and known situations.
- **Closest to humans** (exploratory). Claude Opus 5.6, but no AI really searches like the human accounts. The closest one is not the one that solves the most.

![Proportion of each mechanism, by AI and by judge](figures/figure_mechanisms_by_ai_en.svg)

## What is here

| Path | Content |
|---|---|
| `report_en.md`, `rapport_fr.md` | The full report, in English and in French |
| `index.html`, `fr.html` | The same report as web pages: download the file and open it in a browser |
| `examples/` | Two problems that were too simple for the benchmark, with their data and the code that checks their hidden idea |
| `figures/` | The figures |

**What is not here:** the 17 problem statements, the answers and the hidden ideas. Publishing them would make the benchmark unusable.

## Who made this

Ilan had the vision and made the decisions. AIs wrote the problems, the code, and the report, and also ran the tests. **Claude Opus 5.6 wrote this report and is one of the models tested.** Part 9 gives the details.

This is independent work, not affiliated with Anthropic, OpenAI, Google, Meta or DeepSeek. Nobody outside the project has reviewed the problems yet. If you find an error, please open an issue.

## License

Text and figures: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code in `examples/`: MIT, see [LICENSE](LICENSE).

---

**En français.** Un petit benchmark de 17 énigmes de recherche, passé par 7 IA. Il cherche quelles IA trouvent le mieux, lesquelles sont les plus efficientes, et comment elles cherchent, à côté des humains. Ce n'est pas encore un classement. [Lire le rapport](rapport_fr.md).
