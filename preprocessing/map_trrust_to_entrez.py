
"""Map TRRUST gene symbols to Entrez IDs using GPL570 annotations."""

import csv
import gzip
from collections import defaultdict
from pathlib import Path

ANNOTATION_FILE = Path("data/reference/GPL570.annot.gz")
TRRUST_FILE = Path("data/processed/trrust_human_processed.tsv")
EXPRESSION_FILE = Path("data/processed/GSE15372_gene_expression.csv")

OUTPUT_FILE = Path("data/processed/trrust_human_entrez.tsv")
EXCLUSION_FILE = Path("data/processed/trrust_mapping_exclusions.tsv")


def load_symbol_mappings():
    candidates = defaultdict(set)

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

        for row in reader:
            symbols = (row.get("Gene symbol") or "").strip().split("///")
            entrez_ids = (row.get("Gene ID") or "").strip().split("///")

            if len(symbols) != len(entrez_ids):
                continue

            for symbol, entrez_id in zip(symbols, entrez_ids):
                symbol = symbol.strip()
                entrez_id = entrez_id.strip()

                if (
                    symbol not in {"", "---", "NA"}
                    and entrez_id.isdigit()
                ):
                    candidates[symbol].add(entrez_id)

    return {
        symbol: next(iter(ids))
        for symbol, ids in candidates.items()
        if len(ids) == 1
    }


def main():
    symbol_to_entrez = load_symbol_mappings()

    with EXPRESSION_FILE.open(
        "r", newline="", encoding="utf-8"
    ) as file:
        expression_genes = {
            row["Entrez_ID"] for row in csv.DictReader(file)
        }

    with TRRUST_FILE.open(
        "r", newline="", encoding="utf-8"
    ) as file:
        interactions = list(csv.DictReader(file, delimiter="\t"))

    mapped = []
    excluded = []

    for row in interactions:
        tf = row["tf_symbol"]
        target = row["target_symbol"]

        tf_id = symbol_to_entrez.get(tf)
        target_id = symbol_to_entrez.get(target)

        if tf_id is None or target_id is None:
            reason = "ambiguous_or_missing_annotation"
        elif tf_id not in expression_genes:
            reason = "tf_not_in_expression_matrix"
        elif target_id not in expression_genes:
            reason = "target_not_in_expression_matrix"
        else:
            mapped.append([
                tf_id,
                target_id,
                tf,
                target,
                row["regulation"],
                row["pubmed_ids"],
                row["source_record_count"],
            ])
            continue

        excluded.append([tf, target, reason])

    with OUTPUT_FILE.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.writer(file, delimiter="\t")
        writer.writerow([
            "tf_entrez_id",
            "target_entrez_id",
            "tf_symbol",
            "target_symbol",
            "regulation",
            "pubmed_ids",
            "source_record_count",
        ])
        writer.writerows(mapped)

    with EXCLUSION_FILE.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.writer(file, delimiter="\t")
        writer.writerow(["tf_symbol", "target_symbol", "exclusion_reason"])
        writer.writerows(excluded)

    print("TRRUST Entrez mapping completed.")
    print("Original interactions:", len(interactions))
    print("Mapped interactions:", len(mapped))
    print("Excluded interactions:", len(excluded))
    print("Unique mapped TFs:", len({r[0] for r in mapped}))
    print("Unique mapped targets:", len({r[1] for r in mapped}))
    print("Output:", OUTPUT_FILE)
    print("Exclusion report:", EXCLUSION_FILE)


if __name__ == "__main__":
    main()
