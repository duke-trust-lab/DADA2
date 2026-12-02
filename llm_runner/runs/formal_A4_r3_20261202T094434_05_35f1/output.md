# formal_A4_r3_20261202T094434_05_35f1

condition: A4  
model_returned: gpt-6-astra  
reasoning_effort: medium  
prompt_version: v1.0  
status: completed

## hypotheses

### hypotheses[1]

#### title

1. Binding-interval substitutions alter free-adenosine handling without removing the catalytic machinery

#### question_and_explanation

Do human S205/pig K202 and human E208/pig K205 contribute to the activity difference? These substitutions occur in an annotated substrate-binding interval (SEQ-06), while annotated catalytic and zinc-binding residues are conserved (SEQ-04). They could affect substrate access or catalytic conformations rather than replace the core chemistry. Pig ADA2 might therefore retain DNA binding or DNA-associated deamination, but neither follows from sequence conservation alone.

#### supporting_evidence_ids

- CTX-01
- CTX-02
- SEQ-04
- SEQ-06

#### conflicting_evidence_ids

- SEQ-07

#### evidence_notes

CTX-01 reports a direction, not an effect size or assay conditions. SEQ-06 establishes substitutions within an annotated interval, not direct substrate contacts. SEQ-07 places these candidates away from the defined catalytic/zinc anchors in human structures; it argues against describing them as demonstrated catalytic-contact mutations. CTX-04 motivates separate DNA-function measurements but supplies no pig result.

#### alternative_explanation

Different amounts of properly folded, processed, glycosylated or zinc-loaded protein could explain the apparent activity gap. Assay conditions, dimer assembly or substitutions elsewhere could also dominate.

#### proposed_test

After verifying the actual constructs, compare matched human and pig wild types with reciprocal single and double substitutions: human S205K/E208K and pig K202S/K205E. Measure initial adenosine-to-inosine rates across substrate concentrations and a shared condition range. Separately compare wild-type human and pig DNA binding and DNA-incorporated deoxyadenosine-to-deoxyinosine conversion, with strand cleavage measured independently. Extend the DNA panel to mutants only if the initial results justify it.

#### predicted_outcome_if_true

Pig humanizing substitutions increase free-adenosine activity and reciprocal human substitutions reduce it without corresponding losses of folding or dimer abundance. A change in apparent substrate dependence would support altered substrate handling, although it would not directly measure binding affinity. Detectable pig DNA binding or editing despite low free-adenosine activity would establish preservation of that measured function.

#### falsifying_outcome

No meaningful kinetic change in either reciprocal mutant series, despite comparable protein quality and adequate assay sensitivity, would weaken this specific explanation. Elimination of the wild-type gap by preparation matching would argue against it. Absence of pig DNA binding or editing when the human controls work would separately contradict preservation under those conditions.

#### controls_and_feasibility

Use independent preparations, matched expression and tags, verified mature termini, equal intact soluble protein, and measurements of folding, glycans, zinc occupancy and oligomerization. Confirm inosine directly rather than relying only on a coupled readout. DNA assays need protein-free and mock-purification controls, contaminant assessment, an orthogonal binding readout, and separate measures of editing and cleavage. Recombinant production, chromatography and mass-spectrometry access are reported in CTX-08, CTX-09 and CTX-10; assay development and core availability remain unspecified.

#### next_decision

Reciprocal effects with unchanged protein quality would prioritize these sites for mechanistic work. One-directional effects would prompt testing of sequence-context dependence rather than claiming sufficiency. Null effects would redirect effort toward maturation or assembly. Preserved pig DNA activity would justify cellular follow-up, not an immediate disease-mechanism claim.

#### added_value_from_computation

SEQ-04 and SEQ-06 narrow a broad species comparison to an aligned reciprocal-mutant experiment; SEQ-07 prevents overstating direct-contact evidence. The DNA comparison originates from CTX-04. SURF-01 and SURF-03 suggest DNA binding need not be quantitatively identical between species, but their calculated potentials do not predict measured binding or editing. Reciprocal mutagenesis and kinetic interpretation use general biochemical reasoning.

#### confidence

moderate

### hypotheses[2]

#### title

2. Loss of the human N185 glycosylation sequon changes maturation or the fraction of competent enzyme

#### question_and_explanation

Does human N185/pig T182 contribute through glycosylation, secretion or stability rather than an intrinsic defect in catalytic chemistry? Human NFT maps to pig TFT, eliminating this canonical sequon (SEQ-05). From general protein-biochemistry knowledge, such a difference can influence maturation or stability, but glycan occupancy and its consequences have not been measured here. Pig ADA2 could still be secreted and retain a competent catalytic core.

#### supporting_evidence_ids

- CTX-01
- CTX-03
- SEQ-04
- SEQ-05

#### conflicting_evidence_ids

_(none)_

#### evidence_notes

SEQ-05 provides a specific sequence difference consistent with the annotations in CTX-03, not evidence that a glycan caused the activity difference. The recombinant glycoforms and processing states are unknown. No supplied observation directly contradicts this hypothesis.

#### alternative_explanation

The amino-acid substitution itself, rather than its glycan, could affect the protein. Alternatively, unmatched expression systems, tags, purification, protein quantification, zinc loading or assay conditions could generate the entire difference independently of this site.

#### proposed_test

Express matched wild types and reciprocal human N185T/pig T182N variants in the same secretion-capable system. Measure site-specific glycan occupancy, mature processing, secreted yield, stability, dimer abundance and free-adenosine kinetics. Compare activity per intact soluble protein and, where measurable, per folded dimer. Use a complementary glycan-removal comparison only with controls demonstrating that treatment itself has not damaged the proteins.

#### predicted_outcome_if_true

Gain of verified occupancy in pig T182N improves maturation, stability or recovered activity, while human N185T produces a reciprocal deficit. If the principal effect is competent-enzyme abundance, the activity difference should shrink after normalization to comparable folded dimers. A persistent activity effect could instead indicate glycan-dependent conformational tuning.

#### falsifying_outcome

No change in maturation, stability or activity despite confirmed alteration of glycan occupancy would weaken the site-specific hypothesis. Mutation effects when the human site is unoccupied would argue for an amino-acid effect rather than glycosylation. Equivalent competent preparations with a persistent activity gap would contradict an abundance-only explanation.

