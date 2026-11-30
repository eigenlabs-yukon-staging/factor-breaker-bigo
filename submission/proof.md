# Baseline: (a, b, d) = (1, 0, 0) from B0

Use exactly the admitted literature theorem B0 in protected baseline.md, with
its pinned source and input/model convention. Its single machine M computes
Nat.minFac on every natural input, with every stack alphabet finite.

Take k = 1 in B0: there is an integer C_1 >= 1 with T_M(n) <= C_1 * 2^n for
every n >= 0. Let K = 1 + log2(C_1) > 0 (K >= 1 since C_1 >= 1). For every n >= 1,
C_1 * 2^n = 2^{log2(C_1) + n} <= 2^{log2(C_1) n + n} = 2^{K n}.
So T_M(n) <= 2^{K * n^1 * (log2 n)^0 * (log2 log2 n)^0} for n >= n0 = 16,
with K and n0 independent of N and n. This proves all three claims.

B0's qualitative 2^{o(n)} statement gives no growth control on C_k, so no
smaller triple follows from it alone. This entry is a baseline replication,
not an advance, and not an independently rebuilt Lean proof.
