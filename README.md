# Pi codemode vs. standard tool calls: a small ML benchmark

Two Pi workers using GPT‑6.2 Sol at high reasoning effort implemented the same digit-classifier CLI. Both reproduced the reference on all nine grid points. The native codemode run took 50.33 seconds versus 84.47 seconds with direct tools. This is one pair with different machine load, not a general speed estimate.

- [Task given to both agents](BENCHMARK.md) (use commit `e044475` for a fresh, prompt-only checkout)
- [Timings, token accounting, correctness checks, and limitations](RESULTS.md)
- Scripts: [standard](runs/standard/train.py), [native codemode](runs/native/train.py), and [reference](runs/reference/train.py)
- [Reference grid output (JSON lines)](runs/reference/grid.jsonl)

To reproduce the ML result from the repo root, run:

```sh
uv run --no-project -p 3.12 --with scikit-learn==1.7.2 python runs/native/train.py --grid
uv run --no-project -p 3.12 --with scikit-learn==1.7.2 python runs/native/train.py --C 10 --gamma 0.1
```

Substitute `standard` or `reference` for `native` to compare implementations. These commands reproduce the validation scores, not agent wall times or token counts.