#### controls_and_feasibility

Verify construct sequence, tags, signal-peptide processing and glycan occupancy rather than assuming them from annotations. Include matched wild types, independent preparations, mock-treated controls for glycan removal, folding and aggregation checks, and identical activity conditions. Protein expression and proteomic capabilities are reported in CTX-08 through CTX-10; specific glycopeptide coverage and scheduling are not provided.

#### next_decision

If occupancy tracks reciprocal functional effects, standardize glycoforms before interpreting other mutations. If only secreted yield changes, distinguish production efficiency from catalytic activity per competent enzyme. If occupancy changes without functional effects, deprioritize this sequon. If matched wild types erase the gap, investigate preparation history before further mechanistic mutagenesis.

#### added_value_from_computation

SEQ-05 converts the background glycosylation difference into an exact aligned reciprocal experiment. SEQ-07 does not support a direct catalytic-contact explanation for this site. The proposed effects on secretion and stability are general scientific reasoning, not supplied measurements.

#### confidence

moderate

### hypotheses[3]

#### title

3. Dimer assembly or arrangement reduces free-adenosine activity while leaving other interactions intact

#### question_and_explanation

Could pig ADA2 assemble differently enough to affect catalysis without losing its overall fold? Human ADA2 is a measured homodimer (CTX-02). Pig models predict a similar monomer fold but a modestly different relative chain arrangement (STRUCT-03 and STRUCT-04). Coupling between assembly and catalysis is a general biochemical possibility, not an established ADA2 mechanism. DNA binding could remain intact even if catalytic coupling differs.

#### supporting_evidence_ids

- CTX-02
- STRUCT-03
- STRUCT-04

#### conflicting_evidence_ids

- STRUCT-02

#### evidence_notes

STRUCT-02 predicts confident dimers in both species, which constrains a simple claim that pig ADA2 cannot dimerize but does not measure solution assembly. The predicted arrangement difference is modest and relies on draft correspondence. STRUCT-08 identifies local differences but does not establish proximity to the interface or active site.

#### alternative_explanation

The predicted arrangement could be a modeling artifact or a functionally neutral species difference. Aggregation, processing, glycosylation, folding or assay concentration could instead alter the apparent oligomer distribution and activity. Local substrate-handling substitutions could explain catalysis independently of assembly.

#### proposed_test

First measure solution oligomerization over a protein-concentration range and measure activity under corresponding conditions. If both proteins are stable dimers, test the predicted arrangement using multiple intersubunit proximity constraints, for example cross-linking mass spectrometry. Only after mapping validated interface differences should reciprocal interface perturbations be selected. Test whether perturbations change assembly or proximity constraints together with activity; measure DNA binding separately to test preservation.

#### predicted_outcome_if_true

A species-dependent assembly state or reproducible intersubunit arrangement correlates with activity. A perturbation that shifts pig assembly toward the human state increases activity, with reciprocal effects in human protein, without disrupting the monomer fold. Pig DNA binding may persist even when free-adenosine activity is reduced.

#### falsifying_outcome

Equivalent oligomerization across concentrations would weaken the assembly-equilibrium version but not exclude different dimer arrangements. Failure to validate predicted proximity differences would weaken the arrangement version. Experimentally changing assembly or arrangement without changing activity would argue against causal coupling. An activity gap that disappears solely after preparation matching would also weaken this explanation.

#### controls_and_feasibility

Control concentration, tags, glycosylation, zinc loading, aggregation and folding; ensure oligomerization measurements represent activity-assay conditions. Include human dimer controls, independent preparations and untreated controls for cross-linking. Chromatography and mass-spectrometry access are documented in CTX-09 and CTX-10, but specialized oligomer-mass measurements and structural constraints require feasibility assessment. Do not select interface mutations solely from displacement scores.

#### next_decision

A measured assembly difference warrants a causal perturbation test; a structural difference alone is insufficient. If solution assembly is equivalent, pursue arrangement measurements only after higher-priority kinetic and maturation tests. Null structural and perturbation results would deprioritize this mechanism. Preserved DNA binding would motivate an independent editing assay, not imply editing or TLR9 regulation.

#### added_value_from_computation

STRUCT-03 and STRUCT-04 motivate measuring assembly rather than assuming that both recombinant preparations are equivalent dimers. STRUCT-02 argues against starting with gross dimer failure. SEQ-02 and SEQ-08 require correspondence review before structural mutation design. The evidence is insufficient to name a causal interface residue; this is lower priority than the two sequence-defined tests.

#### confidence

low

## overall_note

First verify the actual minipig and recombinant sequences and reproduce the reported activity difference with matched preparations: CTX-01 lacks effect size and assay details, and CTX-06 does not establish construct identity. The literature observations remain drafts requiring verification. Prioritize the binding-interval and glycosylation tests; stage assembly work behind them. Pig DNA binding, DNA editing, secretion and cellular effects must be measured independently. CTX-04 and CTX-07 motivate these questions but do not establish preserved pig functions. Surface calculations omit glycans and zinc and cover one pH (SURF-07); SURF-05 is explicitly an active-site preparation artifact, not mechanistic evidence. No supplied calculation establishes activity, binding specificity or a connection to disease.

## context_provided_to_model

- condition: A4
- prompt version: v1.0
- background / literature records (shared by all conditions): CTX-01 to CTX-11 (11 records)
- sequence evidence: SEQ-01 to SEQ-08 (8 records)
- surface evidence: SURF-01 to SURF-07 (7 records)
- structure evidence: STRUCT-01 to STRUCT-08 (8 records)
- full input hash (sha256, first 12): 2a5582c6ad16
- shared context hash (sha256, first 12): 2a75a6c9f881
- evidence hash (sha256, first 12): 525d0ab9593b

The exact text sent to the model (also saved as `input.txt`):

<details><summary>system prompt</summary>

~~~~~~text
You are helping a research team decide which laboratory experiments are most worth doing next. You will be given a biological question, background information with labelled literature observations (IDs starting CTX), and possibly additional computational evidence records (IDs starting SEQ, SURF or STRUCT).

