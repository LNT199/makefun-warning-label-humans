import os

TEXT = "WARNING: This human keeps 14 chargers in a drawer called 'the system' and none of them fits the phone in its hand."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
