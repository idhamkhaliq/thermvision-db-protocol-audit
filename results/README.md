# ThermVision-DB Evaluation Audit: Aggregate Research Results

Aggregate results from the frozen v0.2.0 results package, included in the v1.0.0 repository candidate.
Companion manuscript: Protocol Sensitivity in Synthetic Thermal Video Face Recognition: An Evaluation Audit of ThermVision-DB.
Manuscript authors: Idham Khaliq; Uturestantix; Ari Warokka.
Corresponding author: 2508048015@webmail.uad.ac.id.

## Contents and attribution
This archive contains 12 original machine-readable aggregate result tables (64 summary records) from the authors' completed evaluation audit. The tables are byte-identical to the selected frozen historical exports; no estimate, label, row, precision, statistical method or hypothesis has been changed or recalculated. The inferential unit is the synthetic identity (N=50), not the number of summary records. C2 records summarize 20 prespecified random B16 draws across the benchmark; direction_rank1 lists aggregate direction rates.

The third-party benchmark is ThermVision-DB, described by Farooq, Shariff and Corcoran, Data in Brief 65 (2026), 112506, https://doi.org/10.1016/j.dib.2026.112506. Official dataset: https://doi.org/10.57967/hf/7026 (https://huggingface.co/datasets/MAli-Farooq/ThermVision-DB). Obtain the dataset independently from its provider under its applicable access and use conditions. This archive does not include or license the dataset, raw media, annotations, frame selections, identity-linked tables, per-video geometry tables, embeddings, pretrained model weights, or third-party source code. Any license selected for this release applies only to author-controlled material, not upstream assets. Cite the DOI of the new repository release once it is actually issued by Zenodo.

## Interpretation and limitations
Legacy B2 contrast labels in primary_B_null_summary.csv and primary_hypotheses.csv are preserved verbatim. They denote the face-replaced context/background proxy, not pure background or proof of a causal shortcut. The null_ci_low and null_ci_high fields are reported sampled-null percentile bounds, not effect confidence intervals. C2 numerical proximity to uniform is not equivalence. ArcFace bootstrap intervals are condition-level; do not reconstruct paired-effect intervals. AdaFace contrast p-values are blank by design. Set 1 and Set 2 are generated sequence conditions, not independent acquisition sessions. Two fixed probes support directional robustness, not causal comparison or real thermal biometric validity.

This archive permits inspection of exported summaries, not independent replay of identity-level tests, permutations, bootstrap samples, per-identity plots, B2-G video geometry or feature extraction. The results directory does not contain scientific notebooks, runtime environment or historical verification scripts. Source-only notebooks and environment observations are provided at repository level. No new experiment was performed to assemble this archive.

## Integrity
The root SHA256SUMS.txt covers repository content files except itself. Checksums establish byte integrity, not scientific validity. The full historical evidence is retained unchanged in the research archive.
