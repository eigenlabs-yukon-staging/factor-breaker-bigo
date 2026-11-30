# 2^{O(n/log log n)} from B0

B0 gives, for every k >= 1, T_M(n) <= C_k 2^{n/k}. Choose k = floor(log2 log2 n).
Then T_M(n) <= C_k 2^{n / log2 log2 n}, so T_M(n) = 2^{O(n/log log n)},
i.e. (a, b, d) = (1, 0, -1), for one uniform machine.
