

\# GeneNet-AI: GEO Dataset Audit



\*\*Prepared by:\*\* Geethika  

\*\*Audit date:\*\* 2026-12-31  

\*\*Purpose:\*\* Identify compatible public datasets for platinum-based chemotherapy response and resistance analysis.



\## 1. Primary dataset



\### GSE15372 — Cisplatin-resistant ovarian cancer



\- Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE15372

\- Organism: Homo sapiens

\- Platform: GPL570 — Affymetrix Human Genome U133 Plus 2.0

\- Samples: 10

\- Biological model: A2780 ovarian cancer cells

\- Groups:

&#x20; - Sensitive parental A2780: GSM385721–GSM385725

&#x20; - Resistant Round5 A2780: GSM385726–GSM385730

\- Measurement: Affymetrix microarray expression

\- Preprocessing: Original MAS 5.0 globally scaled expression followed by log2 transformation.

\- Current processed gene-level matrix: `data/processed/GSE15372\_gene\_expression.csv`



This is the primary dataset for the initial GeneNet-AI pipeline.



\## 2. Additional candidate datasets



\### 2.1 GSE47856 — Cisplatin response in ovarian carcinoma



\- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE47856

\- Organism: Homo sapiens

\- Samples: 171

\- Cell models: 46 ovarian carcinoma cell lines

\- Platform: GPL6244 — Affymetrix Human Gene 1.0 ST Array

\- Experiment: Expression profiling of ovarian carcinoma cell lines with and without cisplatin treatment.

\- Raw data: GSE47856\_RAW.tar containing CEL files.

\- Processed data: Series Matrix and sample-level expression data are available.

\- Sample grouping: Cisplatin-treated and untreated conditions; individual GSM annotations must be examined to establish exact treatment groups, pairing and replicates.

\- Suitability: High relevance for ovarian cisplatin-response research because of its larger cell-line panel.



Limitations:

\- Uses GPL6244 rather than the primary GPL570 platform.

\- Sample count is not equivalent to the number of independent cell lines.

\- Treatment response and acquired resistance must not be treated as interchangeable phenotypes.

\- Sample-level metadata must be audited before selecting comparisons.



Recommendation: Suitable for a separate ovarian cisplatin-response analysis and potential external validation after gene-ID harmonisation.



\### 2.2 GSE13525 — Carboplatin response time-course



\- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE13525

\- Organism: Homo sapiens

\- Samples: 12

\- Cell line: 36M2 ovarian cancer cells

\- Platform: GPL570 — Affymetrix Human Genome U133 Plus 2.0

\- Treatment: Carboplatin, 100 µM.

\- Control: Vehicle control.

\- Time points: 24, 30 and 36 hours.

\- Replicates: Two samples per treatment and time-point combination.

\- Groups:

&#x20; - Six carboplatin-treated samples.

&#x20; - Six vehicle-control samples.

\- Raw data: GSE13525\_RAW.tar containing CEL files.

\- Processed data: Available in GEO sample records and Series Matrix.



Suitability:

\- Particularly useful because it shares the GPL570 platform with GSE15372.

\- Provides a time-dependent transcriptional response to carboplatin.

\- Its 36M2 cell line is different from A2780.

\- The experiment uses a carboplatin-sensitive model and is not a direct acquired-resistance comparison.



Recommendation: Strong candidate for separate carboplatin-response analysis and external assessment of general platinum-response signatures. Do not merge it directly with GSE15372.



\### 2.3 GSE42387 — Acquired chemotherapy resistance in colorectal cancer



\- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE42387

\- Organism: Homo sapiens

\- Samples: 27

\- Cell lines: HCT116, HT29 and LoVo.

\- Platform: GPL16297 — Agilent Whole Human Genome Microarray 4x44K.

\- Drugs: Oxaliplatin and SN-38.

\- Experimental design:

&#x20; - Parental cell lines.

&#x20; - Oxaliplatin-resistant derivatives.

&#x20; - SN-38-resistant derivatives.

\- Resistance induction: Gradually increasing drug concentrations over approximately nine months.

\- Replicates: Three per cell-line and condition combination.

\- Processed data: Series Matrix, sample tables and probe-level data file are available.

\- Raw data: GSE42387\_RAW.tar.



Suitability:

\- Highly relevant for acquired chemotherapy-resistance analysis.

\- Provides three independent colorectal cancer cell-line models.