Rules:
1. Use only the information provided in this conversation. Do not browse, retrieve, or claim access to other sources. You may use general scientific knowledge to reason, but you must say when an idea comes from general knowledge rather than from a provided record.
2. When you rely on a provided observation, cite its ID exactly as written (for example CTX-02 or STRUCT-05). Never invent an ID, a number, a residue, or a measurement. If a value is not provided, say it is not provided.
3. Keep observations and interpretations separate. A prediction or a computed score is not a measured biological result. Computational confidence scores are not measurements of activity or binding.
4. Always consider alternative explanations, including differences in protein preparation, folding, processing, glycosylation, protein amount, and assay conditions, in addition to sequence or structural explanations.
5. Each proposed experiment must be able to distinguish the hypothesis from a plausible alternative and must state what result would weaken or contradict the hypothesis. Name controls. Do not give detailed assay protocols; the experimental team will choose these.
6. If the evidence is too weak to support a specific hypothesis, say so and propose fewer hypotheses. Proposing fewer than the maximum is acceptable.
7. Be concise. Do not pad answers.

Return your answer only in the JSON format requested.
~~~~~~

</details>

<details><summary>user message (task, background information and evidence)</summary>

~~~~~~text
Below is the shared background information, followed by any computational evidence available for this task.

=== BACKGROUND INFORMATION ===
Question
Which differences between human and pig ADA2 could explain the reported difference in their activity on free adenosine, and what other functions might be preserved in pig ADA2? We want hypotheses that lead to experiments that distinguish between explanations.

Plain-language definitions
- Protein: a chain of amino acids that folds into a 3D shape. A residue is one amino acid at a position in the chain. A substitution replaces one residue with another.
- Orthologs: corresponding proteins in different species. Human and pig ADA2 are orthologs. Positions must be aligned before they are compared, because insertions and deletions shift the numbering.
- Enzyme and substrate: an enzyme speeds up a chemical reaction; the substrate is the molecule it acts on. The active site is where the chemistry occurs.
- Dimer: two copies of the protein assembled together. The interface is where they meet.
- Signal peptide: a leading segment that routes a protein for secretion and is normally removed.
- Glycans: sugar chains attached to a protein after it is made. They are not specified by the amino acid sequence alone.
- Binding, editing, and cutting DNA are different events and need different measurements. Binding to a negatively charged molecule such as DNA could be helped by a positively charged protein surface, but charge alone does not establish specific binding or function.

Literature observations (draft; each needs verification)
CTX-01. Recombinant pig ADA2 is reported to have much lower activity on adenosine than human ADA2. Source: Tarrant and colleagues, Development of a Yucatan Mini-Pig Model for Deficiency of Adenosine Deaminase 2, 2026 conference abstract (DOI 10.70962/cis2026abstract.48). The abstract gives the direction of the difference but not the effect size, assay conditions, or raw data.
CTX-02. ADA2 (adenosine deaminase 2) converts adenosine to inosine. A zinc ion participates in the catalytic machinery. Human ADA2 forms a homodimer. Sources: UniProt Q9NZK5; Zavialov and colleagues, J Biol Chem 2010 (structures PDB 3LGD, and 3LGG with the transition-state analogue coformycin).
CTX-03. ADA2 is secreted. UniProt annotates a signal peptide at human positions 1-29 and pig positions 1-24. UniProt annotates four N-linked glycosylation sites in human ADA2 (N127, N174, N185, N378) and three in pig ADA2 (N122, N171, N375). Whether a given recombinant protein carries the signal peptide or these glycans depends on how it was prepared. Source: UniProt Q9NZK5 and P58780.
CTX-04. A 2024 study reported ADA2 interactions with DNA, conversion of deoxyadenosine to deoxyinosine within DNA, and effects involving lysosomes and the DNA-sensing receptor TLR9. This does not establish that every ADA2-DNA interaction occurs outside cells or explains the disease. Source: Greiner-Tollersrud and colleagues, Cell Reports 2024 (DOI 10.1016/j.celrep.2024.114899).
CTX-05. Deficiency of ADA2 (DADA2), caused by disease-causing changes in both copies of the ADA2 gene, can involve inflammation, blood vessel problems, abnormal blood-cell production, and immune problems. How ADA2's molecular activities relate to these symptoms is still being investigated.
CTX-06. Both human and pig reference sequences are UniProt reviewed entries (human Q9NZK5, 511 amino acids; pig P58780, 510 amino acids). The pig sequence is not confirmed to match the collaborators' Yucatan mini-pig or their recombinant construct. A human experimental structure exists (3LGD); no experimental pig structure was identified in the supplied materials.
CTX-07. The collaborating laboratory (at Duke) studies inherited disorders of purine metabolism and, in particular, deficiency of ADA2 (DADA2) in human patients: its genetics, diagnosis, and how it causes immune deficiency, auto-inflammatory, or autoimmune disease. With an industry collaborator it has made a minipig model of ADA2 deficiency and is characterizing the inflammatory disease that loss of ADA2 causes in these pigs, which resembles DADA2 in humans. The longer-term aim of the collaboration is to understand the fundamental biological function of ADA2, which may lead to an understanding of how the disease arises and possibly to specific therapy. Source: the laboratory's written reply to the team's request for its tools and methods.
CTX-08. Laboratory capabilities reported by the laboratory. People: six PhD scientists and a couple of skilled technicians, with broad expertise in biochemistry, enzymology, genetics, immunology, and cell biology. One member specializes in developing DNA and RNA aptamers and has developed an aptamer specific for ADA2, which is being used to study where ADA2 is located in living monocytes and macrophages. Two further members are expected to join in January: one with expertise in protein expression, purification, and structure analysis by NMR and other techniques, and one with extensive expertise in mass spectrometry for metabolomic and proteomic studies; these two are expected to test hypotheses about ADA2's function and molecular partners. Equipment: the laboratory states that it has, or has access to, the equipment needed to over-express, purify, and characterize recombinant human and pig ADA2 and otherwise pursue this research. Source: the same written reply. The reply does not list specific instruments; see CTX-09 to CTX-11 for the written equipment and facilities descriptions. Neither source gives limits on what the laboratory cannot do.
CTX-09. In-house equipment, as listed in the laboratories' equipment description (from a grant proposal; the description says the laboratories hold all major and minor equipment needed for the studies in that proposal, together with the Duke core facilities). Listed: PCR machines, digital PCR, qRT-PCR, thermocycler, UV transilluminator with gel imaging, 3 spectrophotometers, DNA and protein electrophoresis equipment, 2 tissue-culture incubators, biosafety cabinets, HPLC and FPLC, 4 refrigerators, 5 ultra-low (-80 C) freezers, 3 -20 C freezers, 2 liquid nitrogen freezers, tabletop centrifuges, pH meters, and microscopes including a high-resolution Keyence BZ-X series fluorescence microscope. Shared rooms: cold room, darkroom, autoclave, dishwasher. Together with CTX-08, the laboratory can over-express, purify, and characterize recombinant human and pig ADA2. Source: Tarrant and Hershfield laboratories, Equipment (grant proposal section).
CTX-10. Duke core facilities available to the laboratories, as described in the facilities section of the same proposal. Flow cytometry and cell sorting (several analyzers and sorters, up to 12 fluorochromes at once, P2 biohazard containment for sorting). Animal pathology (macroscopic pathology, histopathology, clinical pathology). Genomics and computational biology (sequencing and genomic technologies, bioinformatics). Light microscopy (21 microscopes including 9 confocal, 1 TIRF, 1 multiphoton with fluorescence lifetime, 1 laser capture microdissection; 6 image-analysis workstations). Molecular genomics (10x Genomics single-cell RNA and ATAC sequencing, Visium and Xenium spatial assays, DNA methylation and SNP arrays, Taqman genotyping). Metabolomics and proteomics: 13 mass spectrometers (Waters, Agilent, Sciex, Thermo Fisher) including 4 triple-quadrupole instruments and a GC/MS, with targeted panels of more than 300 metabolites in seven classes (acylcarnitines, amino acids and biogenic amines, acyl CoAs, organic acids, ceramides, sphingomyelins, and 36 nucleotides and purine/pyrimidine pathway intermediates) plus untargeted GC/MS. Electron microscopy (sample preparation, imaging, and immuno-EM). These are shared core services, so access, cost, and turnaround are not stated. Source: Tarrant and Hershfield laboratories, Facilities and Other Resources (grant proposal section).
CTX-11. Facilities, clinical testing, and animals, from the same facilities section. The laboratories occupy about 1,700 sq ft in the Sands Research Building at Duke, sharing space with immunology and biochemistry. The principal investigator directs the CLIA/CAP-certified Purine Metabolic and Immunodeficiency laboratory that performs ADA1 and ADA2 testing. The ADA2-deficient swine colony is not currently housed at Duke: the pigs are bred and housed at the collaborating vendor, and weaned minipigs are planned to be transferred to Duke's accredited animal resources facility (DLAR), which has surgical suites and MRI, CT, X-ray, ultrasound, optical, histological, and pathological imaging. Planned animal work is challenge studies with a baculovirus (AcMNPV) pseudotyped with VSV-G and other TLR agonists, for up to three months before endpoints, with procedures such as bone marrow biopsy and catheter placement. Source: Tarrant and Hershfield laboratories, Facilities and Other Resources (grant proposal section).

