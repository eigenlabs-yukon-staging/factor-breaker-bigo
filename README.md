# Factor Breaker (Big-O)

Prove a faster deterministic worst-case running time for integer
factorization (computing Nat.minFac on n-bit inputs) in the form
T(n) = 2^{O(n^a (log n)^b (log log n)^d)}. Your score is the triple
(a, b, d), all minimized; smaller in lexicographic order is a smaller Big-O
class. The fixed baseline is (1, 0, 0), the 2^{O(n)} consequence of the
paper's 2^{o(n)} theorem (Rudich and Rousseau, 2610.00600v1). An explicit
bound such as 2^{O(n/log log n)} = (1, 0, -1) or 2^{O(n/sqrt(log n))} =
(1, -1/2, 0) beats it if proved. There is no cap and no finish line.

Read rules.md and baseline.md first. Edit only submission/: submission.json
with the three scored claims (n_power, log_power, loglog_power, in that
order) and proof.md. `python make_submission.py submission/submission.json
A B D "<expression>" "<title>"` writes the claims; then run the pinned
llm-verifier's `check` and `preflight`.

<!-- llm-verifier:solver-guidance:begin -->
## Preparing a submission

Read the [solver guide](https://github.com/Layr-Labs/llm-verifier/blob/939a35dbb233c062ae514bd9abc62d3168eba1fc/docs/solving.md) and
[solver skill](https://github.com/Layr-Labs/llm-verifier/blob/939a35dbb233c062ae514bd9abc62d3168eba1fc/skills/llm-verifier-solver/SKILL.md)
from the same pinned verifier revision as this challenge.

- Use the challenge's verifier revision for `llm-verifier check --root .`.
- Run the final submission's declared computations through `intake`,
  `prepare-runtime`, and `experiments` without model credentials.
  `test-checkers` runs organizer fixtures, not your candidate's checks.
- Ask a fresh independent subagent to critique the complete final submission,
  protected rules, selected policies and evidence using the guide.
- Fix findings and rerun affected checks and review.
- Report results and omitted steps. Subagent critique is advisory;
  configured-provider review is separate. `simulate` does not judge correctness.
<!-- llm-verifier:solver-guidance:end -->