\- Enables separate comparison of parental and oxaliplatin-resistant cells.

\- SN-38-resistant samples provide a separate drug-resistance context.



Limitations:

\- Agilent platform differs from GPL570.

\- Oxaliplatin and SN-38 samples must be analysed separately.

\- Probe annotation and gene-ID harmonisation are required.



Recommendation: Strong candidate for independent oxaliplatin-resistance analysis. Consider using the LoVo, HCT116 and HT29 models separately before combining evidence.



\### 2.4 GSE30011 — Oxaliplatin response in colon cancer



\- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE30011

\- Organism: Homo sapiens

\- Samples: 28 GEO samples.

\- Cell lines: 14 colon cancer cell lines.

\- Platform: GPL2006 — Human 19K oligonucleotide array.

\- Experimental groups:

&#x20; - Six oxaliplatin-sensitive cell lines.

&#x20; - Eight oxaliplatin-resistant cell lines.

\- Treatment: Oxaliplatin.

\- Design: RNA-reference and dye-swap microarray design.

\- Technical design: Each cell line was analysed in duplicate with a common RNA reference, using reciprocal dye labelling; 56 slides were used.

\- Processed data: Available in GEO sample records and Series Matrix.

\- Raw data: GSE30011\_RAW.tar.



Suitability:

\- Useful for examining oxaliplatin sensitivity and resistance.

\- Provides multiple cell-line models with known sensitivity classifications.

\- Offers a different biological perspective from the acquired-resistance design of GSE42387.



Limitations:

\- GPL2006 is different from both GPL570 and GPL6244.

\- The 28 GEO samples represent biological conditions, not 28 independent technical slides.

\- Reference-based and dye-swap measurements must be interpreted according to the original data processing.

\- GEO currently lists no associated publication citation for this series.



Recommendation: Suitable for a separate oxaliplatin sensitivity analysis. Inspect the actual expression-value definition before applying normalization or comparing expression magnitudes.



\### 2.5 GSE48244 — Cisplatin-surviving lung cancer cells



\- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE48244

\- Organism: Homo sapiens

\- Samples: 6

\- Cell line: U1810 non-small-cell lung cancer.

\- Platform: GPL6244 — Affymetrix Human Gene 1.0 ST Array.

\- Groups:

&#x20; - Three untreated samples.

&#x20; - Three cisplatin-surviving samples.

\- Treatment: One-hour cisplatin pulse.

\- Collection: Surviving clones collected nine days after treatment.

\- Raw data: GSE48244\_RAW.tar containing CEL files.

\- Processed data: Available in GEO sample tables and Series Matrix.



Suitability:

\- Useful for investigating transcriptional changes associated with cisplatin-surviving lung cancer cells.

\- Provides an independent cancer-type context.

\- Has only three replicates per group.



Limitations:

\- Small sample size.

\- Lung cancer model differs from the ovarian cancer primary dataset.

\- Surviving cells should not automatically be considered a stable acquired-resistance model.



Recommendation: Suitable as exploratory external evidence for cisplatin-survival-associated candidate genes, but not as a direct ovarian cancer validation dataset.



\## 3. Dataset comparison



| Dataset | Drug | Cancer model | Samples | Platform |

|---|---|---|---:|---|

| GSE15372 | Cisplatin | Ovarian | 10 | GPL570 |

| GSE47856 | Cisplatin | Ovarian | 171 | GPL6244 |

| GSE13525 | Carboplatin | Ovarian | 12 | GPL570 |

| GSE42387 | Oxaliplatin / SN-38 | Colorectal | 27 | GPL16297 |

| GSE30011 | Oxaliplatin | Colon | 28 | GPL2006 |

| GSE48244 | Cisplatin | Lung | 6 | GPL6244 |



\## 4. Suitability and prioritisation



| Dataset | Recommended use | Priority |

|---|---|---|

| GSE47856 | Ovarian cisplatin-response validation | High |

| GSE13525 | Carboplatin-response comparison | High |

| GSE42387 | Acquired oxaliplatin-resistance analysis | High |

| GSE30011 | Oxaliplatin sensitivity comparison | Medium |

| GSE48244 | Exploratory cisplatin-survival validation | Medium |



These datasets should initially be analysed independently.



They differ in:

\- Microarray platform and probe design.

\- Cancer type and cell-line background.

