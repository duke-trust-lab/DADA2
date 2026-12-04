# Sequence evidence and cross-track integration

Owner: Canyang Xu. Numerical results were executed in Google Colab on 9 November 2026. Cross-track integration was checked on 18 November against commit 054513cf82598d5c2ad58202e249f59ec8eb59f2. This delivery does not represent a new scientific run, LLM batch or experimental validation.

## Start here

- [English notebook](Sequence_Complete_English.ipynb): six visual demonstration pages, executed analysis, SEQ records and integration audit. English presentation edits preserve numerical results; the presentation edits themselves were not rerun in Colab.
- [A1 evidence](../llm_runner/evidence/sequence_evidence_A1.md): eight source-linked records, replacing the sequence placeholder. Paths beginning `evidence/` and `integration/` in these records are relative to this directory.
- [Structured records](sequence_evidence_records.csv): observations, methods, sources, uncertainties and interpretation boundaries.
- [Team Drive delivery](https://drive.google.com/drive/folders/1QBWAr7v-QA-mco5CveIvQVOdQy6t6S7v): complete downloadable package, standalone interactive views and laboratory-resource source review.

## Results and reproducibility

The full-length comparison contains 356 identical residues, 149 substitutions and 11 gap columns across 516 columns (505 paired positions). Nine recorded QC assertions pass. Inputs, alignment, parameter settings, environment, annotation provenance, complete bidirectional mappings, structure mappings and figures are under `evidence/`. `evidence/output_checksums.json` preserves the cloud-run file hashes. The notebook contains frozen source data for rerunning the analysis in Colab.

Human catalytic residues E359/H384 and zinc ligands H112/H114/H356/D441 are conserved. Exploratory candidates are N185/T182, S205/K202 and E208/K205, selected by explicit annotation/property rules. These are cross-species differences, not validated functional effects or clinical variants. No ESM-2 scores are included.

## Reconciliation with the structural track

Seven human positions differ between the draft and representative sequence maps: 151–155, 509–510. All are uncertain under the sequence sensitivity checks; 156 is also uncertain even where the two selected maps agree. See `integration/draft_mapping_discrepancies.csv`. Do not interpret alternate gap placements as experimentally established structural differences.

The draft sequence summary used 506 pairs and 355 identities; this analysis uses 505 pairs and 356 identities. The original draft map, STRUCT records and archived formal runs remain unchanged. Draft-map-dependent structural RMSDs and local deviations need a sensitivity check before revised structural evidence is frozen. This PR does not recompute those metrics.

The supplied mature human/pig shared models passed 1,936 chain-residue identity checks against the reference sequences. For these files, full-length UniProt position is model label_seq_id +29 (human) or +24 (pig). Experimental PDB author numbers require the separate SIFTS map. These checks do not independently validate unseen PQR files or APBS results. Priority residues around human 281/347 and surface-track regions are listed in `integration/team_priority_residues.csv`.

## Run and integrate

See [AGENT_RUNBOOK.md](AGENT_RUNBOOK.md) for installation, a noninteractive full rerun, input/output contracts, failures and interpretation limits.

```sh
# Validate saved artifacts (standard Python; no scientific recomputation)
python3 sequence_analysis/verify_integration.py

# Recompute after installing sequence_analysis/requirements.txt
python sequence_analysis/run_analysis.py --output /tmp/ada2-sequence-run-001
```

The CLI reuses the checked notebook's scientific cells. It does not overwrite the notebook, archived evidence or frozen LLM inputs. See `run_status.json` and `execution.log` in the new run directory for the actual outcome. The notebook remains available for a guided Colab presentation.

At the December 4 review, PR #2 is merged and the repository contains 15 completed formal runs: three each for A0–A4 (41 hypotheses total). A1/A4 were run on December 2. Earlier statements about a missing sequence or surface package describe the November 18 integration snapshot, not the current repository. Run-log presence does not establish hypothesis accuracy or biological validation.

The seven draft-map discrepancies remain documented for sensitivity review; this delivery does not recalculate Pranshul's structural metrics. Preserve old run lineage if any evidence is revised. The existing hypothesis ledger is a traceability snapshot, not a completed claim-level review. Source-check new sequence claims with the supplied template before medical evaluation.
