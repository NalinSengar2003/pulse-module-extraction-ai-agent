# main.py

import argparse
from agent.extractor import extract_modules
from agent.utils import read_text_file, save_modules_to_json


def main():
    parser = argparse.ArgumentParser(description="Pulse Module Extraction Agent")
    parser.add_argument(
        "--input",
        default="examples/sample_inputs.txt",
        help="Path to input text file"
    )
    parser.add_argument(
        "--output",
        default="output/sample_output.json",
        help="Path to output JSON file"
    )

    args = parser.parse_args()

    text = read_text_file(args.input)
    modules = extract_modules(text)
    save_modules_to_json(modules, args.output)

    print(f"Extracted {len(modules)} modules and saved to {args.output}")


if __name__ == "__main__":
    main()