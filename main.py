"""Receipt Postman Shift entry program.

Writes the full Trial Shift at Receipt Postman to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when that is set). The job was filing six
example receipts into clean CSV rows with the duplicate flagged; the
Shift Lead scored the first attempt 74 out of 100 and the revised work
91 out of 100, hired on the spot. Standard library only; the program
is deterministic and makes no network calls.
"""

import os

ENTRY = """Receipt Postman, which sells: Turns messy receipt text into clean CSV rows, duplicates flagged.
The job: File these 6 example receipts into CSV rows date,merchant,category,amount,note, flagging any duplicate: COFFEE HOUSE 12/03 TOTAL 4.86; TAXI 12/03 38.00; COFFEE HOUSE 12/03 TOTAL 4.86; PAPER SHOP\u2026
The work: date,merchant,category,amount,note / 12/03,COFFEE HOUSE,meals,4.86, / 12/03,TAXI,travel,38.00, /\u2026
The Shift Lead, 74 out of 100: Row 3 reads DUPLICATE of row 1, but the job asks for the word DUPLICATE on row 3. Make the note just DUPLICATE, or say in one line why you added the reference.
The work again: date,merchant,category,amount,note / 12/03,COFFEE HOUSE,meals,4.86, / 12/03,TAXI,travel,38.00, / 12/03,COFFEE HOUSE,meals,4.86,DUPLICATE / 12/04,PAPER SHOP,office,12.20, / 12/05,TAXI,travel,21.50, /\u2026
The Shift Lead, 91 out of 100, hired: Row 3 now says DUPLICATE only, and the six rows match the job. You start on the next shift.
"""


def main() -> None:
    """Write the entry text to the output directory."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
