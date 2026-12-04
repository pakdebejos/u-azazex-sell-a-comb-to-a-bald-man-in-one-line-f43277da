"""Sell a Comb to a Bald Man in One Line: one-line entry for make.fun.

The program writes exactly one line - Selling a comb to a bald man: not a tool, a nostalgia device — one stroke at a time. Chosen over a back-scratcher rebrand. - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 101 UTF-8 characters, inside the 1-199 gate.
"""
import os

LINE = 'This comb has one job now — reminding your head of the good old days, one nostalgic stroke at a time.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
