# Ahmed Alaqab

**PhD Candidate · University of Cyberjaya, Malaysia**

Clinical Data Science | AI & Big Healthcare Data | Real-World Evidence | Precision Therapeutics

**[Academic website](https://ahmedalaqab33-source.github.io/ahmed-alaqab-academic-website/)** · **[Academic profile](https://github.com/ahmedalaqab33-source/ahmedalaqab33-source/blob/main/academic-profile.md)** · [ORCID](https://orcid.org/0009-0000-3586-3242) · [Selected publications](https://github.com/ahmedalaqab33-source/ahmedalaqab33-source/blob/main/academic-profile.md#selected-publications) · [LinkedIn](https://www.linkedin.com/in/ahmed-riyadh-alaqab-71377a25b/) · [ResearchGate](https://www.researchgate.net/profile/Ahmed-Alaqab-2) · [Email](mailto:ahmedalaqab33@gmail.com)

I am a PhD researcher with a background in clinical pharmacy. My research direction is **AI-enabled clinical big data science for precision therapeutics and real-world evidence**, with an emphasis on medication outcomes, evidence synthesis and reproducible analysis.

## Featured research and software

[Research focus](https://github.com/ahmedalaqab33-source/ahmedalaqab33-source/blob/main/academic-profile.md) · [Methods and evidence](https://github.com/ahmedalaqab33-source/ahmedalaqab33-source/blob/main/research-development.md) · [Academic website source](https://github.com/ahmedalaqab33-source/ahmed-alaqab-academic-website)

### [RENAL-FAERS: renal signal robustness](https://github.com/ahmedalaqab33-source/RENAL_FAERS_2026)

**Pharmacovigilance · reproducible methods**

Research on how report identity and deduplication choices alter renal signal detection. The public repository provides synthetic tests, reproducibility documentation and an explicitly scoped December audit. It does not distribute unpublished study results or licensed terminology; the recent audit does not establish a new upstream replay.

[Research website](https://ahmedalaqab33-source.github.io/RENAL_FAERS_2026/) · [December update](https://github.com/ahmedalaqab33-source/RENAL_FAERS_2026/blob/main/docs/DECEMBER_2026_MANUSCRIPT_UPDATE.md)

### [Indication reporting in oral anticoagulant safety reports](https://github.com/ahmedalaqab33-source/ANTICOAG_FAERS_2026)

**Pharmacovigilance · collaborative research**

A missing indication makes a drug safety report harder to interpret. Our descriptive analysis of FDA AERS/FAERS reports from 2004–2025 examines how often the recorded indication is missing or uninformative across five oral anticoagulants. The archived tables contain 770,803 distinct report keys. Of 385,931 primary-suspect report–agent units, 161,451 (41.83%) met the study’s C4 definition.

[View the original missingness figure](https://github.com/ahmedalaqab33-source/ANTICOAG_FAERS_2026/blob/a5116c8fa4d78518af00e953e9d7a58a8d679e48/results/figures/FIGURE03_INDICATION_MISSINGNESS.png) · [Inspect the calculations](https://github.com/ahmedalaqab33-source/ANTICOAG_FAERS_2026/blob/a5116c8fa4d78518af00e953e9d7a58a8d679e48/src/aggregate.mjs) · [Author list](https://github.com/ahmedalaqab33-source/ANTICOAG_FAERS_2026/blob/a5116c8fa4d78518af00e953e9d7a58a8d679e48/CITATION.cff)

The current public repository includes Python/SQL research components, synthetic demonstrations and historical aggregate verification (234 checks and 45 benchmark comparisons). The 29 December update documents 35 automated tests; these do not establish complete raw-source reconstruction or clinical validation. [Current methods](https://github.com/ahmedalaqab33-source/ANTICOAG_FAERS_2026/blob/main/docs/METHODS.md) · [Verification](https://github.com/ahmedalaqab33-source/ANTICOAG_FAERS_2026/blob/main/docs/verification.md). The authors reserve reuse rights.

### [Review Evidence QC](https://github.com/ahmedalaqab33-source/review-evidence-qc)

**Systematic reviews · reusable R software**

An extraction sheet can record more events than participants. This base R tool flags impossible counts, inconsistent intervals and discordant risk-of-bias judgments for reviewer follow-up. A synthetic regression case shows why the labels on R factors matter. The original wrapper missed 9 events in a group of 8 when both counts were factors.

From the [verified code](https://github.com/ahmedalaqab33-source/review-evidence-qc/tree/0476be76e5e765a302a7f2b4cdf47a8eb6d9a560), run the tests and example with R 4.6.1.

```sh
Rscript --vanilla tests/test_qc.R
Rscript --vanilla tests/test_api.R
Rscript --vanilla examples/synthetic_qc.R
```

All three commands passed. The example flags one error in row 3. [Version 0.1.1](https://github.com/ahmedalaqab33-source/review-evidence-qc/commit/0476be76e5e765a302a7f2b4cdf47a8eb6d9a560) includes a Codex-assisted wrapper fix and tests. I maintain the MIT-licensed software. Reviewers still need to check the underlying evidence.

The featured repositories are research software; no associated journal acceptance or publication is asserted here. The publications below are separate research outputs.

### Quality checks for precision dosing reviews

I maintain two AI-assisted Python tools for systematic review teams. Both use invented examples and run with the Python standard library.

- [Beyond Vancomycin · comparison arms](https://github.com/ahmedalaqab33-source/beyond-vancomycin-review-qc) flags shared controls and inconsistent outcome windows before pooling.
- [Intravenous vancomycin · extraction history](https://github.com/ahmedalaqab33-source/iv-vancomycin-review-qc) identifies changes in event counts, denominators and source references between two extraction files.

These tools support review decisions. They contain no study data or pooled estimates and do not reproduce the original analyses.

### Research in development

- **Warfarin INR Prediction** — availability-aware repeated-landmark prediction and outcome ascertainment. Private research materials remain restricted; no clinical deployment or external validation is claimed.
- **PRECISION-OAC** — comparative anticoagulant outcomes and target trial emulation methodology; clinical validation and causal estimation remain subject to evidence and governance gates.

### Methods and tools

- **Clinical big data science** · [CSV quality checks and descriptive summaries](https://github.com/ahmedalaqab33-source/clinical-data-analysis-pipeline) and [SyntheticMass engineering audit](https://github.com/ahmedalaqab33-source/rxguard-syntheticmass-engineering).
- **Real-world evidence** · [Medication linkage and timing contracts](https://github.com/ahmedalaqab33-source/rxguard-synthetic-data-contracts) and [paired statistics in Python and R](https://github.com/ahmedalaqab33-source/rxguard-synthetic-paired-statistics) use invented examples.
- **Clinical AI and machine learning** · [TRUST-Rx](https://github.com/ahmedalaqab33-source/trust-rx-synthetic-research) demonstrates temporal splitting and model selection with synthetic labels. Patient performance remains unverified.
- **Systematic reviews and meta-analyses** · [Evidence extraction quality checks](https://github.com/ahmedalaqab33-source/review-evidence-qc) cover review arithmetic and concordance.
- **Clinical research engineering** · [Auditable analysis replay](https://github.com/ahmedalaqab33-source/cguard-synthetic-research) and [offline research planning](https://github.com/ahmedalaqab33-source/clinical-ai-research-council).

Precision therapeutics motivates my work on medication outcomes. Causal inference and target trial emulation are active methodological development areas; Bayesian statistics remains a further development priority.

## Selected publications

- **Model-informed precision dosing:** [Model-informed and data-driven precision dosing for high-risk medications: a systematic review of PK/PD, clinical, and implementation outcomes](https://doi.org/10.1186/s40360-026-01300-2). BMC Pharmacology and Toxicology, 9 December 2026.

- **AI and precision dosing:** [Systematic review of narrow therapeutic index drugs](https://doi.org/10.1186/s12911-026-03769-7). BMC Medical Informatics and Decision Making, 2026.
- **Medication outcomes:** [Adherence and persistence after switching from vitamin K antagonists to DOACs](https://doi.org/10.1186/s12872-026-06398-0). BMC Cardiovascular Disorders, 2026.
- **Pharmacy education:** [Diabetes knowledge and attitudes among pharmacy students](https://doi.org/10.1186/s12909-026-10145-6). BMC Medical Education, 2026.

## Research development

I am developing capabilities in R, SQL, causal inference, healthcare machine learning, clinical NLP/LLMs and OMOP/FHIR. These are development priorities, distinct from the methods demonstrated by my public software.

[Research development, methods and evidence scope](https://github.com/ahmedalaqab33-source/ahmedalaqab33-source/blob/main/research-development.md)

## Collaboration

I welcome collaboration in clinical data science, real-world evidence, medication outcomes and precision therapeutics.

[ahmedalaqab33@gmail.com](mailto:ahmedalaqab33@gmail.com) · [Publications and professional profiles](https://github.com/ahmedalaqab33-source/ahmedalaqab33-source/blob/main/academic-profile.md)
