\# GeneNet-AI — Data Dictionary



\## 1. Project data overview



GeneNet-AI uses gene-expression data and a curated transcriptional regulatory network to investigate gene-regulatory patterns associated with chemotherapy response and resistance.



The primary expression dataset is GSE15372. The reference regulatory network is derived from human TRRUST v2.



Additional GEO datasets are documented separately for potential external validation and comparative analysis.



\## 2. Primary expression dataset



\### File



`data/processed/GSE15372\_gene\_expression.csv`



\### Description



The file contains a gene-level expression matrix obtained from the GSE15372 Affymetrix microarray dataset.



\- Organism: Homo sapiens

\- Cancer type: Ovarian cancer

\- Cell line: A2780

\- Experimental groups: Cisplatin-sensitive parental and acquired cisplatin-resistant cells

\- Platform: GPL570 — Affymetrix Human Genome U133 Plus 2.0 Array

\- Number of genes: 20,848

\- Number of samples: 10



\### Expression matrix structure



| Column | Description |

|---|---|

| `Entrez\_Gene\_ID` | Unique NCBI Entrez Gene identifier for each gene |

| `GSM385721`–`GSM385725` | Expression values for cisplatin-sensitive samples |

| `GSM385726`–`GSM385730` | Expression values for cisplatin-resistant samples |



Each row represents one gene, and each sample column contains the expression measurement for that gene in the corresponding sample.



\### Experimental groups



| Group | Sample IDs | Number of samples |

|---|---|---:|

| Cisplatin-sensitive | GSM385721–GSM385725 | 5 |

| Cisplatin-resistant | GSM385726–GSM385730 | 5 |



\### Expression measurement and units



The original GSE15372 expression values were generated using MAS 5.0 global scaling with a target intensity of 1000.



The values were transformed using:



`log2(expression value)`



No pseudocount was required because all original expression values were positive.



The resulting expression values are log2-transformed microarray signal intensities. They are not RNA-seq read counts, TPM or FPKM.



\### Gene identifiers



The final matrix uses NCBI Entrez Gene IDs as gene identifiers.



Probe identifiers from the original Affymetrix platform were mapped using the GPL570 annotation file.



Only probes with exactly one valid Entrez Gene ID were retained for gene-level aggregation.



When multiple probes mapped to the same Entrez Gene ID, their expression values were aggregated using the median.



Probes with missing or ambiguous Entrez Gene IDs were excluded from the primary gene-level matrix.



\## 3. Sample metadata



\### File



`data/processed/GSE15372\_sample\_metadata.csv`



This file stores the experimental information associated with each GEO sample.



Important fields include:



\- GEO sample accession (GSM ID)

\- Cell line

\- Cancer type

\- Organism

\- Drug-response group

\- Cisplatin sensitivity status

\- Experimental condition



The metadata links each expression-matrix sample column to its biological experimental group.



The sample accession must match the corresponding expression-matrix column.



\## 4. Probe-to-gene mapping



\### File



`data/processed/GSE15372\_probe\_gene\_mapping.csv`



This file records the mapping between Affymetrix probe identifiers and gene identifiers.



Important fields include:



\- Probe ID

\- Gene symbol

\- Entrez Gene ID



Mapping decisions:



1\. Probes with one valid Entrez Gene ID were retained.

2\. Probes with no usable Entrez Gene ID were excluded.

3\. Probes mapping to multiple Entrez Gene IDs were excluded to avoid arbitrary assignment.

4\. Multiple valid probes mapping to the same gene were aggregated using the median.



\### Exclusion report



File:



`data/processed/GSE15372\_probe\_exclusion\_report.csv`



This report records probes excluded from gene-level aggregation and their exclusion reasons.



\- Missing Entrez Gene ID: 9,557 probes

\- Multiple Entrez Gene IDs: 2,214 probes

\- Total excluded probes: 11,771



\## 5. TRRUST regulatory network



\### Source



TRRUST v2 human transcriptional regulatory network.



Official source:



https://www.grnpedia.org/trrust/



Raw downloaded file:



`data/reference/trrust\_rawdata.human.tsv`



Processed gene-symbol network:



`data/processed/trrust\_human\_processed.tsv`



Entrez-mapped network:



`data/processed/trrust\_human\_entrez.tsv`



\### Network description



The network contains directed transcription-factor-to-target-gene regulatory relationships.



Important fields in the original TRRUST records:



| Field | Description |

|---|---|

| TF symbol | Gene symbol of the transcription factor |

| Target symbol | Gene symbol of the regulated target |

| Regulation | Mode of regulation |

