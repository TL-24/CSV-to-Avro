import csv
import fastavro
from pathlib import Path

SCHEMA = {
    "type": "record",
    "name": "Transaction",
    "fields": [
        {"name": "id",           "type": "long",},
        {"name": "event_time",   "type": "string"},
        {
            "name": "total_amount",
            "type": "double",
        },
        {"name": "currency",     "type": ["null", "string"], "default": None,},
    ],
}

SRC_CSV  = Path("../data/transactions_v2.csv")
OUT_AVRO = Path("../output/transactions_v2.avro")


def convert(src: Path = SRC_CSV, dst: Path = OUT_AVRO) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)

    parsed_schema = fastavro.parse_schema(SCHEMA)

    records: list[dict] = []
    with src.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            records.append(
                {
                    "id":           int(row["id"]),
                    "event_time":   row["event_time"],
                    "total_amount": float(row["total_amount"]),
                    "currency":     row["currency"] or None,
                }
            )

    with dst.open("wb") as out:
        fastavro.writer(out, parsed_schema, records)

    print(f"[convert_v2] Wrote {len(records)} record(s) → {dst}")


def main() -> None:
    convert()


if __name__ == "__main__":
    main()