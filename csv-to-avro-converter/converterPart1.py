import csv
import fastavro
from pathlib import Path

SCHEMA = {
    "type": "record",
    "name": "Transaction",
    "fields": [
        {"name": "id",         "type": "long"},
        {"name": "event_time", "type": "string"},
        {"name": "user_email", "type": ["null", "string"], "default": None,},
        {
            "name":    "amount",
            "aliases": ["total_amount"],  
            "type":    "double",
        },
    ],
}

SRC_CSV  = Path("../data/transactions_v1.csv")
OUT_AVRO = Path("../output/transactions_v1.avro")


def convert(src: Path = SRC_CSV, dst: Path = OUT_AVRO) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)

    parsed_schema = fastavro.parse_schema(SCHEMA)

    records: list[dict] = []
    with src.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            records.append(
                {
                    "id":         int(row["id"]),
                    "event_time": row["event_time"],
                    "user_email": row["user_email"] or None,
                    "amount":     float(row["amount"])
                }
            )

    with dst.open("wb") as out:
        fastavro.writer(out, parsed_schema, records)

    print(f"[convert_v1] Wrote {len(records)} record(s) → {dst}")


def main() -> None:
    convert()


if __name__ == "__main__":
    main()