\- Drug, dose and exposure duration.

\- Treatment and resistance definitions.

\- Replicate structure and measurement scale.



Expression values must not be directly combined across platforms without appropriate preprocessing and harmonisation.



\## 5. Recommended future workflow



1\. Retrieve the selected GEO Series Matrix or raw CEL files.

2\. Inspect individual GSM annotations and verify sample groups.

3\. Confirm platform-specific preprocessing and expression-value definitions.

4\. Apply suitable platform-specific normalization when raw data are used.

5\. Map probes to standard Entrez Gene IDs using the corresponding platform annotation.

6\. Document ambiguous and missing gene mappings.

7\. Compare gene-level results within each study.

8\. Use independent datasets for external validation where biological designs are compatible.

9\. Keep different drugs and cancer types separate during primary analysis.

10\. Integrate evidence cautiously during biological interpretation.



\## 6. Important limitations



\- A cell line's drug sensitivity is not equivalent to clinical patient response.

\- Drug-treated cells are not automatically acquired-resistant cells.

\- A surviving population after treatment does not necessarily represent stable resistance.

\- Different platforms can have different measurement scales and probe coverage.

\- Small sample sizes limit statistical power.

\- Independent validation should use compatible biological endpoints.

\- Computational agreement with a reference network does not establish causal regulation.



\## 7. Sources



All dataset descriptions and sample counts were reviewed using the NCBI GEO Series records:



\- GSE15372: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE15372

\- GSE47856: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE47856

\- GSE13525: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE13525

\- GSE42387: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE42387

\- GSE30011: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE30011

\- GSE48244: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE48244



Audit scope: Public GEO metadata and dataset-level experimental descriptions. This audit does not constitute a full reprocessing or sample-by-sample quality-control analysis of the five additional datasets.


## GSE47856 — Cisplatin response in ovarian cancer



\- GEO accession: GSE47856

\- GEO link: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE47856

\- Organism: Homo sapiens

\- Cancer type: Ovarian carcinoma

\- Experiment: Expression profiling by microarray

\- Platform: GPL6244 — Affymetrix Human Gene 1.0 ST Array

\- Number of GEO samples: 171

\- Cell lines: 46 ovarian carcinoma cell lines

\- Treatment: Cisplatin

\- Treatment concentration: GI50 concentration for each cell line

\- Exposure duration: 48 hours

\- Experimental comparison: Before versus after cisplatin treatment

\- Replication: The published analysis reports a selected subset of 16 cell lines with three biological replicates each.

\- Processed expression data: Available in GEO sample tables as RMA-normalized signal intensities.

\- Raw data: CEL files available through GSE47856\_RAW.tar.



\### Suitability and limitations



GSE47856 is suitable as an independent dataset for investigating acute cisplatin-response patterns in ovarian cancer cell lines.



It should be analysed separately from GSE15372 because the two datasets use different microarray platforms and experimental designs.



GSE15372 compares parental cisplatin-sensitive and acquired-resistant A2780 cells, whereas GSE47856 primarily examines short-term expression changes before and after cisplatin exposure.



Therefore, GSE47856 can support external validation of selected cisplatin-response findings, but it should not be treated as a direct equivalent of an acquired-resistance dataset.



\### Sources



\- NCBI GEO: GSE47856

\- Sun et al. (2019), Cell Death \& Disease.

\- Published analyses of cisplatin-treated ovarian cancer cell lines using GSE47856.

## GSE13525 — Carboplatin response in ovarian cancer



\- GEO accession: GSE13525

\- GEO link: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE13525

\- Organism: Homo sapiens

\- Cancer type: Epithelial ovarian cancer

\- Cell line: 36M2 (carboplatin-sensitive)

\- Platform: GPL570 — Affymetrix Human Genome U133 Plus 2.0 Array

\- Number of samples: 12

\- Treatment: Carboplatin, 100 μM

\- Control: Vehicle-treated cells

\- Time points: 24, 30 and 36 hours

\- Replicates: Two sample sets per treatment/control condition at each time point.

\- Treatment design: GEO describes treatment with carboplatin or vehicle control and collection at 24, 30 and 36 hours. The exact treatment-duration wording should be checked against the original experimental protocol before reanalysis.

\- Processed expression data: Log2 RMA-normalized probe-level signal intensities.

\- Raw data: CEL files available as GSE13525\_RAW.tar.



