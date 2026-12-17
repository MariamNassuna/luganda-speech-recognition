"""Check the saved corpus-level word error rates without downloading data."""
import csv
import math
from pathlib import Path

with Path(__file__).with_name("metrics.csv").open(encoding="utf-8") as stream:
    rows = list(csv.DictReader(stream))

expected = {"waxal": (502, 29.42), "fleurs": (705, 52.56)}
if sorted(row["dataset"] for row in rows) != sorted(expected):
    raise ValueError("Expected one result per dataset")

rates = {}
for row in rows:
    name = row["dataset"]
    clips, rounded = expected[name]
    if row["split"] != "test" or row["partial"] != "False" or int(row["clips"]) != clips:
        raise ValueError(f"Incomplete test run for {name}")
    errors = sum(int(row[k]) for k in ("substitutions", "deletions", "insertions"))
    rate = 100 * errors / int(row["reference_words"])
    if not math.isclose(rate, float(row["wer_percent"])) or round(rate, 2) != rounded:
        raise ValueError(f"Unexpected WER for {name}")
    rates[name] = rate
    print(f"{name}: {clips} clips, {errors} edits, {rate:.2f}% WER")
print(f"Gap: {rates['fleurs'] - rates['waxal']:.2f} percentage points")
