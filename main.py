import os

ENTRY = (
    "Sorry — I did the easy 90% on Monday, then avoided one awkward "
    "five-minute call to Finance for four days because I didn't know which "
    "budget code to ask for and didn't want to sound stupid, and it turns "
    "out that call was load-bearing."
)


def main():
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
