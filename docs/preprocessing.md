\# GeneNet-AI: Gene Expression Data Preprocessing



\## 1. Dataset Information



\- \*\*Dataset:\*\* GSE15372

\- \*\*Source:\*\* NCBI Gene Expression Omnibus (GEO)

\- \*\*Organism:\*\* \*Homo sapiens\*

\- \*\*Platform:\*\* GPL570 – Affymetrix Human Genome U133 Plus 2.0 Array

\- \*\*Biological system:\*\* Ovarian cancer cell lines

\- \*\*Conditions:\*\* Cisplatin-sensitive parental A2780 and cisplatin-resistant Round5 A2780

\- \*\*Total samples:\*\* 10

\- \*\*Sensitive samples:\*\* GSM385721–GSM385725

\- \*\*Resistant samples:\*\* GSM385726–GSM385730



\## 2. Raw Data Acquisition



The GSE15372 Series Matrix file was downloaded from NCBI GEO.



Input file:



`data/raw/GSE15372/GSE15372\_series\_matrix.txt.gz`



The dataset contains 54,675 Affymetrix probe sets and 10 sample expression columns.



The original expression values had already undergone MAS 5.0 global scaling, with the trimmed median target intensity set to 1000.



\## 3. Sample Metadata Preparation



A sample metadata file was prepared containing:



\- Sample ID

\- Sample title

\- Cell line

\- Experimental condition

\- Biological replicate

\- GI50 value

\- Organism

\- Platform



Output:



`data/processed/GSE15372\_sample\_metadata.csv`



\## 4. Expression Data Preprocessing



The expression matrix was extracted from the compressed Series Matrix file using Python.



A logarithmic transformation was applied:



\\\[

X\_{\\text{transformed}}=\\log\_2(X)

\\]



Since all original expression values were positive, no pseudocount was required.



No additional normalization was performed because the original data had already undergone MAS 5.0 global scaling.



Output:



`data/processed/GSE15372\_log2\_expression.csv`



\### Preprocessing validation



\- Samples: 10

\- Probe sets: 54,675

\- Duplicate probe IDs: 0

\- Missing values: 0

\- Non-finite values: 0



\## 5. Probe-to-Gene Mapping



The official GPL570 platform annotation file was used to map Affymetrix probe IDs to gene symbols and Entrez Gene IDs.



Annotation file:



`data/reference/GPL570.annot.gz`



Mapping output:



`data/processed/GSE15372\_probe\_gene\_mapping.csv`



\### Mapping results



| Category | Count |

|---|---:|

| Total expression probes | 54,675 |

| Probes with at least one gene annotation | 45,118 |

| Probes without usable gene annotation | 9,557 |

| Probes with multiple Entrez IDs | 2,214 |

| Probes with a single Entrez ID | 42,904 |



A probe containing multiple Entrez IDs separated by `///` was treated as ambiguous.



\## 6. Gene-Level Expression Aggregation



For the primary gene-level expression matrix:



1\. Probes with exactly one valid Entrez Gene ID were retained.

2\. Probes with missing Entrez IDs were excluded.

3\. Probes with multiple Entrez IDs were excluded to avoid arbitrary gene assignment.

4\. When multiple probes mapped to the same Entrez Gene ID, their expression values were aggregated using the median independently for each sample.



The aggregation formula was:



\\\[

E\_{g,s}=\\operatorname{median}(X\_{p\_1,s},X\_{p\_2,s},\\ldots,X\_{p\_n,s})

\\]



Where:



\- \\(E\_{g,s}\\) is the aggregated expression of gene \\(g\\) in sample \\(s\\).

\- \\(X\_{p\_i,s}\\) is the expression of probe \\(p\_i\\) in sample \\(s\\).

\- \\(n\\) is the number of probes mapped to that gene.



\### Output files



\- Gene-level expression matrix: `data/processed/GSE15372\_gene\_expression.csv`

\- Excluded probe report: `data/processed/GSE15372\_probe\_exclusion\_report.csv`



\### Aggregation results



| Metric | Count |

|---|---:|

| Total probes | 54,675 |

| Retained probes | 42,904 |

| Unique Entrez genes | 20,848 |

| Excluded probes | 11,771 |

| Missing Entrez IDs | 9,557 |

| Multiple Entrez IDs | 2,214 |



\## 7. Final Matrix Validation



The final gene-level matrix was validated using Python.



| Validation | Result |

|---|---:|

| Unique gene IDs | 20,848 |

| Duplicate gene IDs | 0 |

| Sample columns | 10 |

| Missing/non-finite expression values | 0 |

| All rows contain 10 sample values | Yes |

| Minimum expression | -2.3219 |

| Maximum expression | 18.4949 |



The negative minimum is valid because logarithmic transformation can produce negative values when the original expression value is between 0 and 1.



\## 8. Python Scripts



The following scripts implement the preprocessing workflow:



\- `preprocessing/process\_expression.py` – extracts and log2-transforms the expression matrix.

\- `preprocessing/map\_probes\_to\_genes.py` – maps probe IDs to GPL570 gene annotations.

