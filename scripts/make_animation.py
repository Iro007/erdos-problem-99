"""
Generates two visualizations for the Erdős Problem #99 partial resolution:
1. animation/erdos99_resolution.gif  (multi-scene smooth animated GIF)
2. animation/erdos99_animation.html  (standalone interactive HTML5 Canvas app)

Also saves key frame PNGs in animation/frames/ for quick visual inspection.
"""
import json
import math
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle
from PIL import Image

BG = "#0f172a"
PANEL = "#1e293b"
GRID = "#334155"
TXT = "#f1f5f9"
MUTED = "#94a3b8"
CYAN = "#38bdf8"
GOLD = "#fbbf24"
CORAL = "#fb7185"
EMERALD = "#34d399"
VIOLET = "#a78bfa"

os.makedirs("animation/frames", exist_ok=True)


def load_data():
    with open("scripts/packings_data.json", "r", encoding="utf-8") as f:
        return json.load(f)


def fig_to_pil(fig):
    fig.canvas.draw()
    buf = fig.canvas.buffer_rgba()
    arr = np.asarray(buf)
    return Image.fromarray(arr[:, :, :3].copy(), mode="RGB")


def style_axes(ax):
    ax.set_facecolor(PANEL)
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_color(GRID)
        sp.set_linewidth(1.2)


def draw_packing(ax, entry, show_disks=True, show_stress=False, title="", alpha_m=0.55):
    pts = np.array(entry["points"])
    U = entry["U_edges"]
    M = entry["M_edges"]
    tris = entry["triangles"]
    stress = entry.get("stress")
    omega = stress["omega"] if (show_stress and stress) else None
    mu = stress["mu"] if (show_stress and stress) else None

    ax.clear()
    style_axes(ax)
    ax.set_aspect("equal")

    pad = 0.85 if entry["n"] <= 19 else 0.95
    max_r = float(np.max(np.linalg.norm(pts, axis=1))) + pad
    ax.set_xlim(-max_r, max_r)
    ax.set_ylim(-max_r, max_r)

    if show_disks:
        for p in pts:
            ax.add_patch(Circle(p, 0.5, facecolor="#38bdf8", edgecolor="#0ea5e9",
                                alpha=0.07, linewidth=0.7, zorder=1))

    # Unit equilateral triangles
    for tri in tris:
        poly = Polygon(pts[tri], closed=True, facecolor=GOLD, edgecolor="none",
                       alpha=0.22, zorder=2)
        ax.add_patch(poly)

    # Diameter chords M(A)
    max_mu = max(mu) if (mu and max(mu) > 0) else 1.0
    for idx, (i, j) in enumerate(M):
        lw = 1.1 + (2.6 * (mu[idx] / max_mu) if mu else 0.0)
        al = alpha_m if not mu else (0.25 + 0.7 * (mu[idx] / max_mu))
        ax.plot([pts[i, 0], pts[j, 0]], [pts[i, 1], pts[j, 1]],
                color=CORAL, linestyle="--", linewidth=lw, alpha=al, zorder=3)

    # Unit-distance edges U(A)
    max_om = max(omega) if (omega and max(omega) > 0) else 1.0
    for idx, (i, j) in enumerate(U):
        if omega is not None:
            w = omega[idx]
            if w <= 1e-6:
                ax.plot([pts[i, 0], pts[j, 0]], [pts[i, 1], pts[j, 1]],
                        color=GRID, linewidth=0.9, alpha=0.5, zorder=4)
                continue
            lw = 1.0 + 3.8 * (w / max_om)
            col = GOLD if w > 0.01 else CYAN
            ax.plot([pts[i, 0], pts[j, 0]], [pts[i, 1], pts[j, 1]],
                    color=col, linewidth=lw, alpha=0.92, zorder=4)
        else:
            ax.plot([pts[i, 0], pts[j, 0]], [pts[i, 1], pts[j, 1]],
                    color=CYAN, linewidth=1.8, alpha=0.88, zorder=4)

    # Points
    sz = 65 if entry["n"] <= 15 else (42 if entry["n"] <= 19 else 26)
    ax.scatter(pts[:, 0], pts[:, 1], s=sz, facecolor=TXT, edgecolor=BG,
               linewidth=0.8, zorder=6)

    if title:
        ax.set_title(title, color=TXT, fontsize=13, fontweight="bold", pad=10)


