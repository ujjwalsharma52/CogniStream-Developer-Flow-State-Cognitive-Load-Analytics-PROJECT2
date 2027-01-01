from pathlib import Path

from src.ingestion.csv_loader import load_activity_events
from src.ingestion.postgres_loader import insert_activity_events
from src.processing.data_cleaner import clean_activity_events
from src.processing.data_validator import validate_activity_events


def run_ingestion():
    """Run the complete CSV-to-PostgreSQL ingestion pipeline."""

    project_root = Path(__file__).resolve().parents[2]
    csv_path = project_root / "data" / "activity_events.csv"

    print("Step 1: Loading CSV data...")
    raw_df = load_activity_events(csv_path)
    print(f"Loaded records: {raw_df.height}")

    print("\nStep 2: Cleaning data...")
    cleaned_df = clean_activity_events(raw_df)
    print(f"Cleaned records: {cleaned_df.height}")

    print("\nStep 3: Validating data...")
    validation = validate_activity_events(cleaned_df)
    print(validation)

    if validation["validation_status"] != "PASSED":
        raise ValueError("Data validation failed. Ingestion stopped.")

    print("\nStep 4: Inserting records into PostgreSQL...")
    inserted_count = insert_activity_events(cleaned_df)
    print(f"New records inserted: {inserted_count}")

    print("\nIngestion completed successfully!")


if __name__ == "__main__":
    run_ingestion()