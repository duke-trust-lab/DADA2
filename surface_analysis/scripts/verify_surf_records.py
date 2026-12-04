# verify_surf_records.py
# Recompute every numeric claim in SURF-01 .. SURF-07 from the files in this
# repository and compare with what the evidence records state.
#
# This CHANGES NOTHING. It only recomputes and reports PASS / MISMATCH, so the
# records can be marked as numerically checked without editing the frozen
# evidence package that the 15 formal LLM runs were built from.
#
# Usage (from surface_analysis/):
#   python3 scripts/verify_surf_records.py

from pathlib import Path

import pandas as pd
from scipy.stats import spearmanr

HERE = Path(__file__).resolve().parent
RESULTS = HERE.parent / "results"

checks = []


def check(label, got, want, tol=0.015):
    if isinstance(want, (int,)) and isinstance(got, (int,)):
        ok = got == want
    else:
        ok = abs(float(got) - float(want)) <= tol
    checks.append(ok)
    mark = "PASS  " if ok else "MISMATCH"
    shown = f"{got:.2f}" if isinstance(got, float) else str(got)
    print(f"  {mark} {label:<58} record={want}  recomputed={shown}")


def residues(species, cond):
    """Per-residue potential, averaged over chains A and B."""
    df = pd.read_csv(RESULTS / f"{species}_{cond}_residues.csv")
    return (df.groupby(["res_num", "res_name"], as_index=False)
              .agg(potential=("potential", "mean")))


def seg(df, lo, hi):
    return df[(df.res_num >= lo) & (df.res_num <= hi)]


h150, p150 = residues("human", "150"), residues("pig", "150")
h0, p0 = residues("human", "0M"), residues("pig", "0M")

print("SURF-01  overall surface comparison at 0.15 M")
check("human surface residues", len(h150), 223)
check("human mean potential", h150.potential.mean(), 0.36)
check("human residues > +3 kT/e", int((h150.potential > 3).sum()), 16)
check("human residues < -3 kT/e", int((h150.potential < -3).sum()), 8)
check("pig surface residues", len(p150), 232)
check("pig mean potential", p150.potential.mean(), 0.12)
check("pig residues > +3 kT/e", int((p150.potential > 3).sum()), 6)
check("pig residues < -3 kT/e", int((p150.potential < -3).sum()), 7)

print("\nSURF-02  region R1, human 30-50 / pig 25-45")
check("human R1 residues", len(seg(h150, 30, 50)), 17)
check("human R1 mean", seg(h150, 30, 50).potential.mean(), 2.30)
check("pig R1 residues", len(seg(p150, 25, 45)), 16)
check("pig R1 mean", seg(p150, 25, 45).potential.mean(), 0.56)
check("human Met44", h150.loc[h150.res_num == 44, "potential"].iat[0], 5.40)
check("pig Met39", p150.loc[p150.res_num == 39, "potential"].iat[0], 0.69)
check("human Arg49", h150.loc[h150.res_num == 49, "potential"].iat[0], 2.24)
check("pig Gln44", p150.loc[p150.res_num == 44, "potential"].iat[0], -0.57)

print("\nSURF-03  region R2, human 389-400 / pig 386-397")
check("human R2 residues", len(seg(h150, 389, 400)), 5)
check("human R2 mean", seg(h150, 389, 400).potential.mean(), 6.83)
check("pig R2 residues", len(seg(p150, 386, 397)), 5)
check("pig R2 mean", seg(p150, 386, 397).potential.mean(), 0.45)
check("human Arg395", h150.loc[h150.res_num == 395, "potential"].iat[0], 11.19)
check("pig Trp392", p150.loc[p150.res_num == 392, "potential"].iat[0], -0.57)
check("human His391", h150.loc[h150.res_num == 391, "potential"].iat[0], 15.02)

print("\nSURF-04  region R3, human 460-500 / pig 457-497")
check("human R3 residues", len(seg(h150, 460, 500)), 19)
check("human R3 mean", seg(h150, 460, 500).potential.mean(), 0.71)
check("pig R3 residues", len(seg(p150, 457, 497)), 21)
check("pig R3 mean", seg(p150, 457, 497).potential.mean(), -0.33)
check("human Lys466", h150.loc[h150.res_num == 466, "potential"].iat[0], 5.62)
check("pig Thr463", p150.loc[p150.res_num == 463, "potential"].iat[0], 0.94)
check("human Lys498", h150.loc[h150.res_num == 498, "potential"].iat[0], 0.58)
check("pig Glu495", p150.loc[p150.res_num == 495, "potential"].iat[0], -3.47)
check("human Lys499", h150.loc[h150.res_num == 499, "potential"].iat[0], 1.03)
check("pig Glu496", p150.loc[p150.res_num == 496, "potential"].iat[0], -1.62)

print("\nSURF-05  zinc-ligand position (null result)")
check("human His114", h150.loc[h150.res_num == 114, "potential"].iat[0], -20.34)
check("pig His109", p150.loc[p150.res_num == 109, "potential"].iat[0], -19.73)

print("\nSURF-06  ionic-strength robustness, 0 M vs 0.15 M")
# SURF-06 cites human_salt_check.csv / pig_salt_check.csv, which compare.py
# writes with ONE ROW PER CHAIN. The median and correlation below therefore use
# per-chain values, not the chain-averaged values used everywhere above.
for sp, med, rho in (("human", -1.69, 0.95), ("pig", -1.50, 0.97)):
    m = pd.read_csv(RESULTS / f"{sp}_salt_check.csv")
    check(f"{sp} median shift (per chain)", m["change"].median(), med)
    check(f"{sp} Spearman rank correlation (per chain)",
          spearmanr(m.potential_0M, m.potential_150).statistic, rho, tol=0.006)
for name, lo_h, hi_h, lo_p, hi_p, wh, wp in (
        ("R1", 30, 50, 25, 45, 6.34, 2.48),
        ("R2", 389, 400, 386, 397, 11.91, 2.77),
        ("R3", 460, 500, 457, 497, 3.32, 1.03)):
    check(f"{name} human mean at 0 M", seg(h0, lo_h, hi_h).potential.mean(), wh)
    check(f"{name} pig mean at 0 M", seg(p0, lo_p, hi_p).potential.mean(), wp)

print("\nSURF-07  method note")
aligned = RESULTS / "human_pig_aligned_surface_potential.csv"
if aligned.exists():
    a = pd.read_csv(aligned)
    check("aligned positions sampled in both species", len(a), 199)
    usable = a[~a.excluded_uncertain_alignment]
    top = usable.loc[usable.diff_150.idxmax()]
    check("largest aligned human-pig difference", float(top.diff_150), 11.76)
    check("that difference is at human position", int(top.human_position), 395)
else:
    print("  SKIPPED - run build_aligned_surface.py first")

n = len(checks)
print(f"\n{'='*78}\n{sum(checks)} of {n} numeric claims reproduce from the repository.")
if all(checks):
    print("SURF-01 to SURF-07: every stated number recomputes. No record was edited.")
else:
    print("Some numbers do NOT reproduce - investigate before the handoff.")
    print("Do NOT edit the frozen evidence package; record the discrepancy as an erratum.")