\### Sample groups



| Time point | Carboplatin-treated | Vehicle control |

|---|---|---|

| 24 hours | GSM341221, GSM341227 | GSM341224, GSM341230 |

| 30 hours | GSM341222, GSM341228 | GSM341225, GSM341231 |

| 36 hours | GSM341223, GSM341229 | GSM341226, GSM341232 |



\### Suitability and limitations



GSE13525 is suitable for separate analysis of time-dependent gene-expression responses to carboplatin in ovarian cancer cells.



It uses GPL570, the same Affymetrix platform as GSE15372, which makes probe annotation more directly comparable.



However, GSE13525 studies acute drug response in a carboplatin-sensitive cell line. It does not compare acquired resistant and sensitive cell populations.



It should therefore not be merged with GSE15372 or treated as direct validation of acquired cisplatin resistance.



It can be used for external comparison of platinum-response genes, pathways and regulatory patterns, with attention to differences between carboplatin and cisplatin.



\### Sources



\- NCBI GEO: GSE13525

\- Konstantinopoulos et al. (2008), BMC Medical Genomics, PMID: 19038057.

\- Wei et al. (2017), Molecular Medicine Reports, describing the GSE13525 sample groups and preprocessing.

## GSE42387 — Acquired oxaliplatin resistance in colorectal cancer



\- GEO accession: GSE42387

\- GEO link: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE42387

\- Organism: Homo sapiens

\- Cancer type: Colorectal cancer

\- Platform: GPL16297 — Agilent-014850 Whole Human Genome Microarray 4x44K G4112F

\- Total samples: 27

\- Cell lines: HCT116, HT29 and LoVo

\- Drugs: Oxaliplatin (OxPt) and SN-38 (active metabolite of irinotecan)

\- Resistance generation: Gradually increasing drug concentrations over approximately nine months.

\- Biological replicates: Three per parental or resistant group.

\- Cell collection: Cells were cultured in drug-free medium for two to three weeks before expression profiling.

\- Processed expression: Normalized, log2-transformed signal intensity.

\- Probe count: 32,705 probe measurements per sample.

\- Raw data: GSE42387\_RAW.tar (Agilent TXT files).

\- Additional processed data: GSE42387\_probe\_level\_data.txt.gz.



\### Sample groups



| Cell line | Parental | Oxaliplatin-resistant | SN-38-resistant |

|---|---|---|---|

| HCT116 | GSM1038651–GSM1038653 | GSM1038654–GSM1038656 | GSM1038657–GSM1038659 |

| HT29 | GSM1038660–GSM1038662 | GSM1038663–GSM1038665 | GSM1038666–GSM1038668 |

| LoVo | GSM1038669–GSM1038671 | GSM1038672–GSM1038674 | GSM1038675–GSM1038677 |



\### Suitability and limitations



GSE42387 is highly suitable for investigating acquired oxaliplatin resistance in colorectal cancer.



It provides three parental and three oxaliplatin-resistant biological replicates for each of three cell lines. This allows resistance-associated expression patterns to be examined across independent cellular models.



For oxaliplatin-specific analysis, compare the parental and OxPt-resistant groups separately for HCT116, HT29 and LoVo.



SN-38-resistant samples must be kept separate because they represent resistance to a different chemotherapy drug.



The dataset uses GPL16297 rather than GPL570, so platform-specific probe annotation and gene-ID mapping are required.



GSE42387 should be analysed independently rather than merged directly with GSE15372. It is a strong external validation dataset for acquired oxaliplatin-resistance patterns, but it does not directly validate cisplatin resistance in ovarian cancer.



\### Sources



\- NCBI GEO: GSE42387

\- Jensen et al. (2015), PMID: 25759163.

\- Published bioinformatics studies analysing GSE42387 and oxaliplatin resistance in colorectal cancer.

## GSE30011 — Genome-wide transcriptomic profiling of oxaliplatin response



\- GEO accession: GSE30011

\- GEO link: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE30011

\- Organism: Homo sapiens

\- Cancer type: Colorectal cancer

\- Platform: GPL2006 — Human 19K oligo array

\- Total GEO samples: 28

\- Cell lines: 14 colorectal cancer cell lines

\- Sensitivity groups: 6 oxaliplatin-sensitive and 8 oxaliplatin-resistant cell lines

\- Treatment: Oxaliplatin (OXA)

