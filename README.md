# ThermVision-DB protocol-sensitivity evaluation audit

Companion materials for **Protocol Sensitivity in Synthetic Thermal Video Face Recognition: An Evaluation Audit of ThermVision-DB**.

Authors: Idham Khaliq; Uturestantix; Ari Warokka. Correspondence: 2508048015@webmail.uad.ac.id.

## Contents
- `notebooks/`: four source-only archival derivatives for ArcFace frozen embedding extraction, confirmatory analysis, B2-G geometry and AdaFace secondary-probe robustness.
- `results/`: 12 byte-identical frozen aggregate CSVs (64 summary records, not inferential sample size), with interpretation and attribution notes.
- `EXTERNAL_INPUTS.md`, `ENVIRONMENT_OBSERVED.json`, `SOURCE_PROVENANCE.json`: prerequisites, observed environment and provenance.
- `SHA256SUMS.txt` and `scripts/verify_package.py`: integrity of this exact snapshot only. Run `python scripts/verify_package.py` from an unmodified extracted package or checkout.

## Dataset and upstream models
ThermVision-DB is a third-party benchmark. Cite Farooq, Shariff and Corcoran (2026), https://doi.org/10.1016/j.dib.2026.112506, and obtain the dataset from https://doi.org/10.57967/hf/7026 under provider terms. No raw media, annotations, frame plan, identity-level tables, embeddings, pretrained weights or third-party model source are distributed here. Obtain required upstream materials independently. See LICENSE_SCOPE.md.

## Scope and interpretation
The fixed study contains 50 synthetic identities, 100 videos and 30,200 frames; identity is the inferential unit. No recognition fitting on ThermVision-DB. Crop expansion 1.20; B16 primary, B8/B32 sensitivity; seed 20260920; 20 C2 draws. Exactly three primary tests; 100,000 Monte Carlo samples with +1 correction; 10,000 identity bootstrap replicates. Same-sequence construction is easier, not automatically conventional leakage. B2 is a context/background proxy, not pure background or causal proof. C2 closeness is not equivalence. Two fixed probes support directional robustness, not causal model comparison. No external validity on real sensors, humans, independent sessions or future identities.

## Reproduction boundaries
This package supports source inspection and checking exported summaries. It is not a standalone end-to-end replication: historical external inputs, checkpoints, integrity records, and a compatible runtime are required; not every dependency version is pinned. The original execution guards are retained. Notebook code was not executed in assembling this snapshot, and behavioral equivalence or replay is not certified. Do not bypass hash gates or claim new outputs are historical evidence. The package verifier checks bytes, not scientific validity.

## Citation
Cite the version-specific Zenodo DOI once issued for the new GitHub repository release. No DOI or published journal status is asserted in this candidate. Historical archives are separate.
