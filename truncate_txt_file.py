import os
import sys

FILE_PATH = input("Path to text file: ").strip()
CHUNK_BYTES = int(1048576 * float(input("Part size MB: ")))
state = {}

def get_input_path():
    state["input_path"] = FILE_PATH
    if state["input_path"].startswith("file://"):
        state["input_path"] = state["input_path"][7:]
    if not state["input_path"]:
        print("No file path entered.")
        sys.exit(1)
    if not os.path.exists(state["input_path"]):
        print("The specified file does not exist.")
        sys.exit(1)

def get_mode():
    choice = input("Split into chunks or truncate to first chunk only? [s/t]: ").strip().lower()
    state["truncate_only"] = choice.startswith("t")

def generate_output_path(index):
    dir_name, base_name = os.path.split(state["input_path"])
    root, ext = os.path.splitext(base_name)
    if state["truncate_only"]:
        output_name = f"{root}_truncated{ext}"
    else:
        output_name = f"{root}_part{index:03d}{ext}"
    return os.path.join(dir_name, output_name)

def find_safe_cut(buf):
    cut = len(buf)
    back = 0
    while back < 4 and cut - back > 0:
        byte = buf[cut - back - 1]
        if byte < 0x80 or byte >= 0xC0:
            break
        back += 1
    return cut - back if back < 4 else cut

def split_file():
    written = []
    with open(state["input_path"], "rb") as infile:
        index = 1
        leftover = b""
        while True:
            chunk = infile.read(CHUNK_BYTES)
            if not chunk and not leftover:
                break
            buf = leftover + chunk
            if chunk:
                cut = find_safe_cut(buf)
            else:
                cut = len(buf)
            piece = buf[:cut]
            leftover = buf[cut:]
            if not piece:
                break
            output_path = generate_output_path(index)
            with open(output_path, "wb") as outfile:
                outfile.write(piece)
            written.append(output_path)
            if state["truncate_only"]:
                break
            index += 1
    return written

def main():
    try:
        get_input_path()
        get_mode()
        written = split_file()
        if not written:
            print("The input file is empty, nothing was written.")
        elif state["truncate_only"]:
            print(f"Saved the first chunk to: {written[0]}")
        else:
            print(f"Split into {len(written)} files:")
            for path in written:
                print(path)
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