def make_scene1_title(fig):
    frames = []
    for k in range(10):
        t = k / 9.0
        fig.clear()
        fig.patch.set_facecolor(BG)
        ax = fig.add_axes([0.05, 0.08, 0.90, 0.84])
        style_axes(ax)
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 6)

        # Decorative triangle-free square vs unit triangle
        sq = np.array([[1.1, 1.4], [2.1, 1.4], [2.1, 2.4], [1.1, 2.4]])
        ax.plot([sq[0,0], sq[2,0]], [sq[0,1], sq[2,1]], color=CORAL, ls="--", lw=1.6, alpha=0.7*t)
        ax.plot([sq[1,0], sq[3,0]], [sq[1,1], sq[3,1]], color=CORAL, ls="--", lw=1.6, alpha=0.7*t)
        ax.add_patch(Polygon(sq, closed=True, facecolor="none", edgecolor=CYAN, lw=2.2, alpha=t))
        ax.scatter(sq[:, 0], sq[:, 1], s=70, color=TXT, zorder=5, alpha=t)
        ax.text(1.6, 1.0, "n = 4: No triangle\nD = √2 ≈ 1.414", color=MUTED,
                ha="center", va="top", fontsize=9.5, alpha=t)

        tri = np.array([[7.9, 1.45], [8.9, 1.45], [8.4, 1.45 + math.sqrt(3)/2]])
        ax.add_patch(Polygon(tri, closed=True, facecolor=GOLD, edgecolor=CYAN,
                             lw=2.2, alpha=0.35*t))
        ax.plot([tri[0,0], tri[1,0], tri[2,0], tri[0,0]],
                [tri[0,1], tri[1,1], tri[2,1], tri[0,1]], color=CYAN, lw=2.2, alpha=t)
        ax.scatter(tri[:, 0], tri[:, 1], s=70, color=TXT, zorder=5, alpha=t)
        ax.text(8.4, 1.0, "Unit equilateral △\nside lengths = 1", color=GOLD,
                ha="center", va="top", fontsize=9.5, alpha=t)

        ax.text(5.0, 5.05, "ERDŐS PROBLEM #99", color=GOLD,
                ha="center", va="center", fontsize=26, fontweight="bold")
        ax.text(5.0, 4.35, "Unit Equilateral Triangles in Minimum-Diameter Packings",
                color=TXT, ha="center", va="center", fontsize=14.5)
        ax.text(5.0, 3.65,
                "Prize: $100 (disproof) / $50 (proof)  •  Status: OPEN  •  0 proof claims",
                color=EMERALD, ha="center", va="center", fontsize=10.5, parse_math=False)
        ax.text(5.0, 2.55,
                "\"Let A ⊂ ℝ² have |A| = n and minimum distance 1,\n"
                "minimising diam(A). For all large n, must A contain\n"
                "an equilateral triangle of side 1?\"",
                color=TXT, ha="center", va="center", fontsize=12, style="italic", alpha=min(1.0, 0.3 + 0.7*t))
        ax.text(5.0, 0.42,
                "Verified Partial Theorems 1–4  •  Explicit Triangle-Free n=15  •  Blocker Analysis",
                color=MUTED, ha="center", va="center", fontsize=9.5)

        img = fig_to_pil(fig)
        frames.append(img)
    # hold final frame
    frames.extend([frames[-1]] * 12)
    frames[-1].save("animation/frames/scene1_title.png")
    return frames


def make_scene2_packings(fig, data):
    frames = []
    ns = ["4", "5", "7", "15", "19", "37"]
    for idx_n, key in enumerate(ns):
        entry = data["packings"][key]
        n = entry["n"]
        fig.clear()
        fig.patch.set_facecolor(BG)

        ax_main = fig.add_axes([0.05, 0.08, 0.56, 0.76])
        draw_packing(ax_main, entry, show_disks=True, show_stress=False,
                     title=f"n = {n}  —  D = {entry['D']:.6f}")

        ax_info = fig.add_axes([0.65, 0.08, 0.31, 0.76])
        style_axes(ax_info)
        ax_info.set_xlim(0, 10)
        ax_info.set_ylim(0, 10)

        ax_info.text(5, 9.2, "GEOMETRIC PROFILE", color=GOLD, ha="center",
                     fontsize=13, fontweight="bold")
        ax_info.plot([1, 9], [8.7, 8.7], color=GRID, lw=1.2)

        t_count = len(entry["triangles"])
        status_txt = "TRIANGLE-FREE (#T = 0)" if t_count == 0 else f"{t_count} UNIT TRIANGLES"
        status_col = EMERALD if t_count == 0 else GOLD

        rows = [
            ("Points (n)", f"{n}"),
            ("Best diameter D", f"{entry['D']:.6f}"),
            ("Lattice crop D_lat", f"{entry['D_lat']:.6f}"),
            ("Δ vs lattice", f"{entry['D'] - entry['D_lat']:+.6f}"),
            ("Oler lower bound", f"{entry['oler_lb']:.5f}"),
            ("Unit edges |E_U|", f"{len(entry['U_edges'])}"),
            ("Euler bound 2n−4", f"{2*n - 4}"),
            ("Diameter chords |E_M|", f"{len(entry['M_edges'])}"),
            ("Min triple max-edge", f"{entry['min_tri_max_edge']:.5f}"),
        ]
        y = 7.95
        for label, val in rows:
            ax_info.text(0.8, y, label, color=MUTED, fontsize=10, va="center")
            ax_info.text(9.2, y, val, color=TXT, fontsize=10.5, fontweight="bold",
                         ha="right", va="center")
            y -= 0.72

        ax_info.text(5, 1.35, status_txt, color=status_col, ha="center",
                     fontsize=11.5, fontweight="bold",
                     bbox=dict(boxstyle="round,pad=0.4", facecolor=BG, edgecolor=status_col, lw=1.4))

        # Legend
        fig.text(0.33, 0.03,
                 "● Points    — Unit edges U(A) (cyan)    -- Diameter chords M(A) (coral)    ▲ Unit triangles (gold)",
                 color=MUTED, ha="center", fontsize=9.5)
        fig.text(0.5, 0.945, f"OPTIMAL PACKING CANDIDATES  ({idx_n + 1}/{len(ns)})",
                 color=TXT, ha="center", fontsize=14, fontweight="bold")

        img = fig_to_pil(fig)
        frames.extend([img] * 14)
        if key == "15":
            img.save("animation/frames/scene2_n15.png")
    return frames


