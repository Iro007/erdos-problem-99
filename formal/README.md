# Formal work on Erdős 99

The exact question is a definition (`Statement`), not a theorem.
The upstream [source](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/99.lean)
is stored as text for comparison only. Its proof placeholder is never imported.
We use EuclideanSpace over the reals indexed by Fin 2. Metadata attributes
and the upstream utility import are omitted. The toolchain and mathlib
revision match the downloaded Formal Conjectures project.

From this directory with Elan and Python installed, run

```
python audit.py
lake exe cache get Mathlib.Analysis.InnerProductSpace.PiL2 Mathlib.Topology.MetricSpace.Bounded Mathlib.Order.Filter.Extr
lake build
lake env lean Erdos99.lean
```

The reduction requires all positive tolerances at each fixed configuration.
This is stronger than allowing the threshold on n to depend on the tolerance.
The algebraic counting lemmas accept the cap and Euler inequalities as
hypotheses. No area calculation, geometric planarity argument or global
optimality claim is certified by these algebraic lemmas.

## First-order obstruction

`Motion.lean` proves the pairwise displacement estimates and rescaling
argument for global optimality. `Bridge.lean` combines them by finite
intersection on a right neighborhood of zero. The result
`Erdos99.no_motion` excludes a field of velocities with nonnegative
contact derivatives and strictly negative derivatives on every diameter
pair in a global minimizer. This does not exclude flexes with a zero
diameter derivative or establish that a unit triangle exists.

`Barrier.md` gives an informal infinite family explaining why this
necessary condition alone cannot resolve #99. Run
`python ../scripts/ring99.py` for numerical checks of the identity and
asymptotic gap. The example is not formalized.

## Finite capacity

Threshold.lean is the unchanged Lean source from Vasily Psykovsky,
*Concentration and Critical Capacity in Planar Minimum-Diameter Packings*,
version 1.0, [Zenodo supplement](https://doi.org/10.5281/zenodo.25114621),
lean/Threshold.lean, copyright 2026 Vasily Psykovsky, Apache License 2.0
(see Apache-2.0.txt). Its upstream SHA-256 is
cf3c6cdd7a792366030e89c39227dfb8a5e1bcfeb71bdb9f581e4b0bd5a9e0d8.
This project checks it on 4.34.1 instead of the author's 4.33.1.
Lake builds missing dependencies automatically.

Capacity99.lean imports Bridge and Threshold. The combined statement
uses actual pair counts, but the cap-area inequality and the unit edge
bound are inputs. The scalar B and c are not constructed in Lean.
Use e>0 as in near99.md and n≥3 for the triangle-free Euler estimate.
No theorem here proves the structural reduction to a polygon. Wall.md
distinguishes the extra geometric hypotheses and informal argument.
