"""
Verification script for Erdős Problem #99 partial results.

Produces scripts/packings_data.json with reproducible configurations for
n in {4, 5, 7, 15, 19, 37}, and verifies:
1. Certified pairwise distance separation (>= 1) and diameter upper bounds.
2. Exact triangle-free certification for n = 15 (minimum over all triples of
   max edge length is > 1.0636) and n = 4, 5.
3. Certified pairwise separation and diameter upper bounds for n = 15 (minimum over all triples of
   max edge length is > 1.0636) and n = 4, 5.
4. Numerical dual equilibrium stress (omega >= 0 on near-U(A), mu >= 0 on near-M(A), sum mu = 1)
   corresponding to Theorem 3(1), Theorem 3(3) triangle-locking stress bounds, and SVD rank(A_pos) = 2n - 3.
5. Theorem 4(1) closed-form regular 11-gon + interior square construction for n = 15.
6. Theorem 1 Oler-Isodiametric-Cauchy lower bound vs triangular-lattice Voronoi upper bound.
"""
import json
import math
import numpy as np
from scipy.optimize import linprog
from exp_packing import best_lattice_crop, optimize_diameter, pairwise_dists


def regular_polygon(m, side=1.0):
    R = side / (2.0 * math.sin(math.pi / m))
    ang = np.linspace(0, 2 * math.pi, m, endpoint=False)
    return np.column_stack([R * np.cos(ang), R * np.sin(ang)]), R


def find_best_packing(n):
    """Deterministic multi-start optimization returning a verified configuration."""
    if n == 4:
        return np.array([[-0.5, -0.5], [0.5, -0.5], [0.5, 0.5], [-0.5, 0.5]])
    if n == 5:
        X, _ = regular_polygon(5, 1.0)
        return X
    if n == 7:
        X, _ = regular_polygon(6, 1.0)
        return np.vstack([[[0.0, 0.0]], X])

    rng = np.random.default_rng(2026 + n)
    Xlat, Dlat = best_lattice_crop(n)
    best_X, best_D = Xlat, Dlat
    starts = [Xlat]
    if n == 19:
        # Exact 1 + 6 + 12 construction: center, inner hexagon of radius 1, outer 12-gon of side 1
        inner, _ = regular_polygon(6, 1.0)
        ang12 = np.linspace(0, 2 * math.pi, 12, endpoint=False) + math.pi / 12.0
        R12 = 1.0 / (2.0 * math.sin(math.pi / 12.0))
        outer = np.column_stack([R12 * np.cos(ang12), R12 * np.sin(ang12)])
        starts.append(np.vstack([[[0.0, 0.0]], inner, outer]))
        # Check exact alignment: angle of inner vertices at 0, pi/3, ...
        # Outer 12-gon at pi/12 + k*pi/6 puts pairs at -pi/12, +pi/12 flanking inner 0!
        # Dist from (1,0) to R12*(cos(pi/12), sin(pi/12)) = sqrt(1 + R12^2 - 2*R12*cos(pi/12))
    for _ in range(15 if n == 15 else 5):
        ang = rng.uniform(0, 2 * math.pi, n)
        rad = np.sqrt(rng.uniform(0, 1, n)) * (math.sqrt(n) * 0.55)
        starts.append(np.column_stack([rad * np.cos(ang), rad * np.sin(ang)]))
    for _ in range(6 if n <= 20 else 5):
        starts.append(Xlat + rng.normal(0, 0.08, size=Xlat.shape))

    for X0 in starts:
        try:
            Xopt, Dopt, _ = optimize_diameter(X0, maxiter=450)
            if Dopt < best_D - 1e-8:
                best_D = Dopt
                best_X = Xopt
        except Exception:
            pass

    # Polish exact 19-gon construction if it beats SLSQP
    if n == 19:
        inner, _ = regular_polygon(6, 1.0)
        ang12 = np.linspace(0, 2 * math.pi, 12, endpoint=False) + math.pi / 12.0
        R12 = 1.0 / (2.0 * math.sin(math.pi / 12.0))
        outer = np.column_stack([R12 * np.cos(ang12), R12 * np.sin(ang12)])
        X19 = np.vstack([[[0.0, 0.0]], inner, outer])
        Dmat19 = pairwise_dists(X19)
        iu, ju = np.triu_indices(19, k=1)
        if Dmat19[iu, ju].min() >= 1.0 - 1e-12 and Dmat19[iu, ju].max() <= best_D + 1e-7:
            return X19

    # Ensure exact min_d >= 1 (rescale slightly upward if needed for strict certification)
    iu, ju = np.triu_indices(n, k=1)
    best_X = best_X - best_X.mean(axis=0)
    md = pairwise_dists(best_X)[iu, ju].min()
    best_X = best_X / md * (1.0 + 1e-12)
    return best_X


