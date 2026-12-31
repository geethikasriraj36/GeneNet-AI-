
"""Aggregate uniquely mapped probes into gene-level expression values.

Only probes with exactly one valid Entrez Gene ID are retained.
Multiple probes mapping to the same Entrez ID are combined
using the median expression value for each sample.
"""

import csv
import statistics
from collections import defaultdict
from pathlib import Path

EXPRESSION_FILE = Path("data/processed/GSE15372_log2_expression.csv")
MAPPING_FILE = Path("data/processed/GSE15372_probe_gene_mapping.csv")

OUTPUT_FILE = Path("data/processed/GSE15372_gene_expression.csv")
EXCLUSION_FILE = Path("data/processed/GSE15372_probe_exclusion_report.csv")


def main():
    # Load probe-to-gene annotations.
    with MAPPING_FILE.open(
        "r", newline="", encoding="utf-8"
    ) as file:
        mapping_rows = list(csv.DictReader(file))

    # Load probe-level expression matrix.
    with EXPRESSION_FILE.open(
        "r", newline="", encoding="utf-8"
    ) as file:
        reader = csv.DictReader(file)
        sample_columns = reader.fieldnames[1:]
        expression = {
            row["ID_REF"]: [float(row[s]) for s in sample_columns]
            for row in reader
        }

    gene_values = defaultdict(list)
    exclusions = []

    for row in mapping_rows:
        probe_id = row["probe_id"]
        entrez_id = row["entrez_id"].strip()

        if probe_id not in expression:
            raise ValueError(f"Probe missing from expression matrix: {probe_id}")

        if entrez_id in {"", "---", "NA"}:
            exclusions.append([probe_id, "missing_entrez_id"])
            continue

        if "///" in entrez_id:
            exclusions.append([probe_id, "multiple_entrez_ids"])
            continue

        if not entrez_id.isdigit():
            exclusions.append([probe_id, "invalid_entrez_id"])
            continue

        gene_values[entrez_id].append(expression[probe_id])

    # Calculate median expression for each gene and sample.
    gene_rows = []

    for entrez_id in sorted(gene_values, key=int):
        probe_values = gene_values[entrez_id]

        medians = [
            statistics.median(values)
            for values in zip(*probe_values)
        ]

        gene_rows.append([entrez_id] + medians)

    # Save gene-level expression matrix.
    with OUTPUT_FILE.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.writer(file)
        writer.writerow(["Entrez_ID"] + sample_columns)
        writer.writerows(gene_rows)

    # Save excluded probe report.
    with EXCLUSION_FILE.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.writer(file)
        writer.writerow(["probe_id", "exclusion_reason"])
        writer.writerows(exclusions)

    print("Gene-level aggregation completed.")
    print("Total probes:", len(mapping_rows))
    print("Retained probes:", sum(len(v) for v in gene_values.values()))
    print("Unique genes:", len(gene_rows))
    print("Excluded probes:", len(exclusions))
    print("Output:", OUTPUT_FILE)
    print("Exclusion report:", EXCLUSION_FILE)


if __name__ == "__main__":
    main()
