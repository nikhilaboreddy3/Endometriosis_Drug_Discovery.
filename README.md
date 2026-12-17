BIOINFORMATICS-GUIDED DRUG REPURPOSING AND MOLECULAR DOCKING
FOR POTENTIAL THERAPEUTIC TARGETS IN ENDOMETRIOSIS
===============================================================

PROJECT OVERVIEW
----------------

Endometriosis is a condition in which tissue similar to the lining of the
uterus grows outside the uterus. It can cause chronic pelvic pain,
inflammation, and fertility-related problems.

This project explores HCK (Hematopoietic Cell Kinase) as a potential
therapeutic target in endometriosis and investigates the interaction of a
small molecule called PP1 with the HCK protein using molecular docking.

The workflow combines protein structure preparation, ligand preparation,
molecular docking, redocking validation, molecular visualization,
drug-likeness analysis, and toxicity prediction.

The main objective is to examine the predicted binding of PP1 to HCK and
evaluate its preliminary computational ADME and toxicity profile.

IMPORTANT: This is an exploratory computational study. It does not prove
that PP1 can treat endometriosis or that it is safe for human use.


1. WHY DID WE CHOOSE ENDOMETRIOSIS?
----------------------------------

Endometriosis is a complex disease involving inflammation, immune-system
changes, and abnormal growth of endometrial-like tissue outside the uterus.

Understanding the proteins and signalling pathways involved in the disease
may help researchers identify potential therapeutic targets.

This project focuses on HCK because of its reported involvement in
immune-cell signalling and its potential role in endometriosis.


2. WHY DID WE CHOOSE HCK AS THE TARGET PROTEIN?
-----------------------------------------------

HCK stands for Hematopoietic Cell Kinase.

It is a member of the Src family of protein tyrosine kinases. These proteins
participate in cellular signalling processes, including immune-cell
activity, cell survival, and proliferation.

SCIENTIFIC BACKGROUND

A research article published in Advanced Science in 2025 identified HCK
and GBP2 as potential therapeutic targets for endometriosis.

The researchers reported that:
- HCK expression was increased in endometriotic tissue in several
  comparisons.
- Reducing HCK expression using siRNA decreased the viability and
  proliferation of endometriotic stromal cells.
- HCK knockdown also increased apoptosis in experimental models.

These findings provided a scientific reason to investigate HCK as a
potential target.

OUR APPROACH

Rather than identifying HCK independently, we selected it based on
published research and explored its interaction with a small-molecule
inhibitor using computational methods.

Reference:
Liu et al., Advanced Science (2025).
https://doi.org/10.1002/advs.202406565


3. PROTEIN STRUCTURE SELECTION
------------------------------

Protein: Human HCK
PDB ID: 1QCF
Source: RCSB Protein Data Bank
Organism: Homo sapiens
Experimental method: X-ray diffraction
Resolution: 2.00 Å

WHY DID WE SELECT PDB ID 1QCF?

We selected 1QCF because it contains the human HCK protein in complex with
PP1, a known Src-family-selective tyrosine kinase inhibitor.

This structure was useful because:
- It provides an experimentally determined protein structure.
- It contains PP1 in the binding pocket.
- The ligand-binding site can be used for molecular docking and redocking
  validation.
- Its 2.00 Å resolution provides a useful structural basis for this
  exploratory study.

The structure represents an autoinhibited form of HCK.

IMPORTANT STRUCTURAL LIMITATION

The deposited structure contains three engineered mutations
(Q523E, Q524E, and Q525I) and a phosphorylated tyrosine residue.

During receptor preparation, the crystallographic ligand and water
molecules were removed. The modified tyrosine residue was converted to an
unphosphorylated tyrosine model to avoid the problematic phosphate-group
charge assignment encountered during preparation.

Therefore, the final receptor is an approximate prepared model, not an
experimentally determined unmodified HCK structure. This may influence
protein conformation and predicted ligand interactions.

Reference:
https://www.rcsb.org/structure/1QCF


4. LIGAND SELECTION - WHY PP1?
------------------------------

Ligand: PP1
PubChem CID: 1400
Molecular formula: C16H19N5
Molecular weight: 281.36 g/mol

PP1 is a pyrazolopyrimidine-based small molecule known as a Src-family-
selective tyrosine kinase inhibitor.

WHY DID WE CHOOSE PP1?

The main reason was that PP1 is already present in the selected HCK
crystal structure (PDB ID: 1QCF).

This provided an experimentally observed ligand pose that could be used
to validate our docking workflow.

We retrieved its chemical structure from PubChem and prepared it for
molecular docking.

IMPORTANT DISTINCTION

PP1 was selected as a reference HCK-binding inhibitor for this
computational investigation. Its known interaction with HCK does not
establish that it is an effective treatment for endometriosis.

Reference:
https://pubchem.ncbi.nlm.nih.gov/compound/1400


