"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Someone poured their heart into three paragraphs; the reply was just
"k". This entry offers the funniest one-line excuse for that reply: the
sender read every word twice and drafted the perfect response in their
head, then their brain blue-screened, and "k" was the only word that
survived the reboot. Writes the single line to the output file.

Run it:
    python3 main.py

It writes the line (plus a trailing newline) to OUTPUT_PATH (default
/output/entry.txt), then reads the file back and verifies it matches
byte-for-byte before printing the line to stdout.
"""

import os

LINE = "I read all three paragraphs twice, drafted the perfect reply in my head, and then my brain blue-screened — 'k' was the only word that survived the reboot."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main():
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as f:
        data = f.read()
    if data != (LINE + "\n").encode("utf-8"):
        raise SystemExit("error: output does not match the one-liner byte-for-byte")
    print(LINE)


if __name__ == "__main__":
    main()