def make_scene3_n15_continuum(fig, data):
    frames = []
    R11 = 1.0 / (2.0 * math.sin(math.pi / 11.0))
    D11 = 1.0 / (2.0 * math.sin(math.pi / 22.0))
    ang11 = np.linspace(0, 2 * math.pi, 11, endpoint=False)
    P11 = np.column_stack([R11 * np.cos(ang11), R11 * np.sin(ang11)])
    entry15 = data["packings"]["15"]

    for step in range(24):
        t = step / 23.0
        rot = t * math.pi / 2.0
        eps = 0.045 + 0.035 * math.sin(2 * math.pi * t)
        s = (1.0 + eps) / 2.0
        sq0 = np.array([[-s, -s], [s, -s], [s, s], [-s, s]])
        c, sn = math.cos(rot), math.sin(rot)
        Rmat = np.array([[c, -sn], [sn, c]])
        Q = sq0 @ Rmat.T
        X = np.vstack([P11, Q])

        fig.clear()
        fig.patch.set_facecolor(BG)
        fig.text(0.5, 0.94, "THEOREM 4: TRIANGLE-FREE n = 15 CONSTRUCTIONS (BEATING √13 ≈ 3.6056)",
                 color=GOLD, ha="center", fontsize=13, fontweight="bold")

        ax1 = fig.add_axes([0.05, 0.11, 0.42, 0.69])
        style_axes(ax1)
        ax1.set_aspect("equal")
        ax1.set_xlim(-2.4, 2.4)
        ax1.set_ylim(-2.4, 2.4)
        # Draw inner free circle R11 - 1
        ax1.add_patch(Circle((0, 0), R11 - 1.0, facecolor=EMERALD, edgecolor=EMERALD,
                             ls=":", lw=1.2, alpha=0.08))
        # Draw 11-gon edges (unit)
        for k in range(11):
            p, q = P11[k], P11[(k + 1) % 11]
            ax1.plot([p[0], q[0]], [p[1], q[1]], color=CYAN, lw=2.2, zorder=4)
            # diameter chords
            q2 = P11[(k + 5) % 11]
            ax1.plot([p[0], q2[0]], [p[1], q2[1]], color=CORAL, ls="--", lw=0.9, alpha=0.45, zorder=2)
        # Draw inner square (side 1+eps > 1)
        for k in range(4):
            p, q = Q[k], Q[(k + 1) % 4]
            ax1.plot([p[0], q[0]], [p[1], q[1]], color=EMERALD, lw=1.8, ls="-.", zorder=4)
        ax1.scatter(P11[:, 0], P11[:, 1], s=58, color=TXT, zorder=6)
        ax1.scatter(Q[:, 0], Q[:, 1], s=58, color=EMERALD, edgecolor=BG, lw=0.8, zorder=6)
        ax1.set_title(f"Closed-form C₁₁ ⊔ K̄₄  (D₁₁ = {D11:.5f})\nε = {eps:.3f}, inner square rotates freely!",
                      color=TXT, fontsize=11, pad=8)

        ax2 = fig.add_axes([0.53, 0.11, 0.42, 0.69])
        draw_packing(ax2, entry15, show_disks=True, show_stress=False,
                     title=f"Certified Witness (D ≤ {entry15['D']:.6f})\n#T = 0, min triple max-edge = {entry15['min_tri_max_edge']:.4f}")

        fig.text(0.5, 0.045,
                 "Both n = 15 configurations are strictly triangle-free and beat the triangular-lattice crop D_lat(15) = √13 ≈ 3.6056.",
                 color=MUTED, ha="center", fontsize=10)

        img = fig_to_pil(fig)
        frames.append(img)
    frames[8].save("animation/frames/scene3_n15_continuum.png")
    return frames


def make_scene4_stress(fig, data):
    entry = data["packings"]["19"]
    frames = []
    for k in range(18):
        show_s = (k >= 5)
        fig.clear()
        fig.patch.set_facecolor(BG)
        fig.text(0.5, 0.935, "THEOREM 3: KKT EQUILIBRIUM STRESS & EXACT FARKAS TRIANGLE-LOCKING (n = 19)",
                 color=GOLD, ha="center", fontsize=13.5, fontweight="bold")

        ax1 = fig.add_axes([0.05, 0.10, 0.54, 0.73])
        draw_packing(ax1, entry, show_disks=True, show_stress=show_s,
                     title="1 + 6 + 12 Curved Ring  (D = 1/sin(π/12) ≈ 3.8637 < D_lat = 4)")

        ax2 = fig.add_axes([0.63, 0.10, 0.33, 0.73])
        style_axes(ax2)
        ax2.set_xlim(0, 10)
        ax2.set_ylim(0, 10)
        ax2.text(5, 9.15, "MFCQ → KKT → FARKAS", color=CYAN, ha="center",
                 fontsize=12.5, fontweight="bold")
        ax2.plot([0.8, 9.2], [8.65, 8.65], color=GRID, lw=1.2)

        lines = [
            ("Equilibrium at every vertex i:", TXT, 10.2, 7.85),
            ("Σ ωᵢⱼ(xᵢ − xⱼ) = Σ μᵢⱼ(xᵢ − xⱼ)", GOLD, 10.5, 7.15),
            ("ω ≥ 0 on U(A),  μ ≥ 0 on M(A)", MUTED, 9.5, 6.45),
            ("Normalization identity:", TXT, 10.2, 5.55),
            ("Σ μₑ = 1,    Σ ωₑ = D² ≈ 14.928", EMERALD, 10.2, 4.85),
            ("Farkas Locking Criterion:", TXT, 10.2, 3.90),
            ("A unit triangle T is first-order locked\niff ∃ stress with ωₑ > 0 on all 3 edges.", MUTED, 9.3, 3.05),
            ("Numerical LP stress (n = 19):", TXT, 10.2, 1.95),
            ("min ωₑ (triangle edges) = 0.3759 > 0\neq. residual = 5.44 × 10⁻¹⁵", GOLD, 9.8, 1.10),
        ]
        for txt, col, fs, y in lines:
            ax2.text(5, y, txt, color=col, ha="center", va="center", fontsize=fs,
                     fontweight="bold" if col in (GOLD, EMERALD) else "normal")

        fig.text(0.5, 0.035,
                 "Edge thickness proportional to positive repulsive stress ωₑ (gold) and attractive diameter multiplier μₑ (coral).",
                 color=MUTED, ha="center", fontsize=9.2)
        img = fig_to_pil(fig)
        frames.append(img)
    frames[-1].save("animation/frames/scene4_stress.png")
    return frames


