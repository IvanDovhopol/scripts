#!/usr/bin/env python3
import sys


def remove_char_from_file(input_file, output_file, char_to_remove):
    with open(input_file, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    new_content = content.replace(char_to_remove, "")

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(new_content)


if len(sys.argv) != 4:
    print("Usage: python3 script.py <input_file> <output_file> <char_to_remove>")
    print("Example: python3 script.py input.txt output.txt ':'")
    sys.exit(1)

input_file = sys.argv[1]
output_file = sys.argv[2]
char_to_remove = sys.argv[3]

remove_char_from_file(input_file, output_file, char_to_remove)
print(f"Done: removed '{char_to_remove}' from {input_file} -> {output_file}")