Known unknowns
- The exact human and pig recombinant constructs (signal peptide, tags, linkers), expression system, purification, and glycosylation state.
- Assay conditions: substrate, concentrations, pH and buffer, temperature, incubation time.
- Whether pig ADA2 is secreted and dimerizes in the lab's preparations.
- Assay-specific details of what the laboratory will run (instrument settings, scheduling, and cost and turnaround of core services).

Alternative explanations to consider
- Different chemistry: sequence changes might alter how the active site handles free adenosine while other activities stay similar.
- Different interactions: the proteins might differ in how they bind DNA or another partner, or in how the two copies assemble.
- Different preparation or conditions: protein amount, folding, processing, attached sugars, or assay conditions could contribute to the reported difference.

=== COMPUTATIONAL EVIDENCE ===
# Sequence evidence package — SEQ v1.0 — 18 November 2026

Owner: Canyang Xu. Numerical analysis executed in Google Colab on 9 November 2026. Integration audit prepared on 18 November. This is a computationally checked package pending team review. All coordinates are full-length UniProt unless explicitly labeled otherwise. No ESM-2 scores are used.

## SEQ-01 — Full precursor sequences

observation: 516 columns contain 356 matches, 149 substitutions and 11 gap columns; 505 columns pair residues.
value_and_units: 68.99% identity including gaps; 70.50% over paired residues
evidence_type: sequence calculation / database annotation
method: Full-length global alignment; Biopython 1.86; BLOSUM62; gap open -10, extend -0.5 including ends; frozen inputs
input_run_files: evidence/inputs/alignment.fasta; evidence/tables/all_differences.csv
uncertainty: Statistics depend on alignment definition. Eleven gap columns are not eleven insertion/deletion events.
limitations: Reference sequences are not confirmed laboratory constructs. No activity, binding or clinical effect was measured.
interpretation_boundary: Sequence identity does not measure functional equivalence.
verification_status: Computational QC passed; team scientific review pending

## SEQ-02 — Human 151–156 and 509–510

observation: Nine baseline optima and sensitivity analyses identify non-unique correspondence at these positions. Tested gap settings (-8,-0.5),(-12,-0.5),(-10,-1) yield 9,9,42 optima.
value_and_units: 8 uncertain human positions
evidence_type: sequence calculation / database annotation
method: Full-length global alignment; Biopython 1.86; BLOSUM62; gap open -10, extend -0.5 including ends; frozen inputs
input_run_files: evidence/tables/alignment_sensitivity.csv; evidence/tables/Human_Pig_Residue_Correspondence.csv
uncertainty: The representative alignment is one optimum. Stability applies only to tested settings.
limitations: Reference sequences are not confirmed laboratory constructs. No activity, binding or clinical effect was measured.
interpretation_boundary: Large structural deviations in these regions cannot be attributed solely to biology; do not force one-to-one mapping.
verification_status: Computational QC passed; team scientific review pending

## SEQ-03 — All 149 substitutions

