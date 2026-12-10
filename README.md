# Sharp Harris–Markov asymptotics and pointwise Walsh sensitivity

[Read the preprint (PDF)](preprint/FHKL_paper_v0.6.pdf) · [LaTeX source](preprint/FHKL_paper_v0.6.tex) · [Lean audit](verification/FULL-AUDIT.txt)

The preprint gives the sharp fixed-order asymptotics for two weighted derivative problems, refutes the linear-growth conjecture for the extremal constant K_d of Filmus–Hatami–Keller–Lifshitz, and determines the optimal pointwise ℓ¹ sensitivity constant for homogeneous Walsh polynomials. It does not resolve the separate conjecture on average total influence.

## Reproduce the Lean verification

Use [Lean 4.24.0](https://lean-lang.org/) and the checked-in Lake manifest:

    lake exe cache get
    lake build
    lake env lean -DwarningAsError=true AuditCompletion.lean

The reference build completed 7,385 jobs. The 15 audited declarations depend only on the standard Lean principles propext, Classical.choice, and Quot.sound. No sorry or project-specific mathematical axiom is used.

| Result | Lean declaration |
| --- | --- |
| Sharp limits for every fixed derivative order | FHKL.Completion.paper_main |
| Exact pointwise sensitivity constant | FHKL.homogeneous_walsh_sensitivity_eq |
| Sharp pointwise Walsh sensitivity limit | FHKL.Completion.paper_walsh_asymptotic |
| Two-term expansion for the explicit witness | FHKL.Completion.paper_witness_second_term |

The numerical table is illustrative. Its reproduction script is in the preprint directory and requires NumPy and SciPy.
