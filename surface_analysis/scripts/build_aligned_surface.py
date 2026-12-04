# build_aligned_surface.py
# Build human_pig_aligned_surface_potential.csv: the human-vs-pig surface
# potential table that the SURF evidence records cite.
#
# This reads ONLY files that are already in the repository. It does NOT need
# the large APBS .dx maps, because the per-residue potentials have already
# been extracted into surface_analysis/results/.
#
# Usage (from anywhere):
#   python3 scripts/build_aligned_surface.py
#
# Inputs:
#   results/human_150_residues.csv, results/pig_150_residues.csv   (0.15 M)
#   results/human_0M_residues.csv,  results/pig_0M_residues.csv    (0 M)
#   ../sequence_analysis/evidence/tables/Human_Pig_Residue_Correspondence.csv
#
# Output:
#   results/human_pig_aligned_surface_potential.csv
#       one row per alignment position where BOTH species were surface-sampled

import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent          # surface_analysis/scripts
TRACK = HERE.parent                             # surface_analysis
RESULTS = TRACK / "results"
CORR = (TRACK.parent / "sequence_analysis" / "evidence" / "tables"
        / "Human_Pig_Residue_Correspondence.csv")


def per_residue(species, condition):
    """Mean potential per residue, averaged over chains A and B."""
    f = RESULTS / f"{species}_{condition}_residues.csv"
    if not f.exists():
        sys.exit(f"missing input: {f}\nRun surface_findings.py first (see README).")
    df = pd.read_csv(f)
    g = (df.groupby(["res_num", "res_name"], as_index=False)
           .agg(potential=("potential", "mean"),
                n_chains=("chain", "nunique"),
                n_points=("n_points", "sum")))
    return g.rename(columns={"res_num": f"{species}_position",
                             "res_name": f"{species}_res_name",
                             "potential": f"{species}_{condition}",
                             "n_chains": f"{species}_n_chains",
                             "n_points": f"{species}_n_points"})


def main():
    if not CORR.exists():
        sys.exit(f"missing the sequence track's correspondence table:\n  {CORR}")

    corr = pd.read_csv(CORR)
    # keep alignment columns where both species have a residue
    corr = corr[corr["kind"].isin(["match", "substitution"])].copy()
    corr = corr.dropna(subset=["human_position", "pig_position"])
    corr["human_position"] = corr["human_position"].astype(int)
    corr["pig_position"] = corr["pig_position"].astype(int)

    out = corr[["alignment_column", "human_position", "human_aa",
                "pig_position", "pig_aa", "kind", "blosum62",
                "stable_across_tested_parameters"]]

    for cond in ("150", "0M"):
        for sp in ("human", "pig"):
            t = per_residue(sp, cond)
            if cond == "0M":   # res_name / counts already carried by the 0.15 M merge
                t = t[[f"{sp}_position", f"{sp}_{cond}"]]
            out = out.merge(t, on=f"{sp}_position", how="inner")

    out["diff_150"] = (out["human_150"] - out["pig_150"]).round(2)
    out["diff_0M"] = (out["human_0M"] - out["pig_0M"]).round(2)
    for c in ("human_150", "pig_150", "human_0M", "pig_0M"):
        out[c] = out[c].round(2)

    # segments whose human-pig alignment is uncertain (SURF-07)
    excl = set(range(151, 157)) | {509, 510}
    out["excluded_uncertain_alignment"] = out["human_position"].isin(excl)

    out = out.sort_values("human_position").reset_index(drop=True)
    dest = RESULTS / "human_pig_aligned_surface_potential.csv"
    out.to_csv(dest, index=False)

    print(f"wrote {dest}")
    print(f"aligned positions surface-sampled in BOTH species: {len(out)}")
    usable = out[~out["excluded_uncertain_alignment"]]
    top = usable.loc[usable["diff_150"].idxmax()]
    print(f"largest human-pig difference at 0.15 M: "
          f"{top['human_res_name']}{top['human_position']} {top['human_150']:+.2f} vs "
          f"{top['pig_res_name']}{top['pig_position']} {top['pig_150']:+.2f} "
          f"= {top['diff_150']:+.2f} kT/e")


main()
