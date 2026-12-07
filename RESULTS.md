# Pi tool-mode benchmark: one observed pair

Prompt: [BENCHMARK.md](BENCHMARK.md), commit `e044475`. The parent ran the prompt first in a separate worktree, warming the shared uv cache. Each worker started from that prompt commit in its own worktree, with fresh context, `openai/gpt-6.2-sol`, high reasoning effort, Python 3.12, and scikit-learn 1.7.2.

| Mode | Child wall time | Model tool calls | Uncached input | Output | Cache read | Total incl. cache |
|---|---:|---:|---:|---:|---:|---:|
| Standard | 84.472 s | 9 (7 bash, 1 read, 1 write) | 10,897 | 2,508 | 27,904 | 41,309 |
| Native codemode | 50.330 s | 6 (all codemode) | 11,794 | 1,917 | 18,688 | 32,399 |

Wall time is child `endedAt - startedAt`, not training time or supervisor setup/verification time. Tool calls count model-facing calls rather than operations inside codemode. Tokens are summed over assistant turns, with zero cache-write tokens in both cases. Input plus output excluding cache reads was 13,405 standard vs. 13,711 native.

## Estimated API cost

Using [OpenAI’s standard API pricing](https://developers.openai.com/api/docs/pricing/) for `gpt-6.2-sol`, the estimated cost in USD is `(2.00 × uncached input tokens + 0.10 × cache-read tokens + 10.00 × output tokens) / 1,000,000`. Applying those rates to the token counts above gives:

| Measured run | Estimated cost (USD) |
|---|---:|
| Standard tools | $0.0496644 |
| Native codemode | $0.0446268 |
| **Combined** | **$0.0942912** |

Native codemode cost about half a cent less (10.1%) in this pair. The largest contributor was 591 fewer output tokens, saving $0.00591 before accounting for differences in input tokens. These estimates match Pi’s recorded costs; they are not invoice amounts. They exclude the reference run, supervisor, and discarded attempt.

## Validation and run details

**Correctness:** Independent reruns of both scripts matched the reference on the entire grid, the selected row and the single-fit CLI. Correct counts out of 360, with columns gamma = 0.01, 0.1, 1, were `[241, 346, 241]` at C=0.1, `[344, 357, 351]` at C=1, and `[355, 358, 351]` at C=10. Each implementation used the specified stratified split and fit only on training rows. Best: C=10, gamma=0.1, 358/360 (99.44% selected validation accuracy).

**Run provenance:** Standard `01e4e61a-c24f-4eb6-ba4c-2be1b0b67feb`; native `3b50d58e-2d38-478b-90f5-3bb679bf00ae`. An initial codemode-assigned worker (`bda116cc-c7f8-41f4-81a4-02ee2b4d48a4`) used Bash to invoke the runtime instead of the native tool; it passed the ML checks but is excluded from the comparison. A fresh copy of the worker profile with codemode enabled was used for the valid native run. The standard run overlapped the excluded attempt; the valid native run ran afterward. One pair, nonidentical machine load, and variable model latency do not establish a general speedup.