| PubMed IDs | Literature references supporting the interaction |



The regulation field can contain:



\- Activation

\- Repression

\- Unknown



\### Processed network fields



The processed network retains the transcription factor, target gene, regulation mode and PubMed evidence.



Exact duplicate TF-target-regulation records were consolidated, with supporting PubMed references retained.



Interactions with different reported regulation modes were kept as separate records.



The `source\_record\_count` field records how many source records contributed to a consolidated interaction.



\### Entrez-mapped network



The mapped network contains standardized Entrez identifiers for the transcription factor and target gene, alongside their gene symbols and regulatory evidence.



The mapping was based on GPL570 annotation and restricted to genes present in the GSE15372 expression matrix.



\### Mapping exclusions



Interactions were excluded when:



\- The transcription factor was absent from the expression matrix.

\- The target gene was absent from the expression matrix.

\- A gene symbol had missing or ambiguous annotation.



The mapping exclusion report is:



`data/processed/trrust\_mapping\_exclusions.tsv`



\## 6. Additional GEO datasets



The following datasets are documented for separate analysis or external validation:



| GEO accession | Cancer type | Drug | Main experimental focus |

|---|---|---|---|

| GSE47856 | Ovarian cancer | Cisplatin | Acute cisplatin response |

| GSE13525 | Ovarian cancer | Carboplatin | Time-dependent drug response |

| GSE42387 | Colorectal cancer | Oxaliplatin | Acquired oxaliplatin resistance |

| GSE30011 | Colorectal cancer | Oxaliplatin | Sensitive versus resistant cell lines |

| GSE48244 | Lung cancer | Cisplatin | Cisplatin-surviving cells |



These datasets use different platforms and experimental designs. Their expression matrices should be processed and analysed separately.



\## 7. Data quality and validation



The primary GSE15372 gene-level expression matrix was validated for:



\- Unique Entrez Gene IDs.

\- Expected sample columns.

\- Missing values.

\- Non-finite expression values.

\- Consistent row lengths.

\- Correct sample count.



The final matrix contains 20,848 unique genes and 10 samples, with no missing or non-finite expression values.



The mapped TRRUST network was checked for:



\- Missing TF and target identifiers.

\- Duplicate mapped interactions.

\- Gene identifiers absent from the expression matrix.

\- Retention of regulation modes and PubMed evidence.



\## 8. Important interpretation notes



Expression values from different microarray platforms must not be assumed to be directly comparable.



GSE15372 is the primary dataset for the sensitive-versus-acquired-resistant ovarian cancer comparison.



Additional datasets provide independent biological contexts and should be used for separate analyses or carefully designed external validation.



TRRUST provides literature-curated regulatory relationships. These relationships are reference interactions and do not by themselves establish that a regulatory interaction is active in the experimental samples.



All exclusions and mapping decisions should be retained for reproducibility.

## 9. Deliverable filename mapping

The following files fulfil the functions specified in the original project allocation. The implementation uses more descriptive filenames than the initial proposed names.

| Originally specified | Implemented filename | Purpose |
|---|---|---|
| `data/processed/GSE15372_expression.csv` | `data/processed/GSE15372_gene_expression.csv` | Final gene-level expression matrix |
| `preprocessing/gene_mapping.py` | `preprocessing/map_probes_to_genes.py` | Maps GPL570 probes to gene identifiers |

The implemented files are retained to avoid breaking existing preprocessing scripts and downstream references. The alternative filenames are documented here for reproducibility and team hand-off.

## 10. Expression–TRRUST Gene Overlap

The processed GSE15372 gene-expression matrix was compared with the Entrez-mapped human TRRUST v2 regulatory network.

### Overlap statistics

| Measurement | Count |
|---|---:|
| Unique genes in GSE15372 expression matrix | 20,848 |
| Unique transcription factor genes | 761 |
| Unique target genes | 2,372 |
| Unique genes in TRRUST network | 2,724 |
| Genes shared between expression and TRRUST | 2,724 |

### Coverage

- Expression genes represented in the TRRUST network: 13.07%.
- TRRUST network genes represented in the expression matrix: 100%.

### Interpretation

All 2,724 unique genes represented in the mapped TRRUST network are present in the GSE15372 gene-expression matrix.

These genes represent 13.07% of the total 20,848 genes in the expression matrix.

The complete network-gene overlap is consistent with the mapping procedure, which retained regulatory interactions only when both transcription factor and target gene identifiers were represented in the expression matrix.

These statistics describe gene-level overlap and do not establish that every regulatory interaction is active in the experimental conditions.

