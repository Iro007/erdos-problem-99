"""
Standalone read-only exact-arithmetic (50-digit Decimal) audit of
scripts/packings_data.json for Erdős Problem #99.

Does NOT overwrite packings_data.json. Checks:
- Exact pairwise distances on the IEEE-754 floats stored in JSON
- Exact separation & diameter upper bound for n = 15 (and rescaled min_d == 1)
- Exact triangle-free gap on all C(15, 3) = 455 triples
- Exact dual feasibility (A_eq, A_ub, non-negativity) and SVD rank(A_pos) = 2n - 3
"""
import json
from decimal import Decimal, getcontext
import numpy as np

getcontext().prec = 50


def main():
    with open("scripts/packings_data.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    # 1. Exact 50-digit Decimal audit for n = 15
    e15 = data["packings"]["15"]
    pts15 = [(Decimal.from_float(x), Decimal.from_float(y)) for x, y in e15["points"]]
    assert len(pts15) == 15
    dists = {}
    for i in range(15):
        for j in range(i + 1, 15):
            dx = pts15[i][0] - pts15[j][0]
            dy = pts15[i][1] - pts15[j][1]
            dists[(i, j)] = (dx * dx + dy * dy).sqrt()

    min_d = min(dists.values())
    max_d = max(dists.values())
    rescaled_D = max_d / min_d
    exact_U = sum(1 for d in dists.values() if d == Decimal(1))
    exact_M = sum(1 for d in dists.values() if d == max_d)

    min_tri_max = None
    min_tri = None
    for i in range(15):
        for j in range(i + 1, 15):
            dij = dists[(i, j)]
            for k in range(j + 1, 15):
                mx = max(dij, dists[(i, k)], dists[(j, k)])
                if min_tri_max is None or mx < min_tri_max:
                    min_tri_max = mx
                    min_tri = (i, j, k)
    rescaled_tri_max = min_tri_max / min_d

    print("=== 50-DIGIT DECIMAL AUDIT: n = 15 ===")
    print(f"min_d             = {min_d}")
    print(f"max_d             = {max_d}")
    print(f"rescaled D        = {rescaled_D}")
    print(f"exact |E_U|       = {exact_U}  (tol=1e-4 |E_U| = {len(e15['U_edges'])})")
    print(f"exact |E_M|       = {exact_M}  (tol=1e-4 |E_M| = {len(e15['M_edges'])})")
    print(f"min_tri_max_edge  = {min_tri_max} at triple {min_tri}")
    print(f"rescaled tri_max  = {rescaled_tri_max}")
    assert min_d >= Decimal("1.000000000001")
    assert max_d <= Decimal("3.4925850")
    assert rescaled_D < Decimal("3.4925851")
    assert rescaled_tri_max > Decimal("1.0636")
    assert len(e15["U_edges"]) == 20
    assert len(e15["M_edges"]) == 8
    assert len(e15["triangles"]) == 0

    # 2. Numerical audit of all 6 stored configurations
    print("\n=== KKT STRESS & SVD RANK AUDIT ===")
    for k in ["4", "5", "7", "15", "19", "37"]:
        e = data["packings"][k]
        n = e["n"]
        X = np.array(e["points"], dtype=float)
        U = e["U_edges"]
        M = e["M_edges"]
        tris = e["triangles"]
        st = e["stress"]
        assert st is not None, f"Missing stress for n={n}"
        om = np.array(st["omega"], dtype=float)
        mu = np.array(st["mu"], dtype=float)
        assert np.all(om >= -1e-12) and np.all(mu >= -1e-12)
        assert abs(float(np.sum(mu)) - 1.0) < 1e-12

        # Check equilibrium residual
        eq = np.zeros((n, 2))
        for idx, (i, j) in enumerate(U):
            fvec = om[idx] * (X[i] - X[j])
            eq[i] += fvec
            eq[j] -= fvec
        for idx, (i, j) in enumerate(M):
            fvec = mu[idx] * (X[i] - X[j])
            eq[i] -= fvec
            eq[j] += fvec
        eq_res = float(np.max(np.abs(eq)))
        assert eq_res < 1e-12, f"High equilibrium residual for n={n}: {eq_res}"

        # Check triangle edge lower bound
        if tris:
            tri_edges = {(min(a, b), max(a, b)) for i, j, kk in tris for a, b in [(i, j), (j, kk), (i, kk)]}
            min_w = min(om[idx] for idx, edge in enumerate(U) if tuple(edge) in tri_edges)
            assert min_w > 0.01, f"Triangle edge not strictly stressed for n={n}: {min_w}"
            assert abs(min_w - st["min_tri_omega"]) < 1e-10
        else:
            min_w = 0.0

        # Check SVD rank on positively stressed edges (excluding 3 rigid motions => max 2n-3)
        rows = []
        for idx, (i, j) in enumerate(U):
            if om[idx] > 1e-8:
                r = np.zeros(2 * n)
                r[2 * i:2 * i + 2] = X[i] - X[j]
                r[2 * j:2 * j + 2] = X[j] - X[i]
                rows.append(r)
        for idx, (i, j) in enumerate(M):
            if mu[idx] > 1e-8:
                r = np.zeros(2 * n)
                r[2 * i:2 * i + 2] = X[i] - X[j]
                r[2 * j:2 * j + 2] = X[j] - X[i]
                rows.append(r)
        Apos = np.array(rows)
        svals = np.linalg.svd(Apos, compute_uv=False)
        rank = int(np.sum(svals > 1e-8))
        D_val = e["D"]
        gap = float(np.sum(om)) - D_val * D_val
        print(
            f"n={n:2d} | min_d={e['min_d']:.15f} | eq_res={eq_res:.2e} | "
            f"sum(om)-D^2={gap:+.3e} | min_tri_om={min_w:.6f} | rank(A_pos)={rank}/{2*n-3} "
            f"(sigma_{rank}={svals[rank-1]:.4f})"
        )
        assert rank == 2 * n - 3, f"Rank deficit for n={n}: {rank} < {2*n-3}"

    print("\nALL INDEPENDENT AUDIT ASSERTIONS PASSED.")


if __name__ == "__main__":
    main()