5. TOOLS AND SOFTWARE USED
--------------------------

RCSB Protein Data Bank - Retrieving the HCK protein structure
PubChem - Retrieving the PP1 chemical structure
Python and Biopython - Protein structure processing
AutoDockTools - Protein and ligand preparation
AutoDock Vina 1.2.7 - Molecular docking
Open Babel - Molecular file conversion and RMSD calculation
PyMOL - Protein and ligand visualization
SwissADME - Drug-likeness and ADME prediction
ProTox 3.0 - Computational toxicity prediction


6. PROJECT METHODOLOGY
----------------------

STEP 1: TARGET SELECTION

HCK was selected based on published research reporting its potential
involvement in endometriosis.

STEP 2: PROTEIN STRUCTURE RETRIEVAL

The human HCK structure (PDB ID: 1QCF) was downloaded from the RCSB
Protein Data Bank.

STEP 3: PROTEIN PREPARATION

The protein structure was processed to prepare it for docking.

The preparation involved:
- Removing the co-crystallized PP1 ligand.
- Removing water molecules.
- Handling the phosphorylated tyrosine residue.
- Preparing an approximate unphosphorylated tyrosine model.
- Adding polar hydrogens.
- Assigning Kollman charges.
- Assigning AutoDock atom types.
- Saving the prepared receptor in PDBQT format.

The final prepared receptor was saved as HCK_corrected.pdbqt.

STEP 4: LIGAND PREPARATION

The PP1 chemical structure was obtained from PubChem.

The ligand was prepared in a suitable format for molecular docking and
saved as a PDBQT file.

STEP 5: MOLECULAR DOCKING

Molecular docking was performed using AutoDock Vina 1.2.7.

Docking predicts possible binding orientations of a small molecule within
a protein binding pocket and estimates the favourability of the predicted
interaction.

DOCKING PARAMETERS

Scoring function: Vina
Grid centre X: 24.86
Grid centre Y: 30.713
Grid centre Z: 40.718
Grid size X: 20 Å
Grid size Y: 20 Å
Grid size Z: 20 Å
Grid spacing: 0.375 Å
Exhaustiveness: 16

The grid was positioned around the known ligand-binding region.

STEP 6: REDOCKING VALIDATION

Redocking is used to assess whether a docking setup can reproduce the
experimentally observed binding pose of a ligand.

In this project:
1. The original PP1 ligand coordinates were extracted from the HCK
   crystal structure.
2. PP1 was docked again into the prepared HCK receptor.
3. The predicted pose was compared with the original crystal pose.
4. The root mean square deviation (RMSD) was calculated.

REDOCKING RESULTS

Best docking score: -9.208 kcal/mol
Redocking RMSD: 0.324344 Å

An RMSD below 2 Å is commonly used as a benchmark for successful pose
reproduction.

Our RMSD of approximately 0.32 Å indicates very close agreement between
the predicted and experimental PP1 poses.

This supports the ability of our docking setup to reproduce the reference
ligand pose under the conditions used. It does not prove biological
activity or therapeutic effectiveness.

STEP 7: MOLECULAR VISUALIZATION

PyMOL was used to visualize the prepared HCK protein and the redocked PP1
ligand.

The visualization included:
- HCK protein represented as a cartoon structure.
- PP1 ligand represented as sticks.
- Nearby binding-pocket residues highlighted.
- A three-dimensional view of the predicted ligand placement.

The visualization helps illustrate where PP1 is positioned within the
HCK protein.

STEP 8: ADME AND DRUG-LIKENESS PREDICTION

SwissADME was used to evaluate the predicted physicochemical and
pharmacokinetic properties of PP1.

ADME stands for:
- Absorption
- Distribution
- Metabolism
- Excretion

IMPORTANT SWISSADME RESULTS

Molecular weight: 281.36 g/mol
Consensus LogP: 2.55
TPSA: 69.62 Å²
Hydrogen bond acceptors: 3
Hydrogen bond donors: 1
Rotatable bonds: 2
Predicted GI absorption: High
Predicted BBB permeation: Yes
Lipinski violations: 0
Bioavailability score: 0.55
Synthetic accessibility: 2.76

PP1 passed the Lipinski, Ghose, Veber, Egan, and Muegge drug-likeness
filters in this prediction.

These results suggest that PP1 has several physicochemical properties
consistent with commonly used drug-likeness criteria.

However, passing these filters does not establish that a compound is safe,
effective, or suitable for clinical use.

STEP 9: TOXICITY PREDICTION

ProTox 3.0 was used to investigate the predicted toxicity profile of PP1.

ACUTE TOXICITY RESULTS

Predicted LD50: 1000 mg/kg
Predicted toxicity class: 4
Average similarity: 59.58%
Prediction accuracy: 67.38%

The model also predicted activity in the following endpoints:
- Neurotoxicity
- Respiratory toxicity
- Carcinogenicity
- Mutagenicity
- BBB-barrier
- Ecotoxicity
- Clinical toxicity
- Pregnane X receptor (PXR)
- CYP2D6

These are computational alerts and not experimentally confirmed toxic
effects.

The predicted carcinogenicity and mutagenicity signals are particularly
important and require further investigation.

The CYP2D6 prediction should not automatically be interpreted as
confirmed enzyme inhibition.

The ProTox predictions do not establish that PP1 is safe for human use.


7. MAJOR RESULTS SUMMARY
------------------------

Selected target: HCK
Selected ligand: PP1
PDB structure: 1QCF
Best docking score: -9.208 kcal/mol
Redocking RMSD: 0.324344 Å
SwissADME Lipinski assessment: 0 violations
Predicted GI absorption: High
ProTox predicted LD50: 1000 mg/kg
ProTox toxicity class: 4

KEY OBSERVATIONS

1. PP1 reproduced its experimentally observed binding pose with a low
   redocking RMSD.
2. The best predicted docking score was -9.208 kcal/mol.
3. SwissADME predicted favourable drug-likeness properties across the
   reported filters.
4. ProTox identified several potential toxicity-related alerts that
   need additional investigation.


8. OVERALL CONCLUSION
---------------------

This project demonstrates an integrated computational workflow for
investigating a potential protein-ligand interaction in the context of
endometriosis.

HCK was selected based on published scientific evidence identifying it
as a potential therapeutic target in endometriosis. PP1 was selected
because it is a known HCK-binding inhibitor present in the experimentally
determined 1QCF protein structure, making it suitable for redocking
validation.

Molecular docking produced a best predicted binding score of
-9.208 kcal/mol. Redocking validation produced an RMSD of
0.324344 Å, demonstrating that the docking setup could closely reproduce
the experimentally observed PP1 binding pose.

SwissADME predicted that PP1 satisfies commonly used drug-likeness
filters, with high predicted gastrointestinal absorption. However,
ProTox predicted several toxicity-related alerts, including
carcinogenicity, mutagenicity, neurotoxicity, and respiratory toxicity.

THE MAIN OUTCOME OF THIS PROJECT

The main outcome is the successful application of a computational
workflow to examine PP1-HCK binding, validate the docking setup through
redocking, and perform preliminary ADME and toxicity assessments.

The results support further investigation of the PP1-HCK interaction,
but they do not demonstrate that PP1 is an effective or safe treatment
for endometriosis.

Further work would require experimental binding studies, kinase
inhibition assays, cell-based endometriosis models, and comprehensive
safety evaluation.


9. LIMITATIONS OF THE STUDY
---------------------------

- HCK was selected from published research; its role was not independently
  validated in this project.
- The selected 1QCF structure contains engineered mutations and represents
  an autoinhibited HCK conformation.
- The prepared receptor includes an approximate modification of a
  phosphorylated tyrosine residue.
- Redocking validation demonstrates pose reproduction for PP1, not
  predictive accuracy for every other ligand.
- Docking scores are estimates and are not experimentally measured
  binding affinities.
- SwissADME and ProTox results are computational predictions.
- No laboratory experiments or clinical studies were performed.
- The predicted toxicity alerts require additional validation.


10. FUTURE SCOPE
----------------

The project could be extended through:
- Molecular dynamics simulations to investigate protein-ligand stability.
- Analysis of protein-ligand interactions using additional structural tools.
- Docking of other candidate HCK inhibitors.
- Comparison of different HCK protein conformations.
- Experimental kinase inhibition studies.
- Cell-based studies using endometriosis-related models.
- Further toxicity and pharmacokinetic evaluation.


11. REFERENCES AND RESOURCES
----------------------------

1. Liu, B. H. M. et al. (2025). Utilizing AI for the Identification and
   Validation of Novel Therapeutic Targets and Repurposed Drugs for
   Endometriosis. Advanced Science, 12, 2406565.
   https://doi.org/10.1002/advs.202406565

2. RCSB Protein Data Bank - HCK structure (PDB: 1QCF).
   https://www.rcsb.org/structure/1QCF

3. PubChem - PP1 (CID: 1400).
   https://pubchem.ncbi.nlm.nih.gov/compound/1400

4. AutoDock Vina.
   https://vina.scripps.edu/

5. PyMOL Molecular Visualization System.
   https://pymol.org/

6. SwissADME.
   https://www.swissadme.ch/

7. ProTox 3.0.
   https://tox.charite.de/protox3/

8. Open Babel.
   https://openbabel.org/


AUTHOR AND PROJECT DETAILS
--------------------------

Project Area:
Bioinformatics | Structural Bioinformatics | Molecular Docking |
Drug Discovery | ADME and Toxicity Prediction

DISCLAIMER

This project is an academic computational investigation. The findings
are hypothesis-generating and should not be interpreted as evidence of
clinical efficacy or safety.
