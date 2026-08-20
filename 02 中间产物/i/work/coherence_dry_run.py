from math import exp


def weighted_mean(values, weights):
    total = sum(weights)
    return sum(v * w for v, w in zip(values, weights)) / total


def moments(a, b=None):
    if b is None:
        mean = sum(a) / len(a)
        return sum((x - mean) ** 2 for x in a) / len(a)
    mean_a = sum(a) / len(a)
    mean_b = sum(b) / len(b)
    return sum((x - mean_a) * (y - mean_b) for x, y in zip(a, b)) / len(a)


def run_case(name, bias_second_moment, observed_s, true_q):
    q = [1.0, 2.0, 3.0]
    raw_s_prediction = [0.8, 1.0, 1.2]
    y0_residual = [0.02, -0.01, 0.0]

    r00 = 0.04
    rss = 0.09
    rs0 = 0.03
    conditional_coefficient = rs0 / r00
    conditional_noise_variance = rss - rs0 * rs0 / r00
    conditional_s_prediction = [
        s + conditional_coefficient * residual
        for s, residual in zip(raw_s_prediction, y0_residual)
    ]

    vq = moments(q)
    cqs = moments(q, conditional_s_prediction)
    vs = moments(conditional_s_prediction) + conditional_noise_variance
    kq = cqs / vs
    gq = cqs * cqs / vs - kq * kq * bias_second_moment

    likelihood_variance = conditional_noise_variance + bias_second_moment
    weights = [
        exp(-0.5 * (observed_s - prediction) ** 2 / likelihood_variance)
        for prediction in conditional_s_prediction
    ]
    base_mean = sum(q) / len(q)
    unconditional_mean = weighted_mean(q, weights)
    gated_mean = unconditional_mean if gq > 0.0 else base_mean

    base_squared_error = (base_mean - true_q) ** 2
    unconditional_squared_error = (unconditional_mean - true_q) ** 2
    gated_squared_error = (gated_mean - true_q) ** 2

    print(name)
    print(f"conditional_noise_variance={conditional_noise_variance:.6f}")
    print(f"conditional_predictions={[round(x, 6) for x in conditional_s_prediction]}")
    print(f"Vq={vq:.6f} cqs={cqs:.6f} vs={vs:.6f} Kq={kq:.6f} Gq={gq:.6f}")
    print(f"weights={[round(x, 6) for x in weights]}")
    print(
        "means="
        f"base:{base_mean:.6f},unconditional:{unconditional_mean:.6f},gated:{gated_mean:.6f}"
    )
    print(
        "squared_errors="
        f"base:{base_squared_error:.6f},unconditional:{unconditional_squared_error:.6f},"
        f"gated:{gated_squared_error:.6f}"
    )
    print()


run_case("informative_safe", bias_second_moment=0.0025, observed_s=1.22, true_q=3.0)
run_case("bias_dominated", bias_second_moment=0.25, observed_s=1.22, true_q=1.0)

# Degenerate probes.
identical_q = [2.0, 2.0, 2.0]
identical_s = [1.0, 1.0, 1.0]
print("degenerate")
print(f"constant_q_covariance={moments(identical_q, [0.8, 1.0, 1.2]):.6f}")
print(f"constant_s_covariance={moments([1.0, 2.0, 3.0], identical_s):.6f}")
print("Gq=0 in both cases; the specified non-positive branch retains the baseline posterior")
