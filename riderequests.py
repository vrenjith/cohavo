import argparse
import pathlib
import sys
import json
import collections
import logging

logging.basicConfig(level=logging.WARNING)

class C:
    ID = "id"
    DISTANCE = "distance"

def main():
    parser = argparse.ArgumentParser(description="Summarize ride requests by user")
    parser.add_argument("input_file", help="Json file containing ride requests")
    try:
        args = parser.parse_args()
    except:
        parser.print_usage()
        raise RuntimeError("Unable to parse the arguments")

    input_path = pathlib.Path(args.input_file)
    if not input_path.exists():
        print(f"File {args.input_file} does not exist")        
        sys.exit(1)
    
    summarize(input_path)

def summarize(input_path: pathlib.Path) -> None:
    try:
        with input_path.open("r") as f:
            data = json.load(f)
    except Exception as e:
        print(f"Error loading the file {e}")
        return
    
    result = collections.defaultdict(float)

    for item in data:
        try:
            distance = item[C.DISTANCE]
            id = item[C.ID]
        except KeyError:
            print(f"Ignoring item {item} as it does not have the needed keys id and distance")
            continue
        
        if not isinstance(item[C.DISTANCE], (int, float)):
            continue

        result[item[C.ID]] += item[C.DISTANCE]
    
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()