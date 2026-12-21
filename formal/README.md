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
