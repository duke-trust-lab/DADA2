# Surface track: preparation and electrostatics settings

The starter packet requires each track to freeze a common specification, and
for electrostatics to record "pH, ionic strength, charge assignment, and the
treatment of zinc, glycans, and missing residues". This file is that record.

It exists because the repository stores the **outputs** of PDB2PQR and APBS but
not the **settings** used to produce them. Without the settings the four `.dx`
maps cannot be regenerated, so the surface track is reproducible only from the
per-residue tables in `results/`, not from the structures.

Status of each item below:

- **RECORDED** — stated in this repository, verified
- **DERIVED** — recomputed from the `.pqr` files in `inputs/` on 2026-12-03
- **MISSING** — not in the repository; recover from the original APBS input
  files or working notes, or state that it cannot be recovered

---

## 1. Source structures — RECORDED

| Item | Value |
|---|---|
| Human | `structure_prediction/shared_models/HUM_ADA2_mature30-511_dimer_Zn_s101_model0.cif` |
| Pig | `structure_prediction/shared_models/PIG_ADA2_mature25-510_dimer_Zn_s101_model0.cif` |
| Selection | AlphaFold 3 top-ranked model, seed 101, templates on, model 0 |
| Modelled segment | human UniProt 30–511, pig UniProt 25–510 |
| Chains | two per structure (A and B) |

## 2. PDB2PQR — partly RECORDED, partly MISSING

| Item | Status | Value |
|---|---|---|
| pH | RECORDED | 7.4 |
| Residue naming in output | RECORDED | AMBER-style (HID, HIP, CYX) |
| His391 protonation | RECORDED | assigned HIP (positively charged); SURF-03 notes its value depends on this |
| Zinc | RECORDED | present in the AlphaFold models, **removed** during preparation |
| Glycans | RECORDED | not present in the models, not added |
| Forcefield | **MISSING** | the AMBER-style naming implies `--ff=AMBER`, but the exact flag was not recorded |
| Protonation method | **MISSING** | PROPKA or another method, and whether `--titration-state-method=propka` was used |
| Version | **MISSING** | PDB2PQR version and the exact command line |
| Missing residues / termini | **MISSING** | whether any residue was rebuilt, and how chain termini were capped |

## 3. Structures as prepared — DERIVED 2026-12-03

Recomputed from `inputs/human_uniprot.pqr` and `inputs/pig_uniprot.pqr`:

| Quantity | Human | Pig |
|---|---|---|
| Atoms | 15768 | 15656 |
| HETATM records | 0 | 0 |
| Chains | A, B | A, B |
| Net charge | **+12.00 e** | **+10.00 e** |
| Extent including atomic radii (x, y, z) | 79.8 × 84.1 × 100.5 Å | 105.0 × 80.1 × 82.2 Å |

Two things follow. First, zero HETATM records confirms independently that the
zinc ions were removed, which is why SURF-05 reports an artificially negative
active site. Second, the net charges differ by 2 e in the same direction as the
surface comparison in SURF-01; this is a property of the prepared structures,
not a new result, and it has deliberately **not** been added to any SURF record,
because those records are frozen inputs to the 15 formal LLM runs.

## 4. APBS — partly RECORDED, mostly MISSING

| Item | Status | Value |
|---|---|---|
| Ionic strength | RECORDED | 0 M and 0.15 M, two maps per species |
| Output | RECORDED | `human_0M.dx`, `human_150.dx`, `pig_0M.dx`, `pig_150.dx`, about 120 MB each |
| Units | RECORDED | kT/e |
| Calculation type | **MISSING** | `mg-auto` or `mg-manual` |
| Grid points (`dime`) | **MISSING** | — |
| Coarse grid (`cglen`) | **MISSING** | must cover the molecule; ≥1.7× extent gives roughly 136×143×171 Å (human), 179×136×140 Å (pig) |
| Fine grid (`fglen`) | **MISSING** | roughly 1.2× extent: 96×101×121 Å (human), 126×96×99 Å (pig) |
| Solute dielectric (`pdie`) | **MISSING** | commonly 2 |
| Solvent dielectric (`sdie`) | **MISSING** | commonly 78.54 |
| Ion species, charge and radius | **MISSING** | the 0.15 M run needs ±1 ions and a radius, commonly 2.0 Å |
| Surface model (`srfm`), charge mapping (`chgm`), boundary (`bcfl`) | **MISSING** | — |
| Solvent radius, surface density, temperature | **MISSING** | temperature matters because the output unit kT/e depends on it |
| APBS version | **MISSING** | — |

The grid figures above are **arithmetic from the molecule's size, not a record
of what was run.** They are a sanity check for whatever the real input files
say, not a substitute for them.

## 5. Sampling of the surface from the maps — RECORDED

Implemented in `scripts/surface_findings.py` (version 2):

| Item | Value |
|---|---|
| Sample point | 3.0 Å outward from each atom, away from the molecular centre |
| Kept only if | at least 2.5 Å from every atom (i.e. in open solvent) |
| Potential read at | the nearest grid point |
| Aggregation | mean per residue, then mean over chains A and B |
| Buried residues | no kept sample points, so absent from the tables |

One consequence worth repeating: a residue sampled at one or two points is less
reliable than one sampled at fifteen. SURF-03 notes that Arg395 has only 1–2
sample points per chain, and that is the hypothesis H7 rests on.

## 6. Numbering — RECORDED

PDB2PQR numbers residues 1..N within each chain. `scripts/renumber_pqr.py`
converts to UniProt numbering, leaving coordinates unchanged so the existing
`.dx` maps still apply:

- human UniProt = file number + 29
- pig UniProt = file number + 24
- 3LGD author numbering = human UniProt − 26

Checked against the UniProt sequences for every surface residue: 441/441 human,
460/460 pig.

## 7. What to do about the missing items

The four `.dx` maps already exist, so the current results stand and the LLM runs
that used them are unaffected. The gap matters for anyone who wants to *repeat*
the calculation — at a second pH, with zinc retained, or as an independent check.

In order of effort:

1. Recover the original APBS input files and paste them into section 4. If
   PDB2PQR was run through its web server, the job page also records the flags.
2. Failing that, read the headers of the four `.dx` files, which carry `object`,
   `origin` and `delta` lines. Those give the grid dimensions, spacing and origin
   directly, which fixes `dime`, `cglen` and `fglen` without guessing.
3. If neither is available, say so here explicitly. "Not recoverable" is a
   usable statement in a methods section; silence is not.
