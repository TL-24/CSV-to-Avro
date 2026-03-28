import fastavro
from pathlib import Path

# Unified reader schema (final desired structure)
SCHEMA = {
    "type": "record",
    "name": "Transaction",
    "namespace": "com.example.transactions",
    "fields": [
        {"name": "id", "type": "long"},
        {"name": "event_time", "type": "string"},

        {
            "name": "total_amount", 
            "type": "double",
            "aliases": ["amount"],
        },

        # Exists only in v1
        {"name": "user_email", "type": ["null", "string"], "default": None},

        # Exists only in v2
        {"name": "currency", "type": ["null", "string"], "default": None},
    ],
}


def read_all_records(files):
    for file_path in files:
        print(f"Reading: {file_path}")
        with file_path.open("rb") as f:
            reader = fastavro.reader(f, reader_schema=SCHEMA)
            for record in reader:
                yield {
                    "id": record["id"],
                    "event_time": record["event_time"],
                    "total_amount": record["total_amount"],
                    "user_email": record.get("user_email"),
                    "currency": record.get("currency"),
                }

def main():
    files = [
        Path("../output/transactions_v1.avro"),
        Path("../output/transactions_v2.avro"),
    ]
    
    output_file = Path("../output/combined_transactions.avro")

    # Use the master generator to write everything in one shot
    # This won't load all records into memory at once
    with output_file.open("wb") as out:
        fastavro.writer(out, SCHEMA, read_all_records(files))


if __name__ == "__main__":
    main()
