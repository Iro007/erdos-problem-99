"""
Computational exploration for Erdős Problem #99:
Minimum-diameter n-point sets in R^2 with minimum pairwise distance >= 1.

1. Generates triangular lattice crops of minimum diameter for n = 4..40.
2. Runs multi-start SLSQP minimax optimization to find candidate global minimizers A_n.
3. For each candidate A_n, extracts:
   - Unit-distance graph U(A_n): ||x_i - x_j|| <= 1 + tol
   - Diameter graph M(A_n): ||x_i - x_j|| >= D - tol
   - All unit equilateral triangles T(A_n) in U(A_n)
4. Runs an LP (scipy.optimize.linprog) to test whether an infinitesimal perturbation
   preserves min dist >= 1 and diam <= D while strictly breaking EVERY unit equilateral
   triangle (or reports which triangles are strictly stressed by equilibrium stress!).
"""
import math
import numpy as np
from scipy.optimize import minimize, linprog


def tri_lattice_points(R):
    pts = []
    e1 = np.array([1.0, 0.0])
    e2 = np.array([0.5, math.sqrt(3) / 2.0])
    lim = int(R) + 3
    for a in range(-lim, lim + 1):
        for b in range(-lim, lim + 1):
            p = a * e1 + b * e2
            if np.linalg.norm(p) <= R + 1e-9:
                pts.append(p)
    return np.array(pts)


def pairwise_dists(X):
    diff = X[:, None, :] - X[None, :, :]
    return np.sqrt(np.maximum(np.sum(diff * diff, axis=-1), 0.0))


def best_lattice_crop(n):
    """Heuristic minimum-diameter n-point subset of the triangular lattice."""
    # Try different centers: origin, edge midpoint, triangle centroid
    centers = [
        np.array([0.0, 0.0]),
        np.array([0.5, 0.0]),
        np.array([0.5, math.sqrt(3) / 6.0]),
        np.array([0.25, math.sqrt(3) / 4.0]),
    ]
    R = math.sqrt(n) + 2.5
    best_X, best_D = None, 1e9
    pts = tri_lattice_points(R)
    for c in centers:
        d = np.linalg.norm(pts - c, axis=1)
        idx = np.argsort(d)[:n]
        X = pts[idx].copy()
        X -= X.mean(axis=0)
        Dmat = pairwise_dists(X)
        D = Dmat.max()
        if D < best_D:
            best_D = D
            best_X = X
    return best_X, best_D


def optimize_diameter(X0, maxiter=400):
    """Minimize t subject to ||x_i - x_j||^2 >= 1 and ||x_i - x_j||^2 <= t for all i < j."""
    n = len(X0)
    iu, ju = np.triu_indices(n, k=1)
    X0 = X0 - X0.mean(axis=0)
    D0 = pairwise_dists(X0)
    min_d = D0[iu, ju].min()
    if min_d < 1.0:
        X0 = X0 / min_d
    t0 = float(pairwise_dists(X0)[iu, ju].max() ** 2)
    z0 = np.concatenate([X0.ravel(), [t0]])

    def obj(z):
        return z[-1]

    def jac_obj(z):
        g = np.zeros_like(z)
        g[-1] = 1.0
        return g

    def cons_ineq(z):
        X = z[:-1].reshape(n, 2)
        t = z[-1]
        d = X[iu] - X[ju]
        dsq = np.sum(d * d, axis=1)
        return np.concatenate([dsq - 1.0, t - dsq])

    def jac_ineq(z):
        X = z[:-1].reshape(n, 2)
        m = len(iu)
        J = np.zeros((2 * m, 2 * n + 1))
        d = X[iu] - X[ju]
        rows = np.arange(m)
        J[rows, 2 * iu] = 2.0 * d[:, 0]
        J[rows, 2 * iu + 1] = 2.0 * d[:, 1]
        J[rows, 2 * ju] = -2.0 * d[:, 0]
        J[rows, 2 * ju + 1] = -2.0 * d[:, 1]
        J[m + rows, 2 * iu] = -2.0 * d[:, 0]
        J[m + rows, 2 * iu + 1] = -2.0 * d[:, 1]
        J[m + rows, 2 * ju] = 2.0 * d[:, 0]
        J[m + rows, 2 * ju + 1] = 2.0 * d[:, 1]
        J[m + rows, -1] = 1.0
        return J

    res = minimize(
        obj, z0, jac=jac_obj, method="SLSQP",
        constraints={"type": "ineq", "fun": cons_ineq, "jac": jac_ineq},
        options={"maxiter": maxiter, "ftol": 1e-11, "disp": False},
    )
    X = res.x[:-1].reshape(n, 2)
    X -= X.mean(axis=0)
    # Rescale so exact min distance is 1
    Dmat = pairwise_dists(X)
    md = Dmat[iu, ju].min()
    X /= md
    D = float(pairwise_dists(X)[iu, ju].max())
    return X, D, res.success


