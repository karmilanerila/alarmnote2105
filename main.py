import os

ENTRY = "Witness log: 07:00 I rang, 07:09 you swore you'd rise, 07:31 I refused to sign your excuse while you buried your promise at a pillow funeral."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        if not os.access("/output", os.W_OK):
            raise OSError("/output not writable")
        out_dir = "/output"
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
