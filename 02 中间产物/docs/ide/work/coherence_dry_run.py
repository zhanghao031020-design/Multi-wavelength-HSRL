import math


def rank(matrix, tol=1e-10):
    a = [row[:] for row in matrix]
    rows = len(a)
    cols = len(a[0])
    r = 0
    for c in range(cols):
        pivot = max(range(r, rows), key=lambda i: abs(a[i][c]), default=r)
        if r >= rows or abs(a[pivot][c]) <= tol:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        scale = a[r][c]
        a[r] = [v / scale for v in a[r]]
        for i in range(rows):
            if i == r:
                continue
            factor = a[i][c]
            a[i] = [x - factor * y for x, y in zip(a[i], a[r])]
        r += 1
        if r == rows:
            break
    return r


def solve(a, b):
    aug = [row[:] + [rhs] for row, rhs in zip(a, b)]
    n = len(a)
    for c in range(n):
        pivot = max(range(c, n), key=lambda i: abs(aug[i][c]))
        if abs(aug[pivot][c]) < 1e-12:
            raise ValueError("singular")
        aug[c], aug[pivot] = aug[pivot], aug[c]
        scale = aug[c][c]
        aug[c] = [v / scale for v in aug[c]]
        for i in range(n):
            if i == c:
                continue
            factor = aug[i][c]
            aug[i] = [x - factor * y for x, y in zip(aug[i], aug[c])]
    return [aug[i][-1] for i in range(n)]


def jacobian(h1, h2, a=(1.0, -1.0), b=(0.2, 1.0)):
    return [
        [a[0], b[0] * h1, 1.0, 0.0],
        [a[1], b[1] * h1, 1.0, 0.0],
        [a[0], b[0] * h2, 0.0, 1.0],
        [a[1], b[1] * h2, 0.0, 1.0],
    ]


def matvec(a, x):
    return [sum(v * q for v, q in zip(row, x)) for row in a]


h1, h2 = 0.30, 0.80
truth = [0.40, 0.60, 0.20, -0.10]  # dry state, kappa, two log-loadings
j_pair = jacobian(h1, h2)
y = matvec(j_pair, truth)
fit = solve(j_pair, y)

j_static = [row[:2] + [row[2]] for row in j_pair[:2]]
j_same_rh = jacobian(h1, h1)
j_identical_channels = jacobian(h1, h2, a=(1.0, 1.0), b=(0.5, 0.5))

# A fair simpler baseline uses each snapshot alone with the same model and fixes
# kappa to its prior value because two channels cannot fit dry state, kappa, and loading.
kappa_prior = 0.20
naive_dry = []
for state, h in ((y[:2], h1), (y[2:], h2)):
    reduced = [[1.0, 1.0], [-1.0, 1.0]]
    rhs = [state[0] - 0.2 * h * kappa_prior,
           state[1] - 1.0 * h * kappa_prior]
    naive_dry.append(solve(reduced, rhs)[0])

wrong_h_fit = solve(jacobian(h2, h1), y)

print(f"pair_rank={rank(j_pair)} of 4")
print(f"static_rank={rank(j_static)} of 3")
print(f"same_rh_pair_rank={rank(j_same_rh)} of 4")
print(f"identical_channel_pair_rank={rank(j_identical_channels)} of 4")
print("paired_fit=" + ",".join(f"{v:.3f}" for v in fit))
print("naive_static_dry=" + ",".join(f"{v:.3f}" for v in naive_dry))
print(f"naive_kappa={kappa_prior:.3f}")
print("wrong_RH_label_fit=" + ",".join(f"{v:.3f}" for v in wrong_h_fit))
print(f"paired_abs_kappa_error={abs(fit[1] - truth[1]):.3f}")
print(f"naive_abs_kappa_error={abs(kappa_prior - truth[1]):.3f}")
print(f"wrong_label_abs_kappa_error={abs(wrong_h_fit[1] - truth[1]):.3f}")