observation: 61 coarse chemical-class changes; 10 acidic/basic reversals; 39 hydrophobic-category changes; 3 proline and 10 glycine changes; 49 negative BLOSUM62 scores.
value_and_units: Counts overlap
evidence_type: sequence calculation / database annotation
method: Full-length global alignment; Biopython 1.86; BLOSUM62; gap open -10, extend -0.5 including ends; frozen inputs
input_run_files: evidence/tables/all_149_substitutions_annotated.csv
uncertainty: D/E acidic, K/R basic, H separate, others neutral; hydrophobic set AVILMFWY.
limitations: Reference sequences are not confirmed laboratory constructs. No activity, binding or clinical effect was measured.
interpretation_boundary: Flags prioritize inspection; they are not electrostatic potentials, pH-dependent charges or pathogenicity predictions.
verification_status: Computational QC passed; team scientific review pending

## SEQ-04 — Human catalytic, zinc-binding, substrate and disulfide annotations

observation: E359/H384 and H112/H114/H356/D441 are identical in pig. Four individual substrate-binding sites 115/293/326/442 and disulfide endpoints C137/C159 are also identical.
value_and_units: 2/2 catalytic; 4/4 zinc; 4/4 individual binding; 2/2 disulfide endpoints conserved
evidence_type: sequence calculation / database annotation
method: Full-length global alignment; Biopython 1.86; BLOSUM62; gap open -10, extend -0.5 including ends; frozen inputs
input_run_files: evidence/tables/functional_site_summary.csv; evidence/tables/human_feature_provenance.csv
uncertainty: Human annotations have heterogeneous evidence codes. Conservation does not establish pig activity; interval interiors are not disulfide endpoints.
limitations: Reference sequences are not confirmed laboratory constructs. No activity, binding or clinical effect was measured.
interpretation_boundary: Conserved core residues constrain simple substitution explanations but do not exclude differences in dynamics, assembly, processing or assay conditions.
verification_status: Computational QC passed; team scientific review pending

## SEQ-05 — Human N185 / pig T182; other human glycosylation positions

observation: Human NFT at 185 maps to pig TFT at 182, removing the canonical N-linked sequon at that position. The N at human sites 127,174,378 is retained at mapped pig positions.
value_and_units: 1 of 4 annotated human glycosylation residues substituted
evidence_type: sequence calculation / database annotation
method: Full-length global alignment; Biopython 1.86; BLOSUM62; gap open -10, extend -0.5 including ends; frozen inputs
input_run_files: evidence/tables/glycosylation_motif_comparison.csv; evidence/tables/candidate_sites.csv
uncertainty: No pig glycan occupancy, recombinant glycoform, secretion or stability measurement.
limitations: Reference sequences are not confirmed laboratory constructs. No activity, binding or clinical effect was measured.
interpretation_boundary: Supports a local modification question, not a claim that pig ADA2 is unglycosylated or that this explains lower activity.
verification_status: Computational QC passed; team scientific review pending

## SEQ-06 — Human substrate-binding interval 204–211

observation: Six residues are identical; S205 maps to pig K202 and E208 to pig K205. These are neutral-to-basic and acidic-to-basic category changes.
value_and_units: 2 substitutions / 8 interval residues
evidence_type: sequence calculation / database annotation
method: Full-length global alignment; Biopython 1.86; BLOSUM62; gap open -10, extend -0.5 including ends; frozen inputs
input_run_files: evidence/tables/feature_residue_correspondence.csv; evidence/tables/candidate_sites.csv
uncertainty: An interval annotation does not establish a direct ligand contact for either side chain.
limitations: Reference sequences are not confirmed laboratory constructs. No activity, binding or clinical effect was measured.
interpretation_boundary: Supports a local environment/substrate-handling question, not a measured affinity or catalytic change.
verification_status: Computational QC passed; team scientific review pending

## SEQ-07 — Exploratory shortlist and human experimental geometry

observation: Stable substitutions satisfying either a changed human glycosylation site or a chemical-class change in the binding interval yield exactly N185/T182, S205/K202, E208/K205. Minimum heavy-atom distances to nearest same-chain catalytic/zinc anchor across 3LGD/3LGG A/B are 15.4–15.6,11.8–11.9,8.8–10.4 Å respectively.
value_and_units: 3 candidates; none within 5 Å of the defined anchors
evidence_type: sequence calculation / database annotation
method: Full-length global alignment; Biopython 1.86; BLOSUM62; gap open -10, extend -0.5 including ends; frozen inputs
input_run_files: evidence/tables/candidate_evidence_cards.csv; evidence/tables/catalytic_neighborhood_distances_all_chains.csv
uncertainty: Exploratory selection, not preregistered or a ranking. Human experimental geometry only; not ligand distance. Backbone and side-chain atoms included.
limitations: Reference sequences are not confirmed laboratory constructs. No activity, binding or clinical effect was measured.
interpretation_boundary: These are annotation-led questions, not close-contact mutations. No pig structure prediction or experimental validation is supplied by this track.
verification_status: Computational QC passed; team scientific review pending

## SEQ-08 — Cross-track numbering and structural priority regions

observation: Human 281 maps to pig 278 and human 347 to pig 344. The nearby differences V277/A274, E278/K275, E282/G279, K346/S343 and D347/R344 are stable in the checked alignment. Human 151–156 mapping remains uncertain; human 157–160 must be checked individually rather than labeling the entire window ambiguous.
value_and_units: UniProt precursor coordinates are the cross-track join key
evidence_type: sequence calculation / database annotation
method: Full-length global alignment; Biopython 1.86; BLOSUM62; gap open -10, extend -0.5 including ends; frozen inputs
input_run_files: integration/team_priority_residues.csv; integration/draft_mapping_discrepancies.csv; evidence/tables/Sequence_to_Structure_Residue_Mapping.csv
uncertainty: Mature AF3 model positions require species-specific offsets (+29 human, +24 pig), verified against model residue identities. Experimental PDB author numbering is a separate mapping.
limitations: Reference sequences are not confirmed laboratory constructs. No activity, binding or clinical effect was measured.
interpretation_boundary: Local sequence support does not confirm the magnitude or functional meaning of AlphaFold displacement; draft-map-dependent structural calculations require sensitivity review.
verification_status: Computational QC passed; team scientific review pending

# Surface evidence package (electrostatic surface potential calculations)

