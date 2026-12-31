
"""Extract and log2-transform the GSE15372 expression matrix.

The input matrix has already undergone MAS 5.0 global scaling.
No additional normalisation is performed here.
"""

import csv
import gzip
import math
from pathlib import Path

INPUT_FILE = Path("data/raw/GSE15372/GSE15372_series_matrix.txt.gz")
OUTPUT_FILE = Path("data/processed/GSE15372_log2_expression.csv")


def process_expression():
    with gzip.open(INPUT_FILE, "rt", encoding="utf-8") as file:
        lines = [line for line in file if line.strip()]

    start = next(
        i for i, line in enumerate(lines)
        if line.strip() == "!series_matrix_table_begin"
    )
    end = next(
        i for i, line in enumerate(lines)
        if line.strip() == "!series_matrix_table_end"
    )

    reader = csv.reader(lines[start + 1:end], delimiter="\t")
    header = next(reader)

    if header[0] != "ID_REF":
        raise ValueError("Unexpected expression matrix format.")

    output_rows = []
    probe_ids = set()

    for row in reader:
        if len(row) != len(header):
            raise ValueError("Invalid row length in expression matrix.")

        probe_id = row[0]

        if probe_id in probe_ids:
            raise ValueError(f"Duplicate probe ID: {probe_id}")

        probe_ids.add(probe_id)

        values = [float(value) for value in row[1:]]

        if not all(math.isfinite(value) and value > 0 for value in values):
            raise ValueError(f"Invalid expression value for {probe_id}")

        transformed = [math.log2(value) for value in values]
        output_rows.append([probe_id] + transformed)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(output_rows)

    print("Expression preprocessing completed.")
    print("Samples:", len(header) - 1)
    print("Probe sets:", len(output_rows))
    print("Output:", OUTPUT_FILE)


if __name__ == "__main__":
    process_expression()
