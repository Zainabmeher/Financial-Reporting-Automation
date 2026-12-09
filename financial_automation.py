
from pathlib import Path
import pandas as pd
import logging
import json
import hashlib
import time

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler


# 1. PROJECT FOLDERS

BASE_DIR = Path(__file__).resolve().parent

INPUT_FOLDER = BASE_DIR / "Input"
OUTPUT_FOLDER = BASE_DIR / "Output"
LOGS_FOLDER = BASE_DIR / "Logs"

INPUT_FOLDER.mkdir(exist_ok=True)
OUTPUT_FOLDER.mkdir(exist_ok=True)
LOGS_FOLDER.mkdir(exist_ok=True)


# 2. LOGGING SYSTEM

log_file = LOGS_FOLDER / "automation.log"

logger = logging.getLogger("FinancialAutomation")
logger.setLevel(logging.INFO)

if not logger.handlers:
    file_handler = logging.FileHandler(
        log_file, encoding="utf-8"
    )

    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)


# 3. DUPLICATE TRACKING

processed_registry = LOGS_FOLDER / "processed_files.json"


# 4. FILE PROCESSING FUNCTION

def process_week_file(file_path):

    file_path = Path(file_path)

    try:

        file_hash = hashlib.sha256(
            file_path.read_bytes()
        ).hexdigest()

        if processed_registry.exists():
            history = json.loads(
                processed_registry.read_text(encoding="utf-8")
            )
        else:
            history = {}

        if history.get(file_path.name) == file_hash:
            logger.info(f"SKIPPED: Duplicate file {file_path.name}")
            print("Duplicate file detected. Skipping processing.")
            return None

        logger.info(f"Started processing: {file_path.name}")

        df = pd.read_csv(file_path)

        required_columns = [
            "Week", "Date", "Type", "Category",
            "Region", "Amount", "Description"
        ]

        if list(df.columns) != required_columns:
            raise ValueError("Incorrect CSV columns.")

        if df.empty:
            raise ValueError("CSV file is empty.")

        text_columns = [
            "Type", "Category", "Region", "Description"
        ]

        for col in text_columns:
            df[col] = df[col].astype("string").str.strip()

        df["Date"] = pd.to_datetime(
            df["Date"], errors="coerce"
        )

        df["Amount"] = pd.to_numeric(
            df["Amount"], errors="coerce"
        )

        df["Week"] = pd.to_numeric(
            df["Week"], errors="coerce"
        )

        if df.isnull().sum().any():
            raise ValueError("Missing or invalid values found.")

        if (df["Week"] % 1 != 0).any():
            raise ValueError("Invalid week numbers.")

        df["Week"] = df["Week"].astype(int)

        if df["Week"].nunique() != 1:
            raise ValueError("File contains multiple weeks.")

        if df.duplicated().any():
            raise ValueError("Duplicate records found.")

        week_number = df["Week"].iloc[0]

        weekly_file = OUTPUT_FOLDER / (
            f"Week{week_number}_Processed.csv"
        )

        current_file = OUTPUT_FOLDER / "Current_Week.csv"

        df.to_csv(weekly_file, index=False)
        df.to_csv(current_file, index=False)

        history[file_path.name] = file_hash

        processed_registry.write_text(
            json.dumps(history, indent=4),
            encoding="utf-8"
        )

        logger.info(
            f"SUCCESS: Week {week_number} processed. "
            f"Records: {len(df)}"
        )

        print(f"Week {week_number} processed successfully!")

        return df

    except Exception as e:

        logger.error(f"FAILED: {file_path.name} | {e}")
        print("Processing failed:", e)

        return None


# 5. WAIT UNTIL FILE COPYING IS COMPLETE

def wait_for_file(file_path):

    previous_size = -1
    stable_checks = 0

    while stable_checks < 3:

        current_size = file_path.stat().st_size

        if current_size == previous_size:
            stable_checks += 1
        else:
            stable_checks = 0

        previous_size = current_size
        time.sleep(1)


# 6. WATCH INPUT FOLDER

class WeeklyFileHandler(FileSystemEventHandler):

    def on_created(self, event):

        if event.is_directory:
            return

        file_path = Path(event.src_path)

        if file_path.suffix.lower() != ".csv":
            return

        print(f"New file detected: {file_path.name}")

        try:
            wait_for_file(file_path)
            process_week_file(file_path)

        except Exception as e:
            logger.error(
                f"FILE MONITORING ERROR: {file_path.name} | {e}"
            )
            print("Processing failed:", e)


# 7. START AUTOMATION

if __name__ == "__main__":

    event_handler = WeeklyFileHandler()

    observer = Observer()

    observer.schedule(
        event_handler,
        str(INPUT_FOLDER),
        recursive=False
    )

    observer.start()

    logger.info("Automation monitoring started.")

    print("Financial automation is running!")
    print("Monitoring the Input folder...")
    print("Press CTRL + C to stop.")

    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        observer.stop()
        print("Stopping automation...")

    observer.join()

    logger.info("Automation monitoring stopped.")

    print("Automation stopped safely.") 