\- `preprocessing/aggregate\_gene\_expression.py` – filters ambiguous mappings and generates the gene-level matrix.



\## 9. Reproducibility



Run the scripts from the project root directory in this order:



```bash

python preprocessing/process\_expression.py

python preprocessing/map\_probes\_to\_genes.py

python preprocessing/aggregate\_gene\_expression.py

```



The generated files are stored under `data/processed/`.



\## 10. Limitations and Considerations



\- The dataset is based on an Affymetrix microarray platform, not RNA sequencing.

\- Expression values were already MAS 5.0 globally scaled before the additional log2 transformation.

\- Ambiguous probes were excluded from the primary gene-level matrix.

\- Probes without usable Entrez Gene IDs were excluded.

\- Median aggregation reduces multiple probe measurements to one expression value per gene and sample.

\- The final matrix represents 20,848 uniquely identified genes across 10 samples.



This processed gene-level expression matrix provides the input for downstream differential expression analysis and gene regulatory network construction.


##  11. TRRUST Human Regulatory Network Preprocessing

### Source

- Database: TRRUST v2
- Organism: Homo sapiens
- Raw file: `data/reference/trrust_rawdata.human.tsv`
- Processed file: `data/processed/trrust_human_processed.tsv`
- Network source: https://www.grnpedia.org/trrust/

### Processing

The raw TRRUST dataset contains 9,396 regulatory interaction records.

The preprocessing script `preprocessing/process_trrust.py`:

- Validates the four input columns.
- Preserves Activation, Repression, and Unknown regulatory modes.
- Consolidates exact duplicate TF-target-regulation records.
- Retains distinct PubMed references.
- Records the number of original records represented by each processed record.

Results:
- Original records: 9,396
- Processed records: 9,384
- Exact duplicate records consolidated: 12

### Entrez ID mapping

The script `preprocessing/map_trrust_to_entrez.py` maps gene symbols to Entrez Gene IDs using GPL570 annotation.

Only unambiguous symbol-to-Entrez mappings are accepted. Interactions are retained only when both genes occur in the GSE15372 gene expression matrix.

Output:
- `data/processed/trrust_human_entrez.tsv`
- `data/processed/trrust_mapping_exclusions.tsv`

Mapping results:

| Metric | Count |
|---|---:|
| Original processed interactions | 9,384 |
| Mapped interactions | 8,982 |
| Excluded interactions | 402 |
| Unique mapped TFs | 761 |
| Unique mapped targets | 2,372 |

Exclusion reasons:

| Reason | Count |
|---|---:|
| Target not in expression matrix | 228 |
| TF not in expression matrix | 104 |
| Ambiguous or missing annotation | 70 |

The mapped network contains:
- Activation: 3,011
- Repression: 1,850
- Unknown: 4,121

All mapped TF and target IDs were verified against the expression matrix. No missing PubMed references or gene symbols were found.

The mapped network preserves conflicting regulatory modes as separate interactions rather than forcing a single regulatory direction.

### Interpretation and limitations

TRRUST represents literature-curated regulatory relationships, not experimentally confirmed interactions in the specific GSE15372 ovarian cancer cell-line experiment.

The mapped network is therefore used as a reference regulatory network for downstream integration and analysis. Excluded interactions are not necessarily biologically irrelevant; they are outside the current expression dataset or lack an unambiguous annotation.

### TRRUST database version and download information

- Database: TRRUST
- Version: TRRUST v2
- Species: Homo sapiens
- Downloaded file: `trrust_rawdata.human.tsv`
- Download date: 2026-12-31
- Download source: https://www.grnpedia.org/trrust/data/trrust_rawdata.human.tsv
- Official database page: https://www.grnpedia.org/trrust/
- Database publication: Han et al. (2018), Nucleic Acids Research.
- DOI: https://doi.org/10.1093/nar/gkx1013

TRRUST v2 is a manually curated human and mouse transcriptional regulatory network database. It provides transcription-factor-to-target-gene interactions, regulatory modes and supporting literature evidence.

The downloaded human network was retained as the raw reference file. Duplicate records were consolidated during preprocessing while preserving different reported regulatory modes and supporting PubMed references.

The downloaded snapshot contained 9,396 source records. The processed network contained 9,384 unique TF-target-regulation records after consolidation of exact duplicate records.

The processing statistics describe the downloaded file and should not be confused with the interaction totals displayed on the current TRRUST website.

### Expression–TRRUST overlap validation

The final GSE15372 gene-expression matrix was compared with the Entrez-mapped human TRRUST v2 network.

Validation results:

- Expression matrix genes: 20,848
- Unique transcription factor genes: 761
- Unique target genes: 2,372
- Unique TRRUST network genes: 2,724
- Shared expression–network genes: 2,724
- Expression genes represented in the network: 13.07%
- TRRUST network genes represented in the expression matrix: 100%

All unique genes in the mapped TRRUST network were found in the GSE15372 expression matrix.

This confirms gene-identifier compatibility between the primary expression dataset and the mapped regulatory network. It does not demonstrate that every curated regulatory interaction is experimentally active.