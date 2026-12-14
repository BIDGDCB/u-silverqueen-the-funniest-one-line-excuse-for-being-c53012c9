"""Entry for make.fun competition u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9: writes the entry text to /output/entry.txt."""
import os

TEXT = 'Sorry — I left early, which gave my GPS time to invent a scenic route through every roadwork in the county.'


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
