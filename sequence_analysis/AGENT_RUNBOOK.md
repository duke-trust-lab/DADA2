# Running the sequence analysis

This tool reproduces the frozen human Q9NZK5 versus pig P58780 ADA2 comparison. It produces sequence mappings, annotated differences, human structure context and figures. It does not accept arbitrary proteins, predict pathogenicity, call an LLM, or establish functional effects.

## Choose the operation

| Need | Command | Scientific computation? |
|---|---|---|
| Inspect the delivered evidence and runner integration | `python3 sequence_analysis/verify_integration.py` | No; checks saved hashes, maps and prompt consistency |
| Recompute the full analysis | `python sequence_analysis/run_analysis.py --output /absolute/path/to/new-run` | Yes; executes the notebook's scientific cells |
| Inspect all five LLM inputs | `python3 llm_runner/runner/llm_runner.py dry-run` | No API call; prompt checks only |

The English notebook is the canonical scientific implementation and demonstration artifact. The CLI checks each scientific cell against `execution_spec.json`, then executes those cells with a new output directory and browser displays disabled. It skips Colab installation/download cells and replaces historical packaging with a fresh run status and checksum manifest. The notebook and archived outputs are never overwritten.

## Install once

Use Python 3.12 in a fresh virtual environment. No GPU, credentials, Google Drive mount, or OpenAI key is needed. Installation requires package-index access; computation uses local frozen files.

```sh
# From the repository root
python3.12 -m venv .venv-sequence
. .venv-sequence/bin/activate
python -m pip install -r sequence_analysis/requirements.txt
python sequence_analysis/run_analysis.py --help
```

Dependencies are pinned for the headless replay. They are not presented as the original Colab environment: the November 9 run used Python 3.13.18 and NumPy 2.4.6. The original environment is preserved in `evidence/environment.txt` and `evidence/run_metadata.json`; each new run records its own environment. Agreement is checked numerically rather than assuming identical image bytes across environments.

## Run without interaction

```sh
python sequence_analysis/run_analysis.py --output /tmp/ada2-sequence-run-001
```

`--output` must identify a new directory. To rerun, select another directory; there is no overwrite option. Commands work from any working directory when the script path is absolute. An optional `--inputs /path/to/frozen-inputs` selects a relocated copy of the same checked inputs. It is not an option for changing reference sequences.

The input contract is the file/hash map in `execution_spec.json`: two FASTA sequences, two UniProt annotations, two human mmCIF structures, two SIFTS XML archives, the source manifest, sequence versions, and the prior alignment regression fixture. All required files must match before computation starts. The CLI restores these files into the run directory and recalculates `alignment.fasta`.

## Execution order

1. Check Python assertions are enabled, dependency versions, required input hashes and scientific-cell hashes. Reject an existing output directory.
2. Load and validate full-length sequences and annotations.
3. Enumerate global alignments and sensitivity settings; construct bidirectional maps and uncertainty flags.
4. Classify substitutions and map human functional annotations.
5. Validate SIFTS against experimental coordinates; calculate same-chain heavy-atom distances.
6. Apply the exploratory candidate rules; generate static figures and interactive HTML.
7. Run scientific QC, compare every recomputed CSV with the archived numerical tables, compare the summary, and write a completion status and file hashes.

The process emits a small JSON result to stdout. Detailed cell progress and Python diagnostics are written to `execution.log`. For scheduled or remote execution, collect the output directory even when execution fails. Run through a notebook shell cell on a cloud VM if cloud execution is preferred; no browser UI is required by the CLI.

## Completion and failure contract

| Exit | Status | Agent action |
|---|---|---|
| 0 | `completed` | Read `run_status.json` and `summary.json`; return paths to the results |
| 2 | `preflight_failed` | Read stderr JSON; fix installation, missing/changed input, edited notebook or reused output path; no scientific run started |
| 1 | `failed` | Keep `execution.log` and `run_status.json`; stop downstream evidence use and request review |

A killed process can leave `status: running`; treat it as incomplete. Do not infer completion from the existence of a CSV. There is no automatic retry, silent truncation of alignments, or fallback to cached results. Never use `python -O`, which disables the scientific assertions. Do not edit expected counts or checksums merely to make a failed run pass.

Success requires the recorded QC to pass, all archived CSV comparisons to pass (relative tolerance 1e-6, absolute tolerance 1e-8 for floating-point values), and the summary to match. Hashes prove file integrity, not experimental validity. Browser rendering of interactive HTML may fetch visualization JavaScript; the CLI itself does not download scientific inputs.

## Outputs and how to use them

| File or directory | Meaning |
|---|---|
| `run_status.json` | Completion/failure, last cell, source hashes and numerical regression results |
| `execution.log` | Actual execution progress and diagnostics |
| `summary.json` | Counts, candidate positions, uncertainty positions and QC results |
| `run_metadata.json`, `environment.txt` | Actual runtime dates and installed environment |
| `analysis_specification.json` | Alignment, chemical classes, geometry and selection rules |
| `inputs/` | Frozen sources plus newly computed alignment |
| `tables/Human_Pig_Residue_Correspondence.csv` | One row per alignment column; both UniProt positions, amino acids, comparison type and stability flags |
| `tables/human_to_pig.csv`, `tables/pig_to_human.csv` | Directional residue lookup; missing correspondence is a gap, not zero |
| `tables/all_differences.csv` | Full substitutions and gaps, including uncertain mappings |
| `tables/all_149_substitutions_annotated.csv` | All substitution flags, annotation selection and human distance context |
| `tables/Sequence_to_Structure_Residue_Mapping.csv` | Structure, chain, author/label identifiers and coordinate availability |
| `tables/candidate_sites.csv`, `candidate_evidence_cards.csv` | All three candidates and explicit evidence/limitations |
| `figures/` | Seven PNG/SVG figure pairs and two interactive HTML views |
| `output_checksums.json` | Hashes of generated artifacts after successful completion |

All sequence positions are 1-based full-length UniProt positions unless named otherwise. `alignment_column`, PDB author IDs, insertion codes and model label IDs are separate fields. Never join datasets using a single assumed global offset. Chemical flags overlap; do not sum them. Empty distances mean unavailable context, not a measured distance of zero.

## Evidence publication and LLM integration

Recomputation does not automatically rewrite `llm_runner/evidence/sequence_evidence_A1.md`. That file is the reviewed narrative evidence block; preserve it in existing archived runs. Its identical text is used for A1 and A4. If inputs, methods or evidence change, review the results and version the new evidence explicitly before further formal runs.

As of the December 4 repository review, the sequence PR is merged and A0–A4 each have three completed run logs. The December 2 A1/A4 results are teammate-generated outputs, not new results from this replay tool. This handoff changes neither model inputs nor archived responses. Claim-level review and medical assessment remain separate tasks.

## Limits for an agent-facing interface

Expose `run_analysis.py` as a fixed-dataset replay job with an output-directory argument. Report status, artifact paths and uncertainty alongside any figures. Do not expose arbitrary notebook paths or accept user-provided code. The existing scientific cells are hash-checked, but code review is still required when maintaining the notebook. Changing the biological inputs requires a new analysis specification: the current method contains ADA2-specific lengths, annotation positions and baseline assertions.

A later interface can show residue lookup, comparison figures and source-linked evidence. Building that interface, running new LLM batches, clinical interpretation, and medical-team approval are outside this tool's responsibilities.