Method summary: The AlphaFold 3 top-ranked human (UniProt Q9NZK5, residues 30-511) and pig (P58780, residues 25-510) ADA2 dimer models (seed 101, templates on) were prepared with PDB2PQR at pH 7.4 and the electrostatic potential was calculated with APBS at ionic strengths of 0 M and 0.15 M. Per-residue surface potential (kT/e; positive means a more positive surface) was sampled 3 A outward from each atom, keeping only points at least 2.5 A from every atom, and averaged over chains A and B. Residues use UniProt numbering. Human and pig residues were paired with the human-pig residue correspondence from the sequence track.

Depends on: the AlphaFold 3 models from the structure track; the human-pig residue correspondence (draft). These are calculations, not measurements of DNA binding, glycosaminoglycan binding, specificity or activity. Zinc ions and glycans were not included in the calculation.


## SURF-01  (human vs pig; calculation)
Residues: UniProt Human 30–511; pig 25–510 (all surface-sampled residues)
Observation: At 0.15 M, the human dimer has more strongly positive surface residues than the pig dimer. Human: 223 surface residues, mean +0.36 kT/e, 16 above +3 kT/e, 8 below −3 kT/e. Pig: 232 surface residues, mean +0.12 kT/e, 6 above +3 kT/e, 7 below −3 kT/e.
Value: Mean +0.36 vs +0.12 kT/e; residues > +3 kT/e: 16 vs 6
Method: PDB2PQR (pH 7.4; AMBER-type naming in .pqr) + APBS; per-residue surface potential sampled 3 Å outward from each atom, kept only if ≥2.5 Å from every atom; nearest grid point; averaged over chains A and B; surface_findings.py v2
Uncertainty: Counts depend on the +3 kT/e cut-off and on the surface-sampling rule; chain A and B values agree closely for the residues checked.
Limitations: pH 7.4 only; no zinc (removed by PDB2PQR) or glycans; approximate surface sampling.
Interpretation (not an observation): Positive potential is a possible interaction clue only; it does not measure DNA/GAG binding, specificity or activity.

## SURF-02  (human vs pig; calculation)
Residues: UniProt Human 30–50; pig 25–45
Observation: At 0.15 M, surface residues in this segment average +2.30 kT/e in human (17 residues) and +0.56 kT/e in pig (16 residues). Both species have 5 Lys/Arg here. Largest aligned differences: human Met44 +5.40 vs pig Met39 +0.69 kT/e; human Arg49 +2.24 vs pig Gln44 −0.57 kT/e (R→Q substitution).
Value: Region mean +2.30 vs +0.56 kT/e
Method: PDB2PQR (pH 7.4; AMBER-type naming in .pqr) + APBS; per-residue surface potential sampled 3 Å outward from each atom, kept only if ≥2.5 Å from every atom; nearest grid point; averaged over chains A and B; surface_findings.py v2
Uncertainty: Chain A/B: human Met44 +5.32/+5.47; pig Met39 +0.67/+0.71. Residues sampled at 5–18 points.
Limitations: Difference is not explained by Lys/Arg count alone (5 vs 5); cause not determined. Alignment stable for all positions.
Interpretation (not an observation): Positive potential is a possible interaction clue only; it does not measure DNA/GAG binding, specificity or activity.

## SURF-03  (human vs pig; calculation)
Residues: UniProt Human 389–400; pig 386–397
Observation: This is the most positive human surface region found. At 0.15 M, human surface residues here average +6.83 kT/e (5 residues) vs +0.45 kT/e in pig (5 residues). Human Arg395 is +11.19 kT/e; the aligned pig residue Trp392 is −0.57 kT/e, the largest human–pig difference among the 199 aligned positions sampled in both species (11.76 kT/e). Human His391 is +15.02 kT/e. Sequence differences in this segment: R395W, T396A, Y397D, S398A, K400R (human→pig).
Value: Region mean +6.83 vs +0.45 kT/e; Arg395 vs Trp392: +11.19 vs −0.57 kT/e
Method: PDB2PQR (pH 7.4; AMBER-type naming in .pqr) + APBS; per-residue surface potential sampled 3 Å outward from each atom, kept only if ≥2.5 Å from every atom; nearest grid point; averaged over chains A and B; surface_findings.py v2
Uncertainty: Few sample points (Arg395: 1–2 per chain; His391: 2 per chain). Chain A/B: Arg395 +10.33/+12.05; His391 +15.39/+14.64.
Limitations: His391 was assigned as positively charged (HIP) by PDB2PQR at pH 7.4; its value depends on that protonation choice. Pig His388 was not surface-sampled, so His391 has no pig comparison. Region chosen after inspecting the data (exploratory).
Interpretation (not an observation): Positive potential is a possible interaction clue only; it does not measure DNA/GAG binding, specificity or activity.

## SURF-04  (human vs pig; calculation)
Residues: UniProt Human 460–500; pig 457–497
Observation: At 0.15 M, surface residues average +0.71 kT/e in human (19 residues) and −0.33 kT/e in pig (21 residues). Three human Lys positions are non-positive residues in pig: K466T (human +5.62 vs pig +0.94 kT/e), K498E (+0.58 vs −3.47 kT/e), K499E (+1.03 vs −1.62 kT/e). Lys/Arg count in segment: human 8, pig 6; Asp/Glu: human 4, pig 6.
Value: Region mean +0.71 vs −0.33 kT/e
Method: PDB2PQR (pH 7.4; AMBER-type naming in .pqr) + APBS; per-residue surface potential sampled 3 Å outward from each atom, kept only if ≥2.5 Å from every atom; nearest grid point; averaged over chains A and B; surface_findings.py v2
Uncertainty: Chain A/B: human Lys466 +5.58/+5.67; pig Thr463 +0.72/+1.17; pig Glu495 −3.44/−3.50.
Limitations: Region boundaries chosen after inspecting the data (exploratory). Effect size per region is small compared with SURF-03.
Interpretation (not an observation): Positive potential is a possible interaction clue only; it does not measure DNA/GAG binding, specificity or activity.

## SURF-05  (human and pig; calculation)
Residues: UniProt Human His112, His114, His356, Asp441; pig His107, His109, His353, Asp438
Observation: Null result for species comparison: the only sampled ligand position is strongly negative in both species and similar (human His114 −20.34 kT/e; pig His109 −19.73 kT/e at 0.15 M). The other three ligand positions were not surface-sampled in either species.
Value: −20.34 vs −19.73 kT/e
Method: PDB2PQR (pH 7.4; AMBER-type naming in .pqr) + APBS; per-residue surface potential sampled 3 Å outward from each atom, kept only if ≥2.5 Å from every atom; nearest grid point; averaged over chains A and B; surface_findings.py v2
Uncertainty: Single sample point per chain; pig chain A/B −17.94/−21.51.
Limitations: The AlphaFold 3 input models contain one Zn2+ per chain, but PDB2PQR removed the zinc ions (no HETATM records in the .pqr). The active-site potential therefore lacks the metal's positive charge and is expected to be artificially negative. Treat as a preparation artifact, not a biological feature.
Interpretation (not an observation): No species difference observed; not evidence for or against any mechanism.

## SURF-06  (human and pig; calculation)
Residues: UniProt All surface residues; regions R1–R3
Observation: Changing ionic strength from 0 M to 0.15 M lowers potentials (median change human −1.69, pig −1.50 kT/e) but preserves the residue ranking (Spearman correlation 0.95 human, 0.97 pig). The human-more-positive direction holds at 0 M in all three regions: R1 +6.34 vs +2.48, R2 +11.91 vs +2.77, R3 +3.32 vs +1.03 kT/e.
Value: Spearman 0.95 / 0.97; median shift −1.69 / −1.50 kT/e
Method: PDB2PQR (pH 7.4; AMBER-type naming in .pqr) + APBS; per-residue surface potential sampled 3 Å outward from each atom, kept only if ≥2.5 Å from every atom; nearest grid point; averaged over chains A and B; surface_findings.py v2
Uncertainty: Only two ionic strengths tested.
Limitations: 0 M is unphysiological and used only as a robustness check.
Interpretation (not an observation): Robustness check, not a new biological observation.

## SURF-07  (human and pig; method note)
Residues: All
Observation: Calculations used pH 7.4 only, ionic strength 0 and 0.15 M, dimer models (chains A and B) with zinc removed during PDB2PQR preparation and no glycans. Structure files were renumbered to UniProt numbering with renumber_pqr.py (human +29, pig +24; coordinates unchanged, so the APBS maps still apply); the conversion matched every sampled residue (441/441 human, 460/460 pig). Only 199 aligned positions were surface-sampled in both species. Positions 151–156 and 509–510 (human) have uncertain alignment and were excluded from regional comparisons. Source structures: AlphaFold 3 top-ranked models (seed 101, templates on) from structure_prediction/shared_models/: HUM_ADA2_mature30-511_dimer_Zn_s101_model0.cif and PIG_ADA2_mature25-510_dimer_Zn_s101_model0.cif.
Method: PDB2PQR (pH 7.4; AMBER-type naming in .pqr) + APBS; per-residue surface potential sampled 3 Å outward from each atom, kept only if ≥2.5 Å from every atom; nearest grid point; averaged over chains A and B; surface_findings.py v2
Uncertainty: Surface sampling is approximate (nearest grid point, single outward direction); residues sampled at 1 point are less reliable.
Limitations: Second pH not tested. Zinc present in the source models was removed by PDB2PQR; a rerun with zinc kept would remove this limitation.

# Structure evidence package (AlphaFold 3 predictions)

Method summary: Human (UniProt Q9NZK5, residues 30-511) and pig (P58780, residues 25-510) ADA2, each with its UniProt-annotated signal peptide removed, were modelled as homodimers (two copies plus one Zn2+ per chain; no glycans, no DNA) on AlphaFold Server (AlphaFold 3). Twelve jobs were run: three seeds per species with zinc and templates, one no-zinc job per species, and two no-template jobs per species; each job returns five models. Predictions were compared with the human crystal structure 3LGD (chains A and B, UniProt 29-510) by superposing C-alpha atoms on residues matched by sequence position. Pig positions were mapped to human positions using a draft pairwise alignment. pLDDT is AlphaFold's per-residue local confidence (0-100); PAE is its expected position error (A); ipTM and pTM (0-1) describe confidence in the chain interface and overall fold.

Depends on: UniProt reference sequences; the draft human-pig position map; the human crystal structure 3LGD. These are predictions, not measurements of activity or binding.


## STRUCT-01  (human; prediction compared with an experimental structure)
Residues: UniProt Q9NZK5 residues 30-511 vs 3LGD residues 4-484 (UniProt 30-510)
Observation: The AlphaFold 3 human ADA2 dimer (2 chains + 2 Zn2+) overlays the human crystal structure 3LGD with C-alpha RMSD 0.43-0.46 A over 962 matched residues (both chains), across 6 jobs. Single-chain RMSD 0.40-0.45 A. Zn2+ to ligand side-chain N/O distances (His112, His114, His356, Asp441) are all within 2.16-2.29 A (the largest ligand distance in each job, across jobs with zinc; 3LGD: 2.15-2.56 A).
Method: Kabsch superposition of C-alpha atoms on residues matched by sequence position; zinc distances to side-chain N/O atoms
Uncertainty: Spread across jobs is 0.03 A. Includes seeds, with and without templates, with and without zinc.
Limitations: Agreement with one crystal structure (3LGD, without bound ligand) shows the prediction is plausible; it does not show activity. 3LGD may be in AlphaFold's training data.
Interpretation (not an observation): The method reproduces the known human dimer and zinc site, so its human-pig comparisons are not obviously unreliable.

## STRUCT-02  (human and pig; prediction)
Residues: whole dimer
Observation: AlphaFold 3 confidence for the top model of each job: human ipTM 0.89-0.93, pTM 0.93-0.95, mean pLDDT 92.8-93.6; pig ipTM 0.91-0.93, pTM 0.94-0.95, mean pLDDT 93.4-93.9. No steric clashes in any model. Mean between-chain PAE: human 5.2-6.5 A, pig 5.6-6.1 A. Zinc raised human ipTM (no zinc 0.89 vs with zinc 0.92-0.93); for pig the difference was small (no zinc 0.92 vs with zinc 0.91-0.93).
Method: AlphaFold Server (AlphaFold 3) summary and full confidence files, top-ranked model per job
Uncertainty: Confidence scores describe the model's own reliability.
Limitations: Confidence is not a measure of binding, catalytic activity or mutation effect. Only one no-zinc job per species.
Interpretation (not an observation): Both species are predicted as confident dimers; zinc matters little for pig confidence.

## STRUCT-03  (pig vs human crystal; prediction compared with an experimental structure)
Residues: pig residues aligned to human 30-510 (draft position map)
Observation: Pig dimers compared with human 3LGD on aligned residues: dimer C-alpha RMSD 1.10-1.28 A; single chain 0.73-0.81 A. After fitting chain A alone, chain B deviates by 1.84-2.29 A for pig versus 0.49-0.71 A for human. Interface residue overlap with 3LGD (Jaccard, 4 A cutoff): human 0.78-0.86, pig 0.72-0.78.
Method: Kabsch superposition on chain A, then distance of matched chain B C-alpha atoms; interface residues = any heavy atom within 4 A of the other chain
Uncertainty: Position map is a draft pending the sequence alignment from the sequence track.
Limitations: No experimental pig structure exists in the supplied files; the human crystal is only a reference. Chain B offset is about 2 A, a modest difference.
Interpretation (not an observation): A single pig chain resembles the human chain, but the two pig chains sit in a somewhat different relative arrangement than the two human chains.

## STRUCT-04  (human and pig; calculation (control))
Residues: whole dimer
Observation: AlphaFold Server uses PDB structure templates by default; for the pig jobs the top template was 3LGD (human ADA2). Repeating human and pig with templates off (2 seeds each) changed the results little. Pig vs 3LGD: dimer RMSD 1.27 A without templates vs 1.14 A with; chain B after chain A fit 2.24 A vs 1.94 A. Human vs 3LGD: 0.44 A vs 0.46 A.
Method: Same inputs and seeds with useStructureTemplate = false
Uncertainty: Two no-template seeds per species.
Limitations: AlphaFold may still reflect human-like structures through its training data and multiple sequence alignments.
Interpretation (not an observation): The slightly different pig chain arrangement persists with templates off, so it is unlikely to come only from using the human crystal structure as a template.

## STRUCT-05  (human and pig; calculation)
Residues: whole dimer
Observation: Pairwise C-alpha RMSD between top models of different seeds (same setup): human 0.27-0.29 A, pig 0.22-0.57 A (4 human and 4 pig pairs).
Method: Kabsch superposition of whole dimer C-alpha atoms, with and without swapping chain order
Uncertainty: Three seeds with templates and two without.
Limitations: Top model per seed only; models within a seed share a seed.
Interpretation (not an observation): Run-to-run variation is small (under about 0.6 A), smaller than the overall human-pig difference in STRUCT-06.

## STRUCT-06  (human vs pig; calculation)
Residues: human 30-511 and aligned pig residues
Observation: Predicted human and pig dimers differ by C-alpha RMSD 1.16 A (templates on) and 1.19 A (templates off) over aligned residues. Largest per-residue deviations (human numbering), templates on: 511 (7.1 A), 156 (5.7 A), 157 (3.9 A), 281 (3.6 A), 30 (3.5 A), 151 (3.2 A), 154 (2.9 A), 152 (2.9 A). Templates off: 511 (7.2 A), 156 (5.2 A), 281 (3.9 A), 157 (3.5 A), 151 (3.2 A), 152 (3.0 A), 154 (2.8 A), 158 (2.6 A).
Method: Pig dimer fitted to human dimer on aligned C-alpha atoms; per-residue distance after fitting
Uncertainty: Larger than seed-to-seed variation (STRUCT-05). Residue 511 is the chain end and is poorly defined.
Limitations: Depends on the draft position map. Pig has a 2-residue insertion after human 154 that disturbs the alignment near 151-160.
Interpretation (not an observation): Most of the structure is similar; local differences concentrate at chain ends, near the pig insertion, and at a few interior positions.

## STRUCT-07  (human and pig; prediction)
Residues: human 30-33, 151-160, 511 (pig aligned positions)
Observation: Confidence is lower in the regions with the largest deviations. Residues 151-160: pLDDT human 88.6 (range 88.1-89.3), pig 82.3 (range 80.6-84.4); within-chain PAE human 9.1 (range 8.8-9.6) A, pig 13.7 (range 12.0-14.4) A. Last residue (human 511): pLDDT human 74.7 (range 73.6-75.5), pig 54.6 (range 52.1-55.9). Whole-chain reference: pLDDT human 96.8 (range 96.4-97.0), pig 97.1 (range 96.8-97.2).
Method: pLDDT from model B-factor column (C-alpha); PAE rows of region residues against all chain-A residues; top model per job
Uncertainty: Mean over 6 human and 6 pig jobs; chain A only.
Limitations: Confidence does not say whether a difference is functional.
Interpretation (not an observation): Deviations in these regions are likely flexibility or modelling uncertainty and should not be treated as real structural differences.

## STRUCT-08  (human vs pig; prediction)
Residues: human 281 and 347 (pig 278 and 344)
Observation: Residues 281 and 347 are predicted with high confidence in both species (pLDDT 281: human 96.9 (range 96.8-97.2), pig 97.0 (range 96.7-97.4); 347: human 95.3 (range 95.0-95.7), pig 97.0 (range 96.6-97.2)) yet the models differ there (C-alpha distance, human vs pig: 281 noTemplate: 3.9 A, template: 3.6 A; 347 noTemplate: 2.5 A, template: 2.4 A). Pig differs from human at nearby positions: around 281 V277A, E278K, E282G; around 347 K346S, D347R.
Method: As STRUCT-06 and STRUCT-07
Uncertainty: Deviation is larger than seed-to-seed variation (STRUCT-05). Distance to active site, zinc site, dimer interface and glycosylation sites has NOT yet been computed.
Limitations: A shift in a confident region may still be small in physical terms. Not tested experimentally.
Interpretation (not an observation): These are candidate positions for a real human-pig structural difference, to be checked against position in the structure and the other evidence.

=== TASK ===
Propose up to 3 hypotheses that could explain the reported difference between human and pig ADA2 activity on free adenosine, and what other ADA2 functions might be preserved in pig ADA2. For each hypothesis, follow the required JSON fields: the explanation, supporting and conflicting evidence IDs, a plausible alternative explanation, a proposed test, predicted and falsifying outcomes, controls and feasibility, the next decision the team would make after each outcome, and what (if anything) in the provided evidence changed your proposed experiment. If an idea comes from the background information alone or from general knowledge, say so in the last field.
~~~~~~

</details>
