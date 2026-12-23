# HLTH-20607: Lean 4 Elementary Ordered-Field Quantitative Model Inspired by HLTH-20607: Telemedicine Legal Regulation, Rural Access Expansion, and Governance Safety

[![Verify Lean 4](https://github.com/sntntHb/hlth-20607-telemedicine-legal-regulation-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20607-telemedicine-legal-regulation-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25517809.svg)](https://doi.org/10.5281/zenodo.25517809)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20607** (O. M. Drapkina and R. N. Shepel, *"Features of medical care using telemedicine technologies: legal regulation and open questions"*, *Profilakticheskaya Meditsina*, 2019, `doi:10.17116/profmed2019220315`).

## Verification
```bash
lean -o TelemedicineLegalRegulationResolution.olean TelemedicineLegalRegulationResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25517809`](https://doi.org/10.5281/zenodo.25517809)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25517808`](https://doi.org/10.5281/zenodo.25517808)

## Scope & Limitations (Archived)

This archived repository provides an elementary ordered-field quantitative formalization (partially template-based) inspired by the cited literature. The machine-checked proofs establish elementary algebraic and order-theoretic properties of the formal model and **do not resolve the underlying empirical, clinical, or public-health policy open problems** discussed in the referenced work.