def make_scene5_scaling(fig, data):
    sc = data["scaling"]
    ns = np.array([r["n"] for r in sc])
    oler = np.array([r["oler_lb"] for r in sc])
    thue = np.array([r["thue"] for r in sc])
    vor = np.array([r["vor_ub"] for r in sc])
    dlat = np.array([r["d_lat"] for r in sc])

    opt_pts = [data["packings"][k] for k in ["4", "5", "7", "15", "19", "37"]]
    opt_n = np.array([p["n"] for p in opt_pts])
    opt_d = np.array([p["D"] for p in opt_pts])

    frames = []
    for step in range(20):
        frac = (step + 1) / 20.0
        kmax = max(2, int(round(frac * len(ns))))
        fig.clear()
        fig.patch.set_facecolor(BG)
        fig.text(0.5, 0.935, "THEOREM 1 & BLOCKER ANALYSIS: ASYMPTOTIC DIAMETER SANDWICH",
                 color=GOLD, ha="center", fontsize=13.5, fontweight="bold")

        ax = fig.add_axes([0.08, 0.14, 0.57, 0.72])
        style_axes(ax)
        ax.set_xticks([5, 10, 15, 20, 25, 30, 35])
        ax.set_yticks([1, 2, 3, 4, 5, 6, 7, 8])
        ax.tick_params(colors=MUTED, labelsize=9.5)
        ax.grid(color=GRID, linestyle=":", alpha=0.6)
        ax.set_xlim(3, 38)
        ax.set_ylim(0.8, 8.0)
        ax.set_xlabel("Number of points  n", color=TXT, fontsize=11)
        ax.set_ylabel("Diameter  D(n)", color=TXT, fontsize=11)

        ax.plot(ns[:kmax], vor[:kmax], color=CORAL, ls="--", lw=1.8, label="Voronoi upper bound (+2/√3)")
        ax.plot(ns[:kmax], thue[:kmax], color=MUTED, ls=":", lw=1.5, label="Thue leading √(2√3/π · n)")
        ax.plot(ns[:kmax], oler[:kmax], color=EMERALD, ls="--", lw=2.0, label="Oler lower bound (−√3/2)")
        ax.plot(ns[:kmax], dlat[:kmax], color=CYAN, lw=1.8, alpha=0.9, label="Lattice crop D_lat(n)")
        mask = opt_n <= ns[kmax - 1]
        if np.any(mask):
            ax.scatter(opt_n[mask], opt_d[mask], color=GOLD, s=95, zorder=6,
                       edgecolor=BG, lw=0.8, marker="*", label="Verified packings (n=4,5,7,15,19,37)")
        ax.legend(loc="upper left", facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=8.8)

        ax2 = fig.add_axes([0.69, 0.14, 0.27, 0.72])
        style_axes(ax2)
        ax2.set_xlim(0, 10)
        ax2.set_ylim(0, 10)
        ax2.text(5, 9.0, "WHY #99 STAYS OPEN", color=CORAL, ha="center",
                 fontsize=11.5, fontweight="bold")
        ax2.plot([0.8, 9.2], [8.45, 8.45], color=GRID, lw=1.2)
        notes = [
            ("1. O(1) Gap Remains", GOLD, 7.55),
            ("Gap → 2/√3 + √3/2 ≈ 2.0207.\nExact optimal boundary layer\nis unknown for large n.", MUTED, 6.55),
            ("2. (1+ε) Bulk Obstruction", CYAN, 5.10),
            ("Scaled lattice (1+ε)Λ△ has\n|E_U| = 0 (triangle-free) with\ndensity → π/(2√3).", MUTED, 4.05),
            ("3. No Local Surgery", EMERALD, 2.65),
            ("All triangles in archived\noptima (n = 7, 19, 37) are\nfirst-order stress-locked.", MUTED, 1.55),
        ]
        for txt, col, y in notes:
            ax2.text(5, y, txt, color=col, ha="center", va="center",
                     fontsize=9.2 if col == MUTED else 10.2,
                     fontweight="normal" if col == MUTED else "bold")

        fig.text(0.5, 0.04,
                 "Theorem 1:  √((2√3/π)(n−1)+3/4) − √3/2  ≤  D(n)  ≤  √((2√3/π)n) + 2/√3   (all n ≥ 2)",
                 color=TXT, ha="center", fontsize=9.8)
        img = fig_to_pil(fig)
        frames.append(img)
    frames.extend([frames[-1]] * 18)
    frames[-1].save("animation/frames/scene5_scaling.png")
    return frames


