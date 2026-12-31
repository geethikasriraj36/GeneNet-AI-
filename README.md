# \# GeneNet-AI: AI-Driven Gene Regulatory Network Analysis for Understanding Chemotherapy Resistance

# 

# \## Overview

# 

# \*\*GeneNet-AI\*\* is a computational biology project that aims to investigate the molecular mechanisms associated with chemotherapy resistance in cancer using gene expression data, transcriptional regulatory networks, and artificial intelligence.

# 

# The project integrates publicly available gene expression datasets from the NCBI Gene Expression Omnibus (GEO) with curated transcription factor–target gene interactions from TRRUST.

# 

# The primary focus is understanding how gene expression patterns and regulatory relationships differ between chemotherapy-sensitive and chemotherapy-resistant cancer cells.

# 

# The initial study focuses on \*\*cisplatin resistance in ovarian cancer\*\*, using the GSE15372 dataset.

# 

# \## Problem Statement

# 

# Chemotherapy resistance is a major challenge in cancer treatment. Cancer cells can develop molecular adaptations that reduce their sensitivity to anticancer drugs.

# 

# Although gene expression datasets provide information about changes in gene activity, studying individual genes alone may not reveal the regulatory mechanisms responsible for resistance.

# 

# GeneNet-AI aims to integrate gene expression profiles with transcription factor regulatory networks to identify potentially important genes, regulatory relationships, and molecular pathways associated with chemotherapy resistance.

# 

# \## Objectives

# 

# 1\. Collect and audit publicly available cancer gene expression datasets from NCBI GEO.

# 2\. Preprocess gene expression data and prepare consistent gene identifiers.

# 3\. Construct a gene-level expression matrix.

# 4\. Integrate expression data with the TRRUST human transcriptional regulatory network.

# 5\. Identify candidate genes and regulatory relationships associated with chemotherapy resistance.

# 6\. Apply computational and AI-based approaches for downstream gene regulatory network analysis.

# 7\. Explore potential molecular biomarkers and pathways associated with platinum-based chemotherapy resistance.

# 

# \## Project Dataset

# 

# \### Primary Dataset: GSE15372

# 

# Source: \[NCBI GEO – GSE15372](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE15372)

# 

# | Attribute | Details |

# |---|---|

# | Organism | Homo sapiens |

# | Cancer type | Ovarian cancer |

# | Cell line | A2780 |

# | Platform | GPL570 |

# | Technology | Affymetrix Microarray |

# | Total samples | 10 |

# | Sensitive samples | 5 |

# | Resistant samples | 5 |

# | Drug | Cisplatin |

# 

# \*\*Experimental groups:\*\*

# 

# \- Cisplatin-sensitive: Parental A2780 cells.

# \- Cisplatin-resistant: Round5 A2780 cells.

# 

# The dataset provides an opportunity to investigate differences in gene expression between sensitive and resistant ovarian cancer cell models.

# 

# \### Additional GEO Datasets Audited

# 

# The following datasets have been investigated as potential independent datasets for further analysis and validation.

# 

# | GEO ID | Cancer type | Drug / Focus | Samples |

# |---|---|---|---:|

# | GSE47856 | Ovarian | Cisplatin response | 171 |

# | GSE13525 | Ovarian | Carboplatin response | 12 |

# | GSE42387 | Colorectal | Oxaliplatin / SN-38 resistance | 27 |

# | GSE30011 | Colon | Oxaliplatin sensitivity | 28 |

# | GSE48244 | Lung | Cisplatin-surviving cells | 6 |

# 

# These datasets have different experimental designs, platforms, and biological conditions. They will therefore be analysed independently before considering cross-dataset validation.

# 

# Detailed information is available in `docs/dataset\_audit.md`.

# 

# \## Regulatory Network Database

# 

# \*\*TRRUST v2 – Human Transcriptional Regulatory Network\*\*

# 

# Source: \[TRRUST Database](https://www.grnpedia.org/trrust/)

# 

# TRRUST is a manually curated database containing transcription factor–target gene regulatory relationships supported by published literature.

# 

# It provides:

# \- Transcription factor (TF) symbols.

# \- Target gene symbols.

# \- Regulatory modes (Activation, Repression, Unknown).

# \- Supporting PubMed references.

# 

# The human TRRUST network is integrated with the GSE15372 expression dataset using Entrez Gene identifiers.

# 

# \## Methodology

# 

# The initial project workflow consists of the following stages:

# 

