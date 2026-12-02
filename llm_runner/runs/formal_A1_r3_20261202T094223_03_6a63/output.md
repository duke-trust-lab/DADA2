# formal_A1_r3_20261202T094223_03_6a63

condition: A1  
model_returned: gpt-6-astra  
reasoning_effort: medium  
prompt_version: v1.0  
status: completed

## hypotheses

### hypotheses[1]

#### title

1. Preparation or assay differences reduce the amount of functional pig ADA2

#### question_and_explanation

Does the reported activity gap reflect unequal amounts of correctly processed, folded, assembled or zinc-loaded protein rather than intrinsically different catalysis? CTX-01 does not provide assay conditions or an effect size. Under this hypothesis, pig ADA2 could retain adenosine deamination and potentially other functions when compared in a matched functional state.

#### supporting_evidence_ids

- CTX-01
- CTX-02
- CTX-03
- CTX-06
- SEQ-04

#### conflicting_evidence_ids

_(none)_

#### evidence_notes

Construct identity, preparation and assay conditions are unknown. Conservation of annotated catalytic and zinc-binding residues in SEQ-04 makes this explanation worth testing but does not demonstrate normal pig activity or zinc occupancy.

#### alternative_explanation

An intrinsic sequence difference changes substrate handling even when protein quality, amount and assay conditions are matched.

#### proposed_test

First verify the actual constructs, then compare independently prepared human and pig ADA2 produced in a matched expression and purification workflow. Quantify mature protein amount, processing, glycosylation, folding, assembly and zinc occupancy, and measure adenosine-to-inosine conversion across substrate concentrations and a shared condition range. Where a preparation defect is found, test whether correcting it restores activity.

#### predicted_outcome_if_true

The activity gap substantially shrinks after matching protein quality and conditions, or activity tracks the abundance of properly assembled, processed protein rather than species identity.

#### falsifying_outcome

A reproducible gap persists across independent preparations with comparable protein amount, folding, processing, assembly and zinc occupancy under shared assay conditions. This would weaken a preparation-only explanation.

#### controls_and_feasibility

Use human ADA2 as the positive reference, no-enzyme and purification-mock controls, product standards, independent preparations and an orthogonal product readout. Characterize glycans rather than assuming a shared host produces identical glycoforms. Recombinant production, chromatography and purine analysis are supported by CTX-08, CTX-09 and CTX-10; specific assay availability and core turnaround require confirmation.

#### next_decision

If matching or correcting preparations closes the gap, standardize the workflow before interpreting species biology. If it does not, prioritize reciprocal sequence substitutions. If protein quality cannot be matched, defer mechanistic attribution.

#### added_value_from_computation

SEQ-04 argues against a simple loss of the annotated catalytic or zinc-binding residues and increases the priority of preparation controls. Construct and processing concerns already follow from CTX-01, CTX-03 and CTX-06. The possibility that folding or metal occupancy changes apparent specific activity is general biochemical reasoning, not a measured result here.

#### confidence

moderate

### hypotheses[2]

#### title

2. Substitutions in the annotated substrate-binding interval alter free-adenosine handling while DNA-associated functions remain possible

#### question_and_explanation

Do human S205/pig K202 and human E208/pig K205 alter the local environment or dynamics used to process free adenosine? SEQ-06 identifies these substitutions within a substrate-binding interval despite conservation of the annotated catalytic core. Pig ADA2 might retain DNA binding, and possibly DNA deoxyadenosine editing, even if free-adenosine turnover is reduced; neither preservation is established.

#### supporting_evidence_ids

- CTX-01
- CTX-04
- SEQ-04
- SEQ-06
- SEQ-07

#### conflicting_evidence_ids

_(none)_

#### evidence_notes

The interval annotation does not establish direct ligand contact. SEQ-07 places these candidates outside 5 Å of the defined catalytic/zinc anchors in human structures; these are not ligand distances. No supplied record measures pig DNA binding or editing.

#### alternative_explanation

The substitutions are functionally neutral, and the activity difference instead reflects glycosylation, assembly, protein quality or other sequence changes. Apparent DNA association could be nonspecific electrostatic binding, and apparent editing could arise from contaminants.

#### proposed_test

Compare wild types with reciprocal single and paired substitutions: human S205K/E208K and pig K202S/K205E. Measure free-adenosine substrate dependence with matched protein quality. In parallel, measure wild-type DNA binding separately from chemical conversion of DNA-incorporated deoxyadenosine to deoxyinosine; extend these measurements to informative mutants. Establish DNA-associated product identity independently of free-nucleoside contamination.

#### predicted_outcome_if_true

Pig humanizing substitutions increase free-adenosine activity and reciprocal human substitutions decrease it without corresponding folding or assembly defects. Preservation of DNA binding or editing despite the free-substrate gap would support separable functions; binding alone would support only preserved binding.

#### falsifying_outcome

Reciprocal substitutions leave free-adenosine kinetics unchanged in well-characterized preparations, weakening this specific residue explanation. Failure to detect pig DNA binding or editing under conditions that detect the human activity would weaken preservation of that respective function.

#### controls_and_feasibility

Include wild types, single and paired mutants, equal mature protein amounts, folding/assembly and glycosylation checks, and no-enzyme and purification-mock controls. For DNA studies, include competition and ionic-condition controls for nonspecific association, substrate-purity checks and independent product identification. Do not infer DNA cutting from binding or editing. CTX-08 through CTX-10 support protein, nucleic-acid and analytical work, although assay development may be needed.