def build_html(data):
    payload = json.dumps(data)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Erdős Problem #99 — Interactive Resolution Explorer</title>
<style>
  :root {{
    --bg: #0f172a; --panel: #1e293b; --border: #334155;
    --txt: #f1f5f9; --muted: #94a3b8; --cyan: #38bdf8;
    --gold: #fbbf24; --coral: #fb7185; --emerald: #34d399;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    background: var(--bg); color: var(--txt); min-height: 100vh;
    display: flex; flex-direction: column; align-items: center; padding: 18px;
  }}
  header {{ text-align: center; max-width: 1100px; margin-bottom: 12px; }}
  header h1 {{ font-size: 1.55rem; color: var(--gold); letter-spacing: 0.4px; }}
  header p {{ color: var(--muted); font-size: 0.92rem; margin-top: 4px; }}
  .controls {{
    display: flex; flex-wrap: wrap; gap: 8px; justify-content: center;
    margin-bottom: 12px; max-width: 1120px;
  }}
  button, .pill {{
    background: var(--panel); color: var(--txt); border: 1px solid var(--border);
    padding: 7px 13px; border-radius: 8px; cursor: pointer; font-size: 0.86rem;
    transition: all 0.15s;
  }}
  button:hover {{ border-color: var(--cyan); }}
  button.active {{ background: #0c4a6e; border-color: var(--cyan); color: #fff; font-weight: 600; }}
  .stage {{
    display: grid; grid-template-columns: 1.55fr 1fr; gap: 14px;
    width: 100%; max-width: 1120px;
  }}
  @media (max-width: 860px) {{ .stage {{ grid-template-columns: 1fr; }} }}
  .card {{
    background: var(--panel); border: 1px solid var(--border);
    border-radius: 12px; padding: 14px;
  }}
  canvas {{
    width: 100%; height: 470px; display: block; border-radius: 8px;
    background: #0b1220;
  }}
  .stat-row {{
    display: flex; justify-content: space-between; padding: 7px 0;
    border-bottom: 1px solid #283548; font-size: 0.9rem;
  }}
  .stat-row span:first-child {{ color: var(--muted); }}
  .stat-row span:last-child {{ font-weight: 600; font-variant-numeric: tabular-nums; }}
  .badge {{
    display: inline-block; margin-top: 12px; padding: 6px 12px; border-radius: 8px;
    font-weight: 700; font-size: 0.85rem; border: 1px solid var(--gold); color: var(--gold);
    background: rgba(251,191,36,0.08);
  }}
  .badge.free {{ border-color: var(--emerald); color: var(--emerald); background: rgba(52,211,153,0.08); }}
  .toggles {{ display: flex; flex-wrap: wrap; gap: 6px; margin-top: 10px; }}
  .toggles label {{
    font-size: 0.82rem; color: var(--muted); display: flex; align-items: center;
    gap: 5px; background: #0f172a; padding: 5px 9px; border-radius: 6px;
    border: 1px solid var(--border); cursor: pointer;
  }}
  .desc {{ color: var(--muted); font-size: 0.86rem; line-height: 1.48; margin-top: 10px; }}
  footer {{ margin-top: 14px; color: var(--muted); font-size: 0.8rem; text-align: center; }}
</style>
</head>
<body>
<header>
  <h1>Erdős Problem #99 — Unit Equilateral Triangles in Minimum-Diameter Packings</h1>
  <p>Prize: $100 (disproof) / $50 (proof) • Verified Partial Theorems 1–4, Explicit n = 15 Triangle-Free Discovery &amp; Blocker Analysis</p>
</header>

<div class="controls" id="sceneControls">
  <button id="playBtn" onclick="togglePlay()">⏸ Pause</button>
  <button onclick="setMode('4')" data-mode="4">n = 4 (Square)</button>
  <button onclick="setMode('5')" data-mode="5">n = 5 (Pentagon)</button>
  <button onclick="setMode('7')" data-mode="7">n = 7 (Hexagon)</button>
  <button onclick="setMode('15')" data-mode="15">n = 15 (Witness)</button>
  <button onclick="setMode('15c')" data-mode="15c">n = 15 (C₁₁ ⊔ K̄₄)</button>
  <button onclick="setMode('19')" data-mode="19">n = 19 (Stress)</button>
  <button onclick="setMode('37')" data-mode="37">n = 37 (Rings)</button>
  <button onclick="setMode('scaling')" data-mode="scaling">Scaling &amp; Blocker</button>
</div>

<div class="stage">
  <div class="card">
    <canvas id="cv" width="680" height="470"></canvas>
    <div class="toggles">
      <label><input type="checkbox" id="tgDisks" checked onchange="render()"> Disks (r=½)</label>
      <label><input type="checkbox" id="tgU" checked onchange="render()"> Unit edges U(A)</label>
      <label><input type="checkbox" id="tgM" checked onchange="render()"> Diameter chords M(A)</label>
      <label><input type="checkbox" id="tgT" checked onchange="render()"> Unit triangles</label>
      <label><input type="checkbox" id="tgStress" checked onchange="render()"> KKT stress widths</label>
    </div>
  </div>
  <div class="card">
    <h2 id="panelTitle" style="font-size:1.12rem; color:var(--cyan); margin-bottom:8px;">—</h2>
    <div id="stats"></div>
    <div id="badgeBox"></div>
    <p class="desc" id="descText"></p>
  </div>
</div>

<footer>
  Prepared by Ignacio Rosales • Status of full Erdős #99 remains OPEN • Interactive offline HTML5 Canvas visualization
</footer>

<script>
const DATA = {payload};
const MODES = ['4','5','7','15','15c','19','37','scaling'];
let currentMode = '15c';
let playing = true;
let t = 0;
let autoSwitchTimer = 0;

function setMode(m, manual=true) {{
  currentMode = m;
  if (manual) autoSwitchTimer = 0;
  document.querySelectorAll('#sceneControls button[data-mode]').forEach(b => {{
    b.classList.toggle('active', b.dataset.mode === m);
  }});
  updatePanel();
  render();
}}

function togglePlay() {{
  playing = !playing;
  document.getElementById('playBtn').textContent = playing ? '⏸ Pause' : '▶ Play';
}}

function updatePanel() {{
  const title = document.getElementById('panelTitle');
  const stats = document.getElementById('stats');
  const badge = document.getElementById('badgeBox');
  const desc = document.getElementById('descText');

  if (currentMode === '15c') {{
    const R11 = 1 / (2 * Math.sin(Math.PI / 11));
    const D11 = 1 / (2 * Math.sin(Math.PI / 22));
    title.textContent = 'Theorem 4(1): Closed-Form C₁₁ ⊔ K̄₄ (n = 15)';
    stats.innerHTML = [
      ['Outer regular 11-gon R₁₁', R11.toFixed(6)],
      ['Diameter D₁₁ = 1/(2 sin(π/22))', D11.toFixed(6)],
      ['Lattice crop D_lat(15) = √13', Math.sqrt(13).toFixed(6)],
      ['Advantage vs lattice', (D11 - Math.sqrt(13)).toFixed(6)],
      ['Inner square ε range', '(0, 0.095638)'],
      ['|E_U| / |E_M| / #T', '11 / 11 / 0'],
    ].map(([k,v]) => `<div class="stat-row"><span>${{k}}</span><span>${{v}}</span></div>`).join('');
    badge.innerHTML = '<div class="badge free">TRIANGLE-FREE INFINITE CONTINUUM</div>';
    desc.textContent = 'Any centered square of side 1+ε (0 < ε < 0.095638) rotates freely inside a regular 11-gon of side 1 without touching the outer ring or exceeding diameter D₁₁. All unit distances lie exclusively along the 11-cycle.';
    return;
  }}

  if (currentMode === 'scaling') {{
    title.textContent = 'Theorem 1 & Formal Blocker Analysis';
    stats.innerHTML = [
      ['Lower bound (Oler+Barbier)', '√((2√3/π)(n−1)+¾) − √3/2'],
      ['Thue leading term', '√(2√3/π · n) ≈ 1.0501√n'],
      ['Upper bound (Voronoi)', '√(2√3/π · n) + 2/√3'],
      ['Asymptotic gap', '≈ 2.0207 (O(1))'],
      ['Scaled (1+ε)Λ△ |E_U|', '0 (triangle-free!)'],
    ].map(([k,v]) => `<div class="stat-row"><span>${{k}}</span><span>${{v}}</span></div>`).join('');
    badge.innerHTML = '<div class="badge">FULL CONJECTURE REMAINS OPEN</div>';
    desc.textContent = 'Curved/polycrystalline packings (stars) consistently beat triangular-lattice crops (cyan) by O(1). Proving #99 requires ruling out (1+ε)-stretched bulk points held by a sparse triangle-free stressed boundary; disproving #99 requires exact o(1) lower bounds on D(n).';
    return;
  }}

  const e = DATA.packings[currentMode];
  const tCnt = e.triangles.length;
  title.textContent = `Packing Configuration (n = ${{e.n}})`;
  const rows = [
    ['Best diameter D', e.D.toFixed(6)],
    ['Lattice crop D_lat', e.D_lat.toFixed(6)],
    ['Δ vs lattice', (e.D - e.D_lat >= 0 ? '+' : '') + (e.D - e.D_lat).toFixed(6)],
    ['Oler lower bound', e.oler_lb.toFixed(5)],
    ['Unit edges |E_U| (2n−4)', `${{e.U_edges.length}} (${{2*e.n-4}})`],
    ['Diameter chords |E_M|', `${{e.M_edges.length}}`],
    ['Min triple max-edge', e.min_tri_max_edge.toFixed(5)],
  ];
  if (e.stress) {{
    rows.push(['KKT Σωₑ vs D²', `${{e.stress.sum_omega.toFixed(4)}} (${{(e.D*e.D).toFixed(4)}})`,]);
    if (tCnt > 0) rows.push(['Min triangle ωₑ', e.stress.min_tri_omega.toFixed(5)]);
    rows.push(['KKT residual', e.stress.kkt_residual.toExponential(2)]);
  }}
  stats.innerHTML = rows.map(([k,v]) => `<div class="stat-row"><span>${{k}}</span><span>${{v}}</span></div>`).join('');
  badge.innerHTML = tCnt === 0
    ? '<div class="badge free">TRIANGLE-FREE (#T = 0)</div>'
    : `<div class="badge">${{tCnt}} STRESS-LOCKED UNIT TRIANGLES</div>`;
  desc.textContent = currentMode === '15'
    ? 'Verified triangle-free 15-point packing beating both D₁₁ ≈ 3.5133 and the lattice crop √13 ≈ 3.6056. Every triple has maximum edge ≥ 1.0636.'
    : (currentMode === '19' || currentMode === '37')
      ? 'Curved concentric-ring packing beating the pure triangular lattice crop. Numerical LP finds a single equilibrium stress strictly positive on every triangle edge (rank(A_pos) = 2n−3).'
      : 'Exact small-n extremal packing showing unit-distance edges (cyan), diameter chords (coral), and unit equilateral triangles (gold).';
}}

function render() {{
  const cv = document.getElementById('cv');
  const ctx = cv.getContext('2d');
  const W = cv.width, H = cv.height;
  ctx.clearRect(0, 0, W, H);
  ctx.fillStyle = '#0b1220';
  ctx.fillRect(0, 0, W, H);

  if (currentMode === 'scaling') {{
    drawScaling(ctx, W, H);
    return;
  }}

  const showDisks = document.getElementById('tgDisks').checked;
  const showU = document.getElementById('tgU').checked;
  const showM = document.getElementById('tgM').checked;
  const showT = document.getElementById('tgT').checked;
  const showStress = document.getElementById('tgStress').checked;

  let pts, U, M, tris, omega = null, mu = null;
  let maxR = 2.5;
  let extraSquare = null;

  if (currentMode === '15c') {{
    const R11 = 1 / (2 * Math.sin(Math.PI / 11));
    pts = [];
    for (let k = 0; k < 11; k++) {{
      const a = 2 * Math.PI * k / 11;
      pts.push([R11 * Math.cos(a), R11 * Math.sin(a)]);
    }}
    const eps = 0.045 + 0.035 * Math.sin(t * 1.4);
    const s = (1 + eps) / 2;
    const rot = t * 0.55;
    const c = Math.cos(rot), sn = Math.sin(rot);
    const rawSq = [[-s,-s],[s,-s],[s,s],[-s,s]];
    extraSquare = rawSq.map(([x,y]) => [x*c - y*sn, x*sn + y*c]);
    pts = pts.concat(extraSquare);
    U = Array.from({{length:11}}, (_, k) => [k, (k+1)%11]);
    M = Array.from({{length:11}}, (_, k) => [k, (k+5)%11]);
    tris = [];
    maxR = R11 + 0.65;
  }} else {{
    const e = DATA.packings[currentMode];
    pts = e.points; U = e.U_edges; M = e.M_edges; tris = e.triangles;
    if (showStress && e.stress) {{ omega = e.stress.omega; mu = e.stress.mu; }}
    maxR = Math.max(...pts.map(p => Math.hypot(p[0], p[1]))) + 0.78;
  }}

  const scale = Math.min(W, H) * 0.45 / maxR;
  const cx = W / 2, cy = H / 2;
  const px = p => [cx + p[0]*scale, cy - p[1]*scale];

  if (currentMode === '15c') {{
    const R11 = 1 / (2 * Math.sin(Math.PI / 11));
    ctx.beginPath();
    ctx.arc(cx, cy, (R11 - 1)*scale, 0, Math.PI*2);
    ctx.fillStyle = 'rgba(52,211,153,0.06)';
    ctx.fill();
    ctx.setLineDash([4,4]);
    ctx.strokeStyle = 'rgba(52,211,153,0.45)';
    ctx.lineWidth = 1.2;
    ctx.stroke();
    ctx.setLineDash([]);
  }}

  if (showDisks) {{
    ctx.fillStyle = 'rgba(56,189,248,0.07)';
    ctx.strokeStyle = 'rgba(56,189,248,0.22)';
    ctx.lineWidth = 0.8;
    for (const p of pts) {{
      const [x,y] = px(p);
      ctx.beginPath();
      ctx.arc(x, y, 0.5*scale, 0, Math.PI*2);
      ctx.fill(); ctx.stroke();
    }}
  }}

  if (showT) {{
    ctx.fillStyle = 'rgba(251,191,36,0.23)';
    for (const tr of tris) {{
      ctx.beginPath();
      const [x0,y0] = px(pts[tr[0]]);
      ctx.moveTo(x0,y0);
      for (let k=1;k<3;k++) {{ const [xk,yk] = px(pts[tr[k]]); ctx.lineTo(xk,yk); }}
      ctx.closePath(); ctx.fill();
    }}
  }}

  if (showM) {{
    const maxMu = mu ? Math.max(...mu, 1e-9) : 1;
    ctx.setLineDash([6,5]);
    M.forEach(([i,j], idx) => {{
      const [x1,y1] = px(pts[i]), [x2,y2] = px(pts[j]);
      ctx.strokeStyle = mu ? `rgba(251,113,133,${{0.25 + 0.7*mu[idx]/maxMu}})` : 'rgba(251,113,133,0.55)';
      ctx.lineWidth = mu ? 1.1 + 2.6*mu[idx]/maxMu : 1.2;
      ctx.beginPath(); ctx.moveTo(x1,y1); ctx.lineTo(x2,y2); ctx.stroke();
    }});
    ctx.setLineDash([]);
  }}

  if (showU) {{
    const maxOm = omega ? Math.max(...omega, 1e-9) : 1;
    U.forEach(([i,j], idx) => {{
      const [x1,y1] = px(pts[i]), [x2,y2] = px(pts[j]);
      if (omega) {{
        const w = omega[idx];
        ctx.strokeStyle = w > 1e-3 ? '#fbbf24' : 'rgba(148,163,184,0.35)';
        ctx.lineWidth = w > 1e-3 ? 1.2 + 4.0*w/maxOm : 1.0;
      }} else {{
        ctx.strokeStyle = '#38bdf8';
        ctx.lineWidth = 2.0;
      }}
      ctx.beginPath(); ctx.moveTo(x1,y1); ctx.lineTo(x2,y2); ctx.stroke();
    }});
  }}

  if (extraSquare) {{
    ctx.setLineDash([5,3]);
    ctx.strokeStyle = '#34d399';
    ctx.lineWidth = 2.0;
    for (let k=0;k<4;k++) {{
      const [x1,y1] = px(extraSquare[k]), [x2,y2] = px(extraSquare[(k+1)%4]);
      ctx.beginPath(); ctx.moveTo(x1,y1); ctx.lineTo(x2,y2); ctx.stroke();
    }}
    ctx.setLineDash([]);
  }}

  const rPt = pts.length <= 15 ? 5.8 : (pts.length <= 19 ? 4.8 : 3.8);
  pts.forEach((p, idx) => {{
    const [x,y] = px(p);
    ctx.beginPath(); ctx.arc(x, y, rPt, 0, Math.PI*2);
    ctx.fillStyle = (currentMode === '15c' && idx >= 11) ? '#34d399' : '#f1f5f9';
    ctx.fill();
    ctx.strokeStyle = '#0f172a'; ctx.lineWidth = 1.2; ctx.stroke();
  }});
}}

function drawScaling(ctx, W, H) {{
  const pad = {{l: 58, r: 24, t: 36, b: 46}};
  const pw = W - pad.l - pad.r, ph = H - pad.t - pad.b;
  const xMap = n => pad.l + (n - 3) / 35 * pw;
  const yMap = d => pad.t + ph - (d - 0.8) / 7.2 * ph;

  ctx.strokeStyle = '#243044'; ctx.lineWidth = 1;
  ctx.font = '11px sans-serif'; ctx.fillStyle = '#94a3b8';
  for (let n=5; n<=35; n+=5) {{
    const x = xMap(n);
    ctx.beginPath(); ctx.moveTo(x, pad.t); ctx.lineTo(x, pad.t+ph); ctx.stroke();
    ctx.fillText(n, x-6, pad.t+ph+18);
  }}
  for (let d=1; d<=8; d++) {{
    const y = yMap(d);
    ctx.beginPath(); ctx.moveTo(pad.l, y); ctx.lineTo(pad.l+pw, y); ctx.stroke();
    ctx.fillText(d, pad.l-20, y+4);
  }}

  const drawCurve = (key, color, dash=[]) => {{
    ctx.setLineDash(dash); ctx.strokeStyle = color; ctx.lineWidth = 2.1;
    ctx.beginPath();
    DATA.scaling.forEach((r, idx) => {{
      const x = xMap(r.n), y = yMap(r[key]);
      if (idx===0) ctx.moveTo(x,y); else ctx.lineTo(x,y);
    }});
    ctx.stroke(); ctx.setLineDash([]);
  }};
  drawCurve('vor_ub', '#fb7185', [6,4]);
  drawCurve('thue', '#94a3b8', [2,4]);
  drawCurve('oler_lb', '#34d399', [6,4]);
  drawCurve('d_lat', '#38bdf8', []);

  ['4','5','7','15','19','37'].forEach(k => {{
    const p = DATA.packings[k];
    const x = xMap(p.n), y = yMap(p.D);
    ctx.beginPath(); ctx.arc(x, y, 6, 0, Math.PI*2);
    ctx.fillStyle = '#fbbf24'; ctx.fill();
    ctx.strokeStyle = '#0f172a'; ctx.lineWidth = 1.4; ctx.stroke();
    ctx.fillStyle = '#f1f5f9'; ctx.fillText(`n=${{p.n}}`, x+8, y-6);
  }});

  ctx.fillStyle = '#f1f5f9'; ctx.font = 'bold 13px sans-serif';
  ctx.fillText('Asymptotic Diameter Sandwich: Oler LB ≤ D(n) ≤ Voronoi UB', pad.l, 22);
}}

let last = performance.now();
function loop(now) {{
  const dt = Math.min(0.05, (now - last) / 1000);
  last = now;
  if (playing) {{
    t += dt;
    autoSwitchTimer += dt;
    render();
  }}
  requestAnimationFrame(loop);
}}

setMode('15c', true);
requestAnimationFrame(loop);
</script>
</body>
</html>
"""
    with open("animation/erdos99_animation.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("Wrote animation/erdos99_animation.html")


def main():
    data = load_data()
    fig = plt.figure(figsize=(11.2, 6.3), dpi=100)
    frames = []
    frames += make_scene1_title(fig)
    frames += make_scene2_packings(fig, data)
    frames += make_scene3_n15_continuum(fig, data)
    frames += make_scene4_stress(fig, data)
    frames += make_scene5_scaling(fig, data)
    plt.close(fig)

    out_gif = "animation/erdos99_resolution.gif"
    frames[0].save(
        out_gif,
        save_all=True,
        append_images=frames[1:],
        duration=85,
        loop=0,
        optimize=True,
    )
    size_mb = os.path.getsize(out_gif) / (1024 * 1024)
    print(f"Wrote {out_gif} ({len(frames)} frames, {size_mb:.2f} MB)")
    build_html(data)


if __name__ == "__main__":
    main()