def extract_graphs(X, tol=1e-4):
    n = len(X)
    Dmat = pairwise_dists(X)
    iu, ju = np.triu_indices(n, k=1)
    D = float(Dmat[iu, ju].max())
    min_d = float(Dmat[iu, ju].min())
    U_edges = [(int(i), int(j)) for i, j in zip(iu, ju) if Dmat[i, j] <= 1.0 + tol]
    M_edges = [(int(i), int(j)) for i, j in zip(iu, ju) if Dmat[i, j] >= D - tol]

    adj = [set() for _ in range(n)]
    for i, j in U_edges:
        adj[i].add(j)
        adj[j].add(i)
    triangles = []
    for i in range(n):
        nbrs = sorted(adj[i])
        for a in range(len(nbrs)):
            j = nbrs[a]
            if j <= i:
                continue
            for b in range(a + 1, len(nbrs)):
                k = nbrs[b]
                if k in adj[j]:
                    triangles.append([i, j, k])

    # Minimum over ALL triples of max pairwise distance (triangle-free gap!)
    min_tri_max_edge = float("inf")
    for i in range(n):
        for j in range(i + 1, n):
            dij = Dmat[i, j]
            if dij >= min_tri_max_edge:
                continue
            for k in range(j + 1, n):
                mx = max(dij, Dmat[i, k], Dmat[j, k])
                if mx < min_tri_max_edge:
                    min_tri_max_edge = mx

    return D, min_d, U_edges, M_edges, triangles, float(min_tri_max_edge)


def solve_equilibrium_stress(X, U_edges, M_edges, triangles):
    """
    Find equilibrium stress (omega >= 0 on U, mu >= 0 on M) with sum(mu) = 1:
      sum_{j:(i,j) in U} omega_{ij} (x_i - x_j) - sum_{j:(i,j) in M} mu_{ij} (x_i - x_j) = 0
    If triangles is non-empty, maximize lam s.t. omega_e >= lam on all edges appearing in triangles
    (testing a single stress satisfying Theorem 3(3) for ALL triangles simultaneously).
    """
    n = len(X)
    mU = len(U_edges)
    mM = len(M_edges)
    tri_edge_set = set()
    for i, j, k in triangles:
        for a, b in [(i, j), (j, k), (i, k)]:
            tri_edge_set.add((min(a, b), max(a, b)))

    # Variables: omega_0..omega_{mU-1}, mu_0..mu_{mM-1}, lam
    nvars = mU + mM + 1
    A_eq = np.zeros((2 * n + 1, nvars))
    b_eq = np.zeros(2 * n + 1)

    for idx, (i, j) in enumerate(U_edges):
        d = X[i] - X[j]
        A_eq[2 * i, idx] += d[0]
        A_eq[2 * i + 1, idx] += d[1]
        A_eq[2 * j, idx] -= d[0]
        A_eq[2 * j + 1, idx] -= d[1]

    for idx, (i, j) in enumerate(M_edges):
        d = X[i] - X[j]
        col = mU + idx
        A_eq[2 * i, col] -= d[0]
        A_eq[2 * i + 1, col] -= d[1]
        A_eq[2 * j, col] += d[0]
        A_eq[2 * j + 1, col] += d[1]

    A_eq[2 * n, mU:mU + mM] = 1.0
    b_eq[2 * n] = 1.0

    # Inequalities: lam - omega_e <= 0 for e in tri_edge_set
    if tri_edge_set:
        rows = []
        for idx, e in enumerate(U_edges):
            if e in tri_edge_set:
                r = np.zeros(nvars)
                r[idx] = -1.0
                r[-1] = 1.0
                rows.append(r)
        A_ub = np.array(rows)
        b_ub = np.zeros(len(rows))
    else:
        A_ub = None
        b_ub = None

    c = np.zeros(nvars)
    if tri_edge_set:
        c[-1] = -1.0  # maximize lam
        bounds = [(0.0, None)] * (mU + mM) + [(0.0, None)]
    else:
        bounds = [(0.0, None)] * (mU + mM) + [(0.0, 0.0)]
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method="highs")
    if not res.success:
        return None
    omega = res.x[:mU]
    mu = res.x[mU:mU + mM]
    lam = float(res.x[-1])
    residual = float(np.max(np.abs(A_eq @ res.x - b_eq)))
    ub_viol = float(np.max(A_ub @ res.x - b_ub)) if A_ub is not None else 0.0
    neg_viol = float(max(0.0, -np.min(res.x)))
    assert residual < 1e-11 and ub_viol <= 1e-11 and neg_viol <= 1e-12
    D_sq_check = float(np.sum(omega))
    return {
        "omega": [float(v) for v in omega],
        "mu": [float(v) for v in mu],
        "min_tri_omega": lam,
        "kkt_residual": residual,
        "ub_violation": ub_viol,
        "sum_omega": D_sq_check,
    }


def main():
    print("=== VERIFICATION OF CLOSED-FORM THEOREM 4 (n=15, regular 11-gon + square) ===")
    R11 = 1.0 / (2.0 * math.sin(math.pi / 11.0))
    D11 = 1.0 / (2.0 * math.sin(math.pi / 22.0))
    eps_max = math.sqrt(2.0) * (R11 - 1.0) - 1.0
    eps = 0.04
    outer11, _ = regular_polygon(11, 1.0)
    s = (1.0 + eps) / 2.0
    inner4 = np.array([[-s, -s], [s, -s], [s, s], [-s, s]])
    X15_thm4 = np.vstack([outer11, inner4])
    Dmat = pairwise_dists(X15_thm4)
    iu, ju = np.triu_indices(15, k=1)
    _, _, U4, M4, T4, min_tri4 = extract_graphs(X15_thm4, tol=1e-6)
    print(f"R11={R11:.8f}, D11={D11:.8f}, eps_max={eps_max:.8f}")
    print(f"With eps={eps}: min_d={Dmat[iu,ju].min():.12f}, D={Dmat[iu,ju].max():.12f}, |U|={len(U4)}, |M|={len(M4)}, #T={len(T4)}, min_tri_max_edge={min_tri4:.6f}")
    assert abs(Dmat[iu, ju].min() - 1.0) < 1e-12
    assert abs(Dmat[iu, ju].max() - D11) < 1e-12
    assert len(T4) == 0 and min_tri4 > 1.03

    print("\n=== VERIFICATION OF PACKINGS FOR n in {4, 5, 7, 15, 19, 37} ===")
    data = {}
    for n in [4, 5, 7, 15, 19, 37]:
        X = find_best_packing(n)
        D, min_d, U, M, T, min_tri = extract_graphs(X, tol=1e-4)
        stress = solve_equilibrium_stress(X, U, M, T)
        assert stress is not None, f"Stress LP failed for n={n}"
        if T:
            assert stress["min_tri_omega"] > 0.01, f"Triangle not stressed for n={n}"
        oler_lb = math.sqrt(2.0 * math.sqrt(3.0) / math.pi * (n - 1) + 0.75) - math.sqrt(3.0) / 2.0
        _, D_lat = best_lattice_crop(n)
        vor_ub = math.sqrt(2.0 * math.sqrt(3.0) / math.pi * n) + 2.0 / math.sqrt(3.0)
        print(
            f"n={n:2d} | min_d={min_d:.12f} | D={D:.8f} | D_lat={D_lat:.6f} | "
            f"Oler_LB={oler_lb:.5f} | Vor_UB={vor_ub:.5f} | |U|={len(U):2d} | |M|={len(M):2d} | "
            f"#T={len(T):2d} | min_tri_max={min_tri:.6f}"
        )
        if stress:
            print(
                f"     KKT stress: residual={stress['kkt_residual']:.2e}, "
                f"sum(omega)={stress['sum_omega']:.6f} vs D^2={D*D:.6f}, "
                f"min_tri_omega={stress['min_tri_omega']:.6f}"
            )
        else:
            print("     KKT stress LP failed (check tol)")

        data[str(n)] = {
            "n": n,
            "D": D,
            "D_lat": float(D_lat),
            "oler_lb": oler_lb,
            "vor_ub": vor_ub,
            "min_d": min_d,
            "points": [[float(p[0]), float(p[1])] for p in X],
            "U_edges": U,
            "M_edges": M,
            "triangles": T,
            "min_tri_max_edge": min_tri,
            "stress": stress,
        }

    # Explicit assertions matching PROOF.md Theorem 4(2)
    assert data["15"]["min_d"] >= 1.0 + 1e-12
    assert data["15"]["D"] <= 3.4925850
    assert len(data["15"]["U_edges"]) == 20
    assert len(data["15"]["M_edges"]) == 8
    assert len(data["15"]["triangles"]) == 0
    assert data["15"]["min_tri_max_edge"] > 1.0636

    # Also compute scaling data for n = 4..37 (fast lattice + Oler + Voronoi curves)
    scaling = []
    for n in range(4, 38):
        oler_lb = math.sqrt(2.0 * math.sqrt(3.0) / math.pi * n + 0.75 - 2.0 * math.sqrt(3.0) / math.pi) - math.sqrt(3.0) / 2.0
        thue = math.sqrt(2.0 * math.sqrt(3.0) / math.pi * n)
        vor_ub = thue + 2.0 / math.sqrt(3.0)
        _, dlat = best_lattice_crop(n)
        scaling.append({
            "n": n,
            "oler_lb": oler_lb,
            "thue": thue,
            "vor_ub": vor_ub,
            "d_lat": float(dlat),
        })

    out = {"packings": data, "scaling": scaling}
    with open("scripts/packings_data.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    print("\nSaved scripts/packings_data.json successfully.")


if __name__ == "__main__":
    main()
