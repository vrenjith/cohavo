import json
import argparse
import logging
from pathlib import Path

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

parser = argparse.ArgumentParser()
parser.add_argument("--status", required=True)
parser.add_argument("--input", required=True)

args = parser.parse_args()

path = Path(args.input)
try:
    data = path.read_text()
    json_data = json.loads(data)
except Exception as e:
    logging.error(f"Error reading or parsing file: {e}")
    exit(1)

filtered_jobs = [job for job in json_data if job["status"] == args.status]

logging.info(f"Found {len(filtered_jobs)} jobs with status '{args.status}'")

with open("failed_jobs.json", "w") as f:
    json.dump(filtered_jobs, f, indent=4)

logging.info(f"Filtered jobs written to 'failed_jobs.json'")