# 1\. \*\*Dataset collection:\*\* Obtain gene expression data and associated sample metadata from NCBI GEO.

# 2\. \*\*Expression preprocessing:\*\* Extract the expression matrix and apply log2 transformation.

# 3\. \*\*Probe-to-gene mapping:\*\* Map Affymetrix GPL570 probe identifiers to gene symbols and Entrez Gene IDs.

# 4\. \*\*Gene-level aggregation:\*\* Retain unambiguous gene mappings and aggregate multiple probes belonging to the same gene using median expression.

# 5\. \*\*TRRUST preprocessing:\*\* Validate regulatory interactions, consolidate exact duplicate records, and preserve regulatory modes and PubMed references.

# 6\. \*\*Gene identifier harmonisation:\*\* Map TRRUST transcription factors and target genes to Entrez Gene IDs.

# 7\. \*\*Network integration:\*\* Retain regulatory interactions whose genes are represented in the expression matrix.

# 8\. \*\*Downstream analysis:\*\* Use the integrated data for differential expression analysis, regulatory network analysis, and AI-based investigation.

# 

# \## Current Preprocessing Results

# 

# \### GSE15372 Expression Processing

# 

# | Parameter | Result |

# |---|---:|

# | Total samples | 10 |

# | Original probe sets | 54,675 |

# | Probes with at least one gene annotation | 45,118 |

# | Probes with a single Entrez ID | 42,904 |

# | Probes with multiple Entrez IDs | 2,214 |

# | Probes without usable annotation | 9,557 |

# | Unique genes in final matrix | 20,848 |

# | Duplicate gene IDs | 0 |

# | Missing / non-finite expression values | 0 |

# 

# Expression values were already MAS 5.0 globally scaled in the source dataset. A log2 transformation was applied without performing additional normalization.

# 

# Ambiguous probe mappings were excluded, and multiple probes mapping to the same Entrez Gene ID were aggregated using the median.

# 

# \### TRRUST Processing

# 

# | Parameter | Result |

# |---|---:|

# | Original TRRUST records | 9,396 |

# | Processed interactions | 9,384 |

# | Duplicate records consolidated | 12 |

# | Successfully mapped interactions | 8,982 |

# | Excluded interactions | 402 |

# | Unique transcription factors | 761 |

# | Unique target genes | 2,372 |

# 

# The mapped regulatory interactions preserve Activation, Repression, and Unknown regulatory modes.

# 

# \### Expression–TRRUST Integration

# 

# | Parameter | Result |

# |---|---:|

# | Genes in expression matrix | 20,848 |

# | Unique genes in TRRUST network | 2,724 |

# | Shared genes | 2,724 |

# | Expression genes represented in network | 13.07% |

# | TRRUST genes represented in expression matrix | 100% |

# 

# All unique genes in the mapped TRRUST network are represented in the GSE15372 gene expression matrix.

# 

# This confirms identifier compatibility for the integrated reference network. It does not establish that every curated interaction is experimentally active in the ovarian cancer model.

# 

# \## Repository Structure

# 

# ```text

# GeneNet-AI/

# │

# ├── README.md

# │

# ├── data/

# │   ├── raw/

# │   │   └── GSE15372/

# │   │       └── GSE15372\_series\_matrix.txt.gz

# │   │

# │   ├── processed/

# │   │   ├── GSE15372\_log2\_expression.csv

# │   │   ├── GSE15372\_gene\_expression.csv

# │   │   ├── GSE15372\_probe\_gene\_mapping.csv

# │   │   ├── GSE15372\_probe\_exclusion\_report.csv

# │   │   ├── GSE15372\_sample\_metadata.csv

# │   │   ├── trrust\_human\_processed.tsv

# │   │   ├── trrust\_human\_entrez.tsv

# │   │   └── trrust\_mapping\_exclusions.tsv

# │   │

# │   └── reference/

# │       ├── GPL570.annot.gz

# │       ├── trrust\_rawdata.human.tsv

# │       └── trrust\_network.csv

# │

# ├── preprocessing/

# │   ├── process\_expression.py

# │   ├── map\_probes\_to\_genes.py

# │   ├── aggregate\_gene\_expression.py

# │   ├── process\_trrust.py

# │   └── map\_trrust\_to\_entrez.py

# │

# └── docs/

# &#x20;   ├── dataset\_audit.md

# &#x20;   ├── data\_dictionary.md

# &#x20;   └── preprocessing.md

# ```

# 

# \## Technologies Used

# 

# \- \*\*Python\*\* – Data processing and computational analysis.

# \- \*\*Pandas / CSV processing\*\* – Structured biological data handling.

# \- \*\*NCBI GEO\*\* – Public gene expression datasets.

# \- \*\*TRRUST v2\*\* – Transcriptional regulatory network reference.

# \- \*\*Affymetrix GPL570\*\* – Microarray platform annotation.

# \- \*\*Entrez Gene IDs\*\* – Gene identifier harmonisation.

# \- \*\*Git and GitHub\*\* – Version control and collaborative development.

# 

# The current preprocessing scripts use Python's standard library. Additional packages may be introduced for downstream statistical and machine learning analysis.

# 

# \## Running the Preprocessing Pipeline

# 

# Run the following commands from the project root directory.

# 

# \### Step 1: Process gene expression data

# 

# ```bash

# python preprocessing/process\_expression.py

# ```

# 

# \### Step 2: Map probes to genes

# 

# ```bash

# python preprocessing/map\_probes\_to\_genes.py

# ```

# 

# \### Step 3: Generate gene-level expression matrix

# 

# ```bash

# python preprocessing/aggregate\_gene\_expression.py

# ```

# 

# \### Step 4: Process TRRUST regulatory interactions

# 

# ```bash

# python preprocessing/process\_trrust.py

# ```

# 

# \### Step 5: Map TRRUST genes to Entrez IDs

# 

# ```bash

# python preprocessing/map\_trrust\_to\_entrez.py

# ```

# 

# The processed files are generated under `data/processed/`.

# 

# The required raw GEO and reference annotation files must be present in their respective directories before running the pipeline.

# 

# \## Documentation

# 

# Additional project documentation:

# 

# \- `docs/dataset\_audit.md` – Primary and additional GEO dataset investigation.

# \- `docs/data\_dictionary.md` – Description of processed data files and their columns.

# \- `docs/preprocessing.md` – Detailed preprocessing procedures, validation statistics, and integration results.

# 

# \## Current Project Status

# 

# \*\*Completed:\*\*

# \- Primary GEO dataset identification and metadata preparation.

# \- Additional GEO dataset investigation and audit documentation.

# \- GSE15372 expression matrix extraction and log2 transformation.

# \- GPL570 probe-to-gene mapping.

# \- Gene-level expression aggregation and validation.

# \- Human TRRUST v2 regulatory network preprocessing.

# \- TRRUST-to-Entrez identifier mapping.

# \- Expression–TRRUST gene overlap validation.

# \- Preprocessing documentation and data dictionary.

# 

# \*\*Next stages:\*\*

# \- Differential gene expression analysis.

# \- Identification of candidate resistance-associated genes.

# \- Integration of gene expression changes with transcription factor regulatory relationships.

# \- Gene regulatory network construction and analysis.

# \- AI/ML-based analysis of resistance-associated patterns.

# \- Biological interpretation and validation using additional GEO datasets.

# 

# \## Limitations

# 

# \- The primary dataset uses microarray technology rather than RNA sequencing.

# \- The initial analysis focuses on one ovarian cancer cell-line model.

# \- Different GEO datasets use different experimental platforms and treatment conditions.

# \- TRRUST interactions are literature-curated reference relationships and are not necessarily active in the specific experimental model.

# \- Further statistical analysis and independent biological validation are required before proposing biomarkers or therapeutic targets.

# 

# \## References

# 

# 1\. Edgar R, Domrachev M, Lash AE. Gene Expression Omnibus: NCBI gene expression and hybridization array data repository. \*Nucleic Acids Research\* (2002).

# &#x20;  https://doi.org/10.1093/nar/30.1.207

# 

# 2\. Han H, Cho JW, Lee S, et al. TRRUST v2: an expanded reference database of human and mouse transcriptional regulatory interactions. \*Nucleic Acids Research\* (2018).

# &#x20;  https://doi.org/10.1093/nar/gkx1013

# 

# 3\. NCBI Gene Expression Omnibus.

# &#x20;  https://www.ncbi.nlm.nih.gov/geo/

# 

# 4\. TRRUST Database.

# &#x20;  https://www.grnpedia.org/trrust/

# 

# \---

# 

# \## Project

# 

# \*\*GeneNet-AI\*\*

# 

# \*Integrating Gene Expression and Transcriptional Regulatory Networks to Investigate Chemotherapy Resistance.\*

# 