def analyze_config(X, tol=1e-4):
    n = len(X)
    Dmat = pairwise_dists(X)
    iu, ju = np.triu_indices(n, k=1)
    min_d = Dmat[iu, ju].min()
    D = Dmat[iu, ju].max()

    U_edges = [(int(i), int(j)) for i, j in zip(iu, ju) if Dmat[i, j] <= 1.0 + tol]
    M_edges = [(int(i), int(j)) for i, j in zip(iu, ju) if Dmat[i, j] >= D - tol]

    adj = [set() for _ in range(n)]
    for i, j in U_edges:
        adj[i].add(j)
        adj[j].add(i)

    triangles = []
    for i in range(n):
        nbrs = sorted(adj[i])
        for a_idx in range(len(nbrs)):
            j = nbrs[a_idx]
            if j <= i:
                continue
            for b_idx in range(a_idx + 1, len(nbrs)):
                k = nbrs[b_idx]
                if k in adj[j]:
                    triangles.append((i, j, k))

    # Build LP: maximize s >= 0 subject to:
    #   (x_i - x_j).(v_i - v_j) >= 0     for (i,j) in U_edges
    #   (x_i - x_j).(v_i - v_j) <= 0     for (i,j) in M_edges
    #   sum_{e in T} (x_a - x_b).(v_a - v_b) >= s   for each triangle T
    #   -1 <= v_i,coord <= 1
    # If optimal s > 1e-7, then there exists a first-order feasible perturbation
    # strictly breaking EVERY unit equilateral triangle!
    num_vars = 2 * n + 1  # v_0x, v_0y, ..., v_{n-1}y, s
    A_ub = []
    b_ub = []

    def edge_row(i, j, sign):
        row = np.zeros(num_vars)
        d = X[i] - X[j]
        row[2 * i] = sign * d[0]
        row[2 * i + 1] = sign * d[1]
        row[2 * j] = -sign * d[0]
        row[2 * j + 1] = -sign * d[1]
        return row

    for i, j in U_edges:
        A_ub.append(edge_row(i, j, -1.0))  # -d.(vi-vj) <= 0
        b_ub.append(0.0)
    for i, j in M_edges:
        A_ub.append(edge_row(i, j, +1.0))  # +d.(vi-vj) <= 0
        b_ub.append(0.0)
    for (i, j, k) in triangles:
        row = edge_row(i, j, -1.0) + edge_row(j, k, -1.0) + edge_row(i, k, -1.0)
        row[-1] = 1.0  # s - sum <= 0
        A_ub.append(row)
        b_ub.append(0.0)

    c = np.zeros(num_vars)
    c[-1] = -1.0  # maximize s
    bounds = [(-1.0, 1.0)] * (2 * n) + [(0.0, 1.0)]

    s_opt = 0.0
    if triangles:
        res = linprog(c, A_ub=np.array(A_ub), b_ub=np.array(b_ub), bounds=bounds, method="highs")
        if res.success:
            s_opt = float(res.x[-1])

    # Also test: can we strictly DECREASE diameter D (confirming local optimality)?
    A_ub2 = []
    b_ub2 = []
    for i, j in U_edges:
        A_ub2.append(edge_row(i, j, -1.0))
        b_ub2.append(0.0)
    for i, j in M_edges:
        row = edge_row(i, j, +1.0)
        row[-1] = 1.0  # d.(vi-vj) + t <= 0
        A_ub2.append(row)
        b_ub2.append(0.0)
    res2 = linprog(c, A_ub=np.array(A_ub2), b_ub=np.array(b_ub2), bounds=bounds, method="highs")
    d_slack = float(res2.x[-1]) if res2.success else -1.0

    # Check exact stressed triangles via edge-by-edge slack (min over edges in U of max d.(vi-vj))
    locked_tris = 0
    for (i, j, k) in triangles:
        row = edge_row(i, j, -1.0) + edge_row(j, k, -1.0) + edge_row(i, k, -1.0)
        row[-1] = 1.0
        res_t = linprog(
            c,
            A_ub=np.vstack([np.array(A_ub[:len(U_edges) + len(M_edges)]), row[None, :]]),
            b_ub=np.zeros(len(U_edges) + len(M_edges) + 1),
            bounds=bounds,
            method="highs",
        )
        if res_t.success and res_t.x[-1] < 1e-7:
            locked_tris += 1

    return {
        "n": n,
        "D": D,
        "min_d": min_d,
        "|U|": len(U_edges),
        "|M|": len(M_edges),
        "#T": len(triangles),
        "locked_T": locked_tris,
        "break_all_s": s_opt,
        "d_slack": d_slack,
    }


def main():
    rng = np.random.default_rng(42)
    print(f"{'n':>3} | {'D_lat':>9} | {'D_opt':>9} | {'|U|':>3} | {'|M|':>3} | {'#T':>3} | {'lockT':>5} | {'brk_s':>8} | {'d_slk':>8}")
    print("-" * 78)
    for n in list(range(4, 22)) + [24, 27, 30, 37]:
        Xlat, Dlat = best_lattice_crop(n)
        best_X, best_D = Xlat, Dlat
        # Multi-start SLSQP: lattice crop + perturbed lattice + random restarts
        starts = [Xlat]
        for s in range(3 if n <= 16 else 1):
            starts.append(Xlat + rng.normal(0, 0.08, size=Xlat.shape))
        if n <= 12:
            # regular n-gon
            ang = np.linspace(0, 2 * math.pi, n, endpoint=False)
            r = 1.0 / (2.0 * math.sin(math.pi / n))
            starts.append(np.column_stack([r * np.cos(ang), r * np.sin(ang)]))
            # random inside disk
            for _ in range(3):
                pts = rng.normal(0, math.sqrt(n) * 0.4, size=(n, 2))
                starts.append(pts)
        for X0 in starts:
            try:
                Xopt, Dopt, ok = optimize_diameter(X0, maxiter=350 if n <= 20 else 200)
                if Dopt < best_D - 1e-8:
                    best_D = Dopt
                    best_X = Xopt
            except Exception:
                pass
        info = analyze_config(best_X, tol=1e-4)
        # Also test lattice crop directly for comparison when best_D == Dlat
        print(
            f"{info['n']:3d} | {Dlat:9.6f} | {info['D']:9.6f} | {info['|U|']:3d} | {info['|M|']:3d} | "
            f"{info['#T']:3d} | {info['locked_T']:5d} | {info['break_all_s']:8.5f} | {info['d_slack']:8.5f}"
        )


if __name__ == "__main__":
    main()
