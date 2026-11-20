# Digital Genesis research and replication

Start with the published evidence checker from a fresh checkout with Python 3.12. These checks use the standard library.

```sh
python -B scripts/verify_public_evidence.py
python -B -m unittest discover -s genesis_1_0_1 -q
python -B -m unittest -q homer.becoming.test_becoming
python -B -m homer.becoming.runner --suite vertical --out results/reviewer-vertical
python -B -m homer.becoming.evolve results/reviewer-evolution
```

Use new output directories for experiment reruns. The public evidence checker compares notes recorded in CSV and JSONL and reconciles transfer summary counts and the point estimate. The paired interval comes from the shipped summary. Re-estimating the interval requires the underlying per-seed observations.

| Research line | Entry points | What a clone can verify |
| --- | --- | --- |
| Early ecology and survival | [Version notes](../V02.md) · [Social lab](../v03_social) · [First neural survival](../v03_social/experiments/first_survival_v031/REPORT.md) | Early survival and reproduction results are conditional on the simulator and controls. The 45 extinct populations in the initial neural screen are retained in the research record. |
| 1.0.1 transmission | [Run guide](../genesis_1_0_1/README.md) · [Experiment](../genesis_1_0_1/experiment.py) · [Analysis](../genesis_1_0_1/analyze.py) · [Pilot protocol](../genesis_1_0_1/pilot/protocol.json) · [Held-out CSV](../genesis_1_0_1/pilot/heldout.csv) | Run the headless ecosystem or regenerate a pilot in a fresh directory. The analysis needs the per-arm interaction CSVs written by a new run. The bundled pilot supplies summaries rather than those raw interactions. |
| 1.4.1 memory transfer | [Archive prerequisites](../genesis_1_4_1/README.md) · [Protocol lock](../genesis_1_4_1/protocol.lock.json) · [Runner](../genesis_1_4_1/run_transfer.py) · [Report](../genesis_1_4_1/evidence/REPORT.md) · [Paired estimates](../genesis_1_4_1/evidence/paired.csv) | Check aggregate compatibility and the preserved vs standard point estimate. The original age-944 checkpoint, pilot replay files and earlier chronologies are unavailable in the public clone. They are needed for archive-dependent tests and exact replay. |
| Homer 1.8 | [Run guide](../homer/becoming/RUN_HOMER_1_8.md) · [Runner](../homer/becoming/runner.py) · [Evolution](../homer/becoming/evolve.py) · [Capability CSV](../homer/becoming/evidence/HOMER_CAPABILITY_RESULTS.csv) · [Dashboard](../homer/becoming/evidence/Homer_Capability_Dashboard.html) | Run deterministic suites and compare saved traces. Qwen replication requires the pinned model weights and a local runtime. No model download or inference is needed for the default checks. |

## Attribution and interpretation

In 1.4.1, the shared archived neural state and motor policy are part of the simulated Omega. The experiment supplies the retrieval bridge, similarity weights, and task scaffolding. The public held-out summaries give 75.0% vs 71.4% across the preserved and standardized arms. The reported paired interval spans zero. The study leaves spontaneous discovery of cross-world representations open.

Homer records the goal origin, verifier, answer origin, tool use, and whether Omega's motor or trained policy was used. The matched slope observation concerns the engineered bounded method policy with recall. The paired Qwen slope controls missed both tasks. The separate Qwen curriculum produced six verified outcomes and a held-out program failure. The held-out method selector tied the reference on the measured score and modeled cost. Promotion remained false. These measurements retain negative runs and give each answer to its recorded producer.
