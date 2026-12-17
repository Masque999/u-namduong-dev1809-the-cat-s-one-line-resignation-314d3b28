# The Cat's One-Line Resignation Letter

A tiny deterministic Python program that writes one formal resignation
letter — from a house cat to its human, addressed as "Management" — to
`entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`, default
`/output`). The letter is a single line of 24 words, inside the
competition's 25-word and 200-character limits, and the program validates
those limits and reads the file back to verify it before exiting.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
