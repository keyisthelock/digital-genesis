# Research review and reproducibility

**Scope:** documentation audit of the public source snapshot [4294c69](https://github.com/keyisthelock/digital-genesis/tree/4294c69a5dbe2cbae2de77bfab9e23e224d14684), 13 December 2026. This is an experimental research project, not a peer-reviewed publication or a general-intelligence benchmark. The audit checked selected source, reports and public result tables; it did not execute the experiments or independently reproduce the historical runs.

## Research questions and evidence

| Question | Evidence | Interpretation and limits |
|---|---|---|
| Can useful signals persist after experienced agents are removed? | [1.0.1 report](../genesis_1_0_1/REPORT.md), [held-out CSV](../genesis_1_0_1/pilot/heldout.csv): 384/524 acquired, 269/515 inherited, 270/534 blocked. | Descriptive 73.3%, 52.2%, 50.6% among surviving fosters from three seeds, two maps. Attempts are dependent; survivor selection and teacher-retention crowding remain confounds. Not evidence of stable culture or evolutionary advantage. |
| Does preserved experience help a new embodied environment? | [1.4.1 report](../genesis_1_4_1/evidence/REPORT.md), [paired CSV](../genesis_1_4_1/evidence/paired.csv): 75.0% vs 71.4%, difference +3.6 pp, 95% seed-bootstrap interval -3.1 to +10.3 pp, 20 paired seeds, 1,800 held-out episodes across five arms. | Overall success benefit unresolved. Engineered retrieval bridge, not spontaneous cross-world representation or native memory retrieval. Lower final Brier error and energy are secondary outcomes. |
| Does feedback recall change the next method? | [Homer CSV](../homer/becoming/evidence/HOMER_CAPABILITY_RESULTS.csv), [runner](../homer/becoming/runner.py): 1/2 memory on, 0/2 off at seed 18300. | Explicit shortcut-to-worked-method rule, not learned neural weights. Vertical and expanded records repeat the same task IDs/seed; do not pool them as independent replications. Qwen 0/2 in both recall conditions. |
| Can offline selection improve the method policy? | [Evolution protocol](../homer/becoming/HOMER_EVOLUTION_PROTOCOL.md), [JSON](../homer/becoming/evidence/evolution.json): 120/120 vs 120/120, 240 modeled method units each, promoted=false. | Six-bit search recovered the existing worked configuration. No gain over the strong baseline, no neural training or architecture rewriting. |
| Can the curriculum exercise diverse bounded tasks? | [Homer report](../homer/becoming/HOMER_1_8_BUILD_REPORT.md): deterministic tool arm 17/24; Qwen curriculum 6/7, program failed hidden checks. | Different subsets and decision sources; not a head-to-head benchmark or combined intelligence score. Poetry is scored on formal constraints only. |

The public evidence audit recomputed the 1.0.1 counts from the intact arm, grouped the 57 Homer CSV records (15 Qwen calls), and checked the evolution JSON and primary paired-comparison row. These checks verify consistency with the reports, not experimental validity or independent replication.

## Architecture and decision provenance

- Ecology: `world.py`, `organism.py`, `v03_social/` (neural controllers, inheritance and individual communication).
- Cultural transmission: `genesis_1_0_1/ecosystem.py`, `experiment.py`, `analyze.py` within that directory.
- Memory transfer: `genesis_1_4_1/transfer.py`, `memory_audit.py`, `run_transfer.py` within that directory; the supplied bridge and archive lock are part of the protocol.
- Educational loop: [runner](../homer/becoming/runner.py) selects permitted goals, recalls journal outcomes, chooses a method or requests a typed answer, scores with the separate verifier, and logs provenance. [Curriculum](../homer/becoming/curriculum.py), [knowledge store](../homer/becoming/knowledge.py), [journal](../homer/journal.py), [model transport](../homer/becoming/model.py).
- Offline method selection: [evolve.py](../homer/becoming/evolve.py), separate from the active learner. [Architecture notes](../homer/becoming/HOMER_COGNITIVE_ARCHITECTURE.md).

The educational results must not be attributed to the native Omega motor: the runner records `omega_motor_used=False` and `trained_policy_used=False`. Qwen assistance and deterministic tool answers are labeled separately even when a Qwen request occurred.

## Reproduction tiers

Use Python 3.12, from the repository root. Commands are from the version run guides; they have not been executed in this audit. Choose a new output directory every time.

### A. Public-checkout, no language-model server

```sh
python -B -m unittest homer.becoming.test_becoming -q
python -B -m homer.becoming.runner --suite vertical --out homer/becoming/output/vertical_review
python -B -m homer.becoming.runner --suite expanded --out homer/becoming/output/expanded_review
python -B -m homer.becoming.evolve homer/becoming/output/evolution_review
```

See [Homer run guide](../homer/becoming/RUN_HOMER_1_8.md) for output and replay details. The historical Omega and identity archives are optional for these educational commands; an absent archive is not an independently verified checkpoint. Expected comparisons: 1/2 vs 0/2 in the matched slope pair, 17/24 in the expanded tool arm, and candidate/worked reference each 120/120 with no promotion. Timing will vary by machine.

```sh
cd genesis_1_0_1
python experiment.py --output results/pilot_review
python analyze.py results/pilot_review
```

See [1.0.1 run guide](../genesis_1_0_1/README.md). For the graphical lab, Pygame is optional (root requirements.txt).

### B. Optional local model

Homer Qwen suites require the separately supplied local llama.cpp server and matching Qwen3.5-2B GGUF; the run guide specifies alias, port, hash, offline mode and request caps. Do not assume a different weight file reproduces the historical results. Godot is optional for the read-only observatory.

### C. Historical archives required

The [1.4.1 run guide](../genesis_1_4_1/README.md) lists the nonpublic checkpoints and logs required by the locked evaluation. Public CSVs can be analyzed without those files; the full audit and transfer replay cannot be claimed reproducible from the public checkout alone. Do not load untrusted pickle checkpoints.

## Review priorities (proposed, not completed)

1. Add clean-checkout continuous integration for the documented headless Homer and ecology tests. Record exact Python version, commit, commands and logs; the build report's 56 passing tests are a historical report, not a current CI status.
2. Repeat the Homer memory experiment on distinct seeds and task families; compare against always-worked and no-memory baselines at matched budgets, and report failures and per-family results.
3. Expand the cultural transmission pilot with independently seeded worlds, a matched-density replacement control and a frozen assay just before removal. Analyze uncertainty by seed rather than treating attempts as independent.
4. Improve transfer reproducibility with a redistributable, sanitized archive or synthetic fixture clearly labeled as such, plus a provenance manifest. Do not publish private identity or raw logs without review.
5. Choose a repository license and add citation metadata after confirming authorship and rights. A public GitHub repository without an explicit license does not itself grant general reuse rights. This audit did not choose a license, assign authorship or invent a DOI.

## Suggested portfolio wording

Digital Genesis — CPU-first artificial-life and agent-learning research prototype with seeded simulations, communication and memory ablations, deterministic task verification, evidence logs and offline method-policy selection. Published repository reports document both positive pilot outcomes and negative or inconclusive comparisons.

For a resume, use first-person contribution statements only after verifying which parts you personally designed, implemented, tested or documented. Disclose AI-assisted development accurately when relevant; do not claim peer review, autonomous architecture rewriting, general intelligence, or superiority to Qwen based on these experiments.
