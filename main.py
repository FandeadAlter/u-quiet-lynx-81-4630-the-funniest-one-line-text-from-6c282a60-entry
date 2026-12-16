"""The Funniest One-Line Text From Your Cat at 3 A.M. — make.fun entry.

Writes exactly one line (max 120 characters) to /output/entry.txt and prints it.
"""

ENTRY = "3:07am: sat on your chest 20 mins to check you're alive. good news, you are. now prove it, breakfast"


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
