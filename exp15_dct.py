"""Experiment 15: 1-D DCT-II and IDCT (DCT-III).

Implements the standard orthonormal Type-II DCT manually, then verifies it
against scipy.fftpack.dct (norm='ortho') if scipy is installed.
"""

import math


def dct_ii(x: list[float]) -> list[float]:
    """Orthonormal DCT-II: X[k] = a(k) * sum x[n] cos(pi*(2n+1)*k / (2N))."""
    N = len(x)
    out = []
    for k in range(N):
        alpha = math.sqrt(1 / N) if k == 0 else math.sqrt(2 / N)
        s = sum(x[n] * math.cos(math.pi * (2 * n + 1) * k / (2 * N)) for n in range(N))
        out.append(alpha * s)
    return out


def idct_ii(X: list[float]) -> list[float]:
    """Inverse (DCT-III) using orthonormal scaling."""
    N = len(X)
    out = []
    for n in range(N):
        s = 0.0
        for k in range(N):
            alpha = math.sqrt(1 / N) if k == 0 else math.sqrt(2 / N)
            s += alpha * X[k] * math.cos(math.pi * (2 * n + 1) * k / (2 * N))
        out.append(s)
    return out


if __name__ == '__main__':
    x = [10.0, 12.0, 14.0, 13.0, 11.0, 9.0, 8.0, 7.0]
    print(f"input         : {x}")

    X = dct_ii(x)
    print(f"DCT-II        : {[round(v, 4) for v in X]}")

    energy = sum(v * v for v in X)
    e_top4 = sum(v * v for v in X[:4])
    print(f"total energy            : {energy:.4f}")
    print(f"energy in first 4 coefs : {e_top4:.4f}  ({e_top4/energy:.1%})")

    # Reconstruct
    rt = idct_ii(X)
    print(f"reconstructed : {[round(v, 6) for v in rt]}")
    err = max(abs(a - b) for a, b in zip(x, rt))
    print(f"max abs error : {err:.2e}")

    # Cross-check with scipy if available
    try:
        from scipy.fftpack import dct as sdct, idct as sidct
        X_sci = sdct(x, norm='ortho').tolist()
        rt_sci = sidct(X_sci, norm='ortho').tolist()
        print(f"\nscipy DCT     : {[round(v, 4) for v in X_sci]}")
        print(f"matches manual: {all(abs(a - b) < 1e-9 for a, b in zip(X, X_sci))}")
    except ImportError:
        print("\n(scipy not installed; install with `pip install scipy` to cross-check)")

    # Compression toy: zero out high-frequency coefficients and reconstruct
    X_truncated = X[:4] + [0.0] * (len(X) - 4)
    approx = idct_ii(X_truncated)
    print(f"\nReconstruction with only top-4 coefs:")
    print(f"  approx: {[round(v, 3) for v in approx]}")
    rmse = math.sqrt(sum((a - b) ** 2 for a, b in zip(x, approx)) / len(x))
    print(f"  RMSE  : {rmse:.4f}")
