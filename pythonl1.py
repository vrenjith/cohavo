import json
import statistics
import sys

def summarize(filename: str) -> dict:
    with open(filename, "r") as f:
        data = json.load(f)
    ages = [item["age"] for item in data]
    result = { "min": min(ages), "max": max(ages), "avg": round(statistics.mean(ages), 2) }
    print(json.dumps(result, indent=2))
    return result
    
if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python summary.py <filename>")
        sys.exit(1)
    filename = sys.argv[1]
    summarize(filename)