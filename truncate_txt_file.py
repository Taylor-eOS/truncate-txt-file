import os
import sys

TRUNCATE_BYTES = 512000
state = {}

def get_input_path():
    state["input_path"] = input("Enter the path to the text file: ").strip()
    if not state["input_path"]:
        print("No file path entered.")
        sys.exit(1)
    if not os.path.exists(state["input_path"]):
        print("The specified file does not exist.")
        sys.exit(1)

def generate_output_path():
    dir_name, base_name = os.path.split(state["input_path"])
    root, ext = os.path.splitext(base_name)
    output_name = f"{root}_truncated{ext}"
    state["output_path"] = os.path.join(dir_name, output_name)

def truncate_file():
    with open(state["input_path"], "rb") as infile:
        chunk = infile.read(TRUNCATE_BYTES)
    with open(state["output_path"], "wb") as outfile:
        outfile.write(chunk)

def main():
    try:
        get_input_path()
        generate_output_path()
        truncate_file()
        print(f"Successfully saved the first 500KB to: {state['output_path']}")
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