\- Experimental design: Each cell line has a control and an oxaliplatin-treated expression profile.

\- Array design: RNA-reference and dye-swap design.

\- Total microarray slides: 56

\- Normalization: LOWESS and dye-swap correction using ArrayNorm.

\- Expression measurement: Normalized log2 ratio (test/reference).

\- Raw data: GSE30011\_RAW.tar containing microarray TXT files.



\### Sample groups



| Condition | GEO sample IDs |

|---|---|

| Control | GSM742775–GSM742788 |

| Oxaliplatin-treated | GSM742789–GSM742802 |



\### Cell-line sensitivity groups



The GEO experimental design identifies six oxaliplatin-sensitive cell lines:



\- LoVo

\- LS513

\- SW1116

\- SW1417

\- SW48

\- LS174T



The resistant group includes:



\- LS411N

\- HCT116

\- HCT15

\- SW480

\- SW948

\- CACO2

\- DLD1

\- One additional resistant cell line as specified in the original GEO record.



The exact cell-line/sample mapping should be retained from the original GEO sample metadata during any reanalysis.



\### Suitability and limitations



GSE30011 is highly relevant to oxaliplatin-resistance research because it compares sensitive and resistant colorectal cancer cell lines.



It complements GSE42387 and can be used as an independent dataset for investigating resistance-associated gene-expression patterns.



However, it uses GPL2006, which differs from the GPL570 platform in GSE15372 and GPL16297 in GSE42387.



The dataset uses normalized log2 ratios against a common RNA reference rather than ordinary expression intensities. These values must not be treated as directly equivalent to the expression measurements in GSE15372.



The RNA-reference and dye-swap design also means that the 56 microarray slides should not be interpreted as 56 independent biological samples.



For analysis, retain cell-line sensitivity classification and treatment status. Do not merge the expression matrix directly with other GEO datasets.



\### Sources



\- NCBI GEO: GSE30011

\- Li et al. (2024), Upregulated lncRNA PRNT promotes progression and oxaliplatin resistance of colorectal cancer cells by regulating HIPK2 transcription.

## GSE30011 — Genome-wide transcriptomic profiling of oxaliplatin response



\- GEO accession: GSE30011

\- GEO link: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE30011

\- Organism: Homo sapiens

\- Cancer type: Colorectal cancer

\- Platform: GPL2006 — Human 19K oligo array

\- Total GEO samples: 28

\- Cell lines: 14 colorectal cancer cell lines

\- Sensitive cell lines: LoVo, LS513, SW1116, SW1417, SW48 and LS174T

\- Resistant cell lines: LS411N, HCT116, HCT15, SW480, SW948, CACO2, DLD1 and HT29

\- Treatment: Oxaliplatin (OXA)

\- Experimental conditions: Untreated control and oxaliplatin-treated samples for each cell line

\- Array design: RNA-reference and dye-swap microarray

\- Total slides: 56

\- Normalization: LOWESS and dye-swap correction

\- Expression measurement: Normalized log2 ratios against a common RNA reference

\- Raw data: GSE30011\_RAW.tar



\### Sample groups



| Condition | GEO sample IDs |

|---|---|

| Control | GSM742775–GSM742788 |

| Oxaliplatin-treated | GSM742789–GSM742802 |



Each cell line was assessed for oxaliplatin sensitivity using an IC50 assay. The experimental design includes six sensitive and eight resistant cell lines.



The 56 slides represent the RNA-reference and dye-swap array design, not 56 independent biological samples.



\### Suitability and limitations



GSE30011 is highly relevant to oxaliplatin-resistance research because it investigates expression changes in sensitive and resistant colorectal cancer cell lines.



It complements GSE42387 and can be used for independent comparison of resistance-associated genes and pathways.



However, it uses GPL2006, which differs from the GPL570 platform used in GSE15372 and GPL16297 used in GSE42387.



Its expression measurements are normalized log2 ratios against a common RNA reference, rather than ordinary log2 expression intensities. Therefore, its expression values must not be directly merged with other datasets.



The RNA-reference and dye-swap design must also be considered during analysis.



\### Recommended use



Use GSE30011 as an independent oxaliplatin-response and resistance dataset. Preserve cell-line sensitivity and treatment status as separate experimental variables.



Do not merge its expression matrix directly with GSE15372 or GSE42387.



\### Sources



\- NCBI GEO: GSE30011

\- NCBI GEO sample records: GSM742775–GSM742802

## GSE48244 — Cisplatin-surviving lung cancer cells



\- GEO accession: GSE48244

\- GEO link: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE48244

\- Organism: Homo sapiens

\- Cancer type: Non-small-cell lung cancer (NSCLC)

\- Cell line: U1810

\- Platform: GPL6244 — Affymetrix Human Gene 1.0 ST Array

\- Total samples: 6

\- Experiment type: Expression profiling by microarray

\- Treatment: Cisplatin

\- Exposure duration: One-hour cisplatin pulse

\- Post-treatment period: Nine days

\- Biological replicates: Three experiments per condition

\- Raw data: GSE48244\_RAW.tar containing Affymetrix CEL files

\- Processed expression data: Available in GEO sample tables



\### Sample groups



| Experimental group | GEO sample IDs | Replicates |

|---|---|---|

| Untreated U1810 cells | GSM1173257–GSM1173259 | 3 |

| Cisplatin-treated surviving cells | GSM1173260–GSM1173262 | 3 |



\### Experimental design



U1810 NSCLC cells were sparsely seeded for a clonogenic survival assay.



The cells were either left untreated or exposed to cisplatin for one hour. Following treatment, cells were maintained for nine days to examine long-term survival effects.



Gene-expression profiles were then obtained from the untreated and cisplatin-surviving groups.



\### Suitability and limitations



GSE48244 is suitable for studying persistent gene-expression changes associated with cisplatin-surviving lung cancer cells.



It uses GPL6244, the same Affymetrix Human Gene 1.0 ST platform used by GSE47856.



However, it has only one cell line and three replicates per condition. It does not provide a direct comparison between established parental cisplatin-sensitive and acquired-resistant cell lines.



The experimental design represents survival after a short cisplatin pulse, rather than a stable acquired-resistance model.



\### Recommended use



Use GSE48244 as an independent comparison dataset for cisplatin-survival-associated genes and pathways in lung cancer.



It may help assess whether selected cisplatin-response regulatory patterns are observed in another cancer type.



Do not merge it directly with GSE15372 because the cancer type, cell line and experimental design differ.



\### Sources



\- NCBI GEO: GSE48244

\- NCBI GEO sample records: GSM1173257–GSM1173262

## Final GEO Dataset Audit — Verification Checklist

The five candidate GEO datasets were reviewed for their experimental design, platform, sample groups, treatment conditions, expression-data availability and suitability for separate analysis or external validation.

| GEO accession | Drug | Cancer type | Platform and sample annotations | Suitability |
|---|---|---|---|---|
| GSE47856 | Cisplatin | Ovarian cancer | GPL6244; sample groups and treatment design documented | Independent acute-response comparison |
| GSE13525 | Carboplatin | Ovarian cancer | GPL570; time-dependent treatment and control groups documented | Separate platinum-response analysis |
| GSE42387 | Oxaliplatin | Colorectal cancer | GPL16297; parental, oxaliplatin-resistant and SN-38-resistant groups documented | Acquired resistance comparison |
| GSE30011 | Oxaliplatin | Colorectal cancer | GPL2006; sensitive and resistant cell-line groups documented | Independent resistance comparison |
| GSE48244 | Cisplatin | Lung cancer | GPL6244; untreated and cisplatin-surviving groups documented | Independent survival-response comparison |

### Final verification requirements

Before using these datasets in downstream analysis:

1. Verify every GSM accession and its sample description against the original NCBI GEO record.
2. Confirm the platform accession and annotation version.
3. Confirm treatment concentration, exposure duration and biological replicate information from the original experimental description.
4. Verify whether the available expression data are raw or processed.
5. Record the expression measurement type and normalization method.
6. Preserve the original experimental groups and avoid combining biologically different conditions.
7. Analyse datasets from different platforms independently unless a justified cross-platform integration method is used.

### Final interpretation

GSE42387 and GSE30011 are particularly relevant to acquired oxaliplatin resistance. GSE47856, GSE13525 and GSE48244 provide complementary information about platinum-drug response and survival.

The five datasets are intended for separate analysis or carefully designed external validation. Their expression values should not be directly merged with the primary GSE15372 expression matrix.

**Verification status:** Dataset-level review documented. Final accession-by-accession sample annotation and protocol verification must be completed before publication or final presentation.

