
"""Map GSE15372 Affymetrix probes to GPL570 gene annotations."""

import csv
import gzip
from pathlib import Path

ANNOTATION_FILE = Path("data/reference/GPL570.annot.gz")
EXPRESSION_FILE = Path("data/processed/GSE15372_log2_expression.csv")
MAPPING_FILE = Path("data/processed/GSE15372_probe_gene_mapping.csv")


def load_annotations():
    annotations = {}

    with gzip.open(
        ANNOTATION_FILE, "rt", encoding="utf-8", errors="replace"
    ) as file:
        lines = iter(file)

        for line in lines:
            if line.strip() == "!platform_table_begin":
                break
        else:
            raise ValueError("GPL570 annotation table not found.")

        reader = csv.DictReader(lines, delimiter="\t")

        required = {"ID", "Gene symbol", "Gene ID"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("Required annotation columns are missing.")

        for row in reader:
            probe_id = (row.get("ID") or "").strip()
            if not probe_id:
                continue

            annotations[probe_id] = {
                "gene_symbol": (row.get("Gene symbol") or "").strip(),
                "entrez_id": (row.get("Gene ID") or "").strip(),
                "gene_title": (row.get("Gene title") or "").strip(),
            }

    return annotations


def main():
    annotations = load_annotations()

    with EXPRESSION_FILE.open(
        "r", newline="", encoding="utf-8"
    ) as file:
        reader = csv.DictReader(file)
        probe_ids = [row["ID_REF"] for row in reader]

    mapped = 0
    unmapped = 0
    missing_symbol = 0

    with MAPPING_FILE.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        fields = [
            "probe_id",
            "gene_symbol",
            "entrez_id",
            "gene_title",
            "mapping_status",
        ]
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        for probe_id in probe_ids:
            annotation = annotations.get(probe_id)

            if annotation is None:
                writer.writerow({
                    "probe_id": probe_id,
                    "gene_symbol": "",
                    "entrez_id": "",
                    "gene_title": "",
                    "mapping_status": "unmapped_probe",
                })
                unmapped += 1
                continue

            symbol = annotation["gene_symbol"]
            entrez = annotation["entrez_id"]

            if symbol in {"", "---", "NA"} and entrez in {"", "---", "NA"}:
                status = "missing_gene_annotation"
                missing_symbol += 1
            else:
                status = "mapped"
                mapped += 1

            writer.writerow({
                "probe_id": probe_id,
                "gene_symbol": symbol,
                "entrez_id": entrez,
                "gene_title": annotation["gene_title"],
                "mapping_status": status,
            })

    print("Probe-to-gene mapping completed.")
    print("Expression probes:", len(probe_ids))
    print("Mapped:", mapped)
    print("Unmapped:", unmapped)
    print("Missing gene annotation:", missing_symbol)
    print("Annotation records:", len(annotations))
    print("Output:", MAPPING_FILE)


if __name__ == "__main__":
    main()