#### next_decision

If reciprocal effects occur without quality changes, prioritize this interval for mechanistic study. If effects track misfolding, treat them as stability effects rather than substrate-specific chemistry. If pig DNA function is retained, pursue cellular localization and DNA-response experiments separately; if absent, do not invoke it to explain the pig disease phenotype.

#### added_value_from_computation

SEQ-06 supplies aligned, specific substitutions for a small reciprocal-mutant panel. SEQ-07 prevents presenting them as established direct catalytic contacts. The DNA-function question comes from CTX-04 alone; selective preservation in pig is a hypothesis based on general reasoning, not computational evidence. Apparent kinetic substrate dependence would not by itself measure binding affinity.

#### confidence

low

### hypotheses[3]

#### title

3. Loss of the N185-equivalent glycosylation sequon changes pig ADA2 maturation or stability

#### question_and_explanation

Does the human N185/pig T182 difference lower functional pig ADA2 yield or stability through loss of a local glycan? SEQ-05 shows human NFT mapping to pig TFT, removing that canonical sequon. The proposed glycan effect could alter secretion, folding or assembly rather than catalytic chemistry, leaving the catalytic potential and possibly DNA binding of correctly folded pig protein intact.

#### supporting_evidence_ids

- CTX-01
- CTX-03
- SEQ-04
- SEQ-05
- SEQ-07

#### conflicting_evidence_ids

_(none)_

#### evidence_notes

The sequon difference is computationally supported, but occupancy in the laboratory preparations is not provided. CTX-03 annotates other pig glycosylation sites, so this is not a claim that pig ADA2 is unglycosylated. SEQ-07 does not place the candidate near the defined catalytic/zinc anchors.

#### alternative_explanation

The missing glycan has no relevant effect, the recombinant human site is unoccupied, or any mutation effect comes from the amino-acid side chain rather than glycosylation. Other host-dependent glycans or preparation differences could explain the activity gap.

#### proposed_test

Measure site-specific glycan occupancy in the actual wild-type preparations, then compare human N185T and pig T182N with their wild types in a matched expression system. Confirm whether the restored pig sequon is occupied. Relate secretion yield, processing, stability, assembly and free-adenosine activity per mature protein amount to occupancy. Add a controlled glycosylation perturbation with matched handling to help distinguish a glycan-mediated effect from a side-chain effect.

#### predicted_outcome_if_true

Human site loss reduces functional yield, stability or activity, while occupied pig site restoration improves the corresponding property. Effects should track glycan occupancy; a maturation mechanism may change functional yield more than catalytic activity of the properly folded fraction.

#### falsifying_outcome

The human site is unoccupied in the preparations showing the original gap, or confirmed reciprocal occupancy changes leave maturation, stability and activity unchanged. Mutation effects that persist independently of occupancy would weaken the glycan-specific interpretation.

#### controls_and_feasibility

Use wild types, reciprocal mutants, matched tags and host, independent preparations, mock-treated glycan-perturbation controls, mature protein normalization and folding/assembly checks. Global glycan removal can itself disrupt protein integrity and is not a site-specific proof. Expression and proteomic capabilities are described in CTX-08 and CTX-10; site-specific glycan analysis and service access must be confirmed.

#### next_decision

If occupancy-dependent rescue occurs, optimize and standardize glycoforms before broader mutagenesis, then assess whether DNA binding is retained in quality-matched proteins. If only side-chain-dependent effects occur, pursue a local structural explanation. If neither occurs, deprioritize this site.

#### added_value_from_computation

SEQ-05 converts the background glycosylation difference into an aligned reciprocal-sequon experiment. SEQ-07 favors testing maturation or indirect effects rather than assuming direct catalytic contact. Glycan effects on secretion and stability are general biological reasoning; no such effect has been measured in the supplied records.

#### confidence

low

## overall_note

Start with construct verification and matched wild-type preparations, then use the two targeted reciprocal-mutant panels. The reported activity difference lacks an effect size and assay details, and the literature observations remain draft reports requiring verification. Preserved pig DNA binding, DNA editing or downstream lysosomal/TLR9 effects are not established; each requires its own measurement. No supplied evidence justifies selecting a specific dimer-interface mutation or inferring disease mechanism from sequence conservation alone.

## context_provided_to_model

- condition: A1
- prompt version: v1.0
- background / literature records (shared by all conditions): CTX-01 to CTX-11 (11 records)
- sequence evidence: SEQ-01 to SEQ-08 (8 records)
- full input hash (sha256, first 12): b7507f8dcfca
- shared context hash (sha256, first 12): 2a75a6c9f881
- evidence hash (sha256, first 12): ab5abfc85719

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

=== TASK ===
Propose up to 3 hypotheses that could explain the reported difference between human and pig ADA2 activity on free adenosine, and what other ADA2 functions might be preserved in pig ADA2. For each hypothesis, follow the required JSON fields: the explanation, supporting and conflicting evidence IDs, a plausible alternative explanation, a proposed test, predicted and falsifying outcomes, controls and feasibility, the next decision the team would make after each outcome, and what (if anything) in the provided evidence changed your proposed experiment. If an idea comes from the background information alone or from general knowledge, say so in the last field.
~~~~~~

</details>
