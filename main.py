import os

ENTRY = "I printed 47 pages, blinked orange, and folded page 48, the signature page, because cyan's been 'empty' since March and nobody signs a contract in cyan."

def main():
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    assert not (len(ENTRY) >= 2 and ENTRY[0] == ENTRY[-1] and ENTRY[0] in "\"'")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
