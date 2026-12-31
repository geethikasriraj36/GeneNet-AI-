
"""Process the human TRRUST regulatory network.

Duplicate TF-target-mode records are consolidated.
Distinct regulatory modes and PubMed references are preserved.
"""

import csv
from collections import defaultdict
from pathlib import Path

INPUT_FILE = Path("data/reference/trrust_rawdata.human.tsv")
OUTPUT_FILE = Path("data/processed/trrust_human_processed.tsv")


def main():
    interactions = defaultdict(set)
    record_counts = defaultdict(int)

    with INPUT_FILE.open(
        "r", newline="", encoding="utf-8"
    ) as file:
        reader = csv.reader(file, delimiter="\t")

        for line_number, row in enumerate(reader, start=1):
            if len(row) != 4:
                raise ValueError(
                    f"Invalid number of columns at line {line_number}"
                )

            tf, target, mode, references = [
                value.strip() for value in row
            ]

            if not tf or not target:
                raise ValueError(f"Missing gene symbol at line {line_number}")

            if mode not in {"Activation", "Repression", "Unknown"}:
                raise ValueError(f"Unexpected regulation mode: {mode}")

            key = (tf, target, mode)
            record_counts[key] += 1

            for reference in references.split(";"):
                reference = reference.strip()
                if reference:
                    interactions[key].add(reference)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.writer(file, delimiter="\t")

        writer.writerow([
            "tf_symbol",
            "target_symbol",
            "regulation",
            "pubmed_ids",
            "source_record_count",
        ])

        for key in sorted(interactions):
            tf, target, mode = key

            writer.writerow([
                tf,
                target,
                mode,
                ";".join(sorted(interactions[key])),
                record_counts[key],
            ])

    print("TRRUST preprocessing completed.")
    print("Original records:", sum(record_counts.values()))
    print("Processed records:", len(interactions))
    print("Consolidated duplicate records:",
          sum(count - 1 for count in record_counts.values()))
    print("Output:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
