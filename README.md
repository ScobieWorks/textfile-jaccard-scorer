# Textfile Jaccard Scorer

A tiny, pure‑Python command‑line tool that computes the Jaccard similarity of the word sets in two text files.  It is useful for educators, writers, and hobbyists who want a quick, language‑agnostic measure of how much vocabulary overlap exists between two drafts, translations, or paraphrases.

## Features

* **Unicode‑aware tokenisation** – normalises text with NFKC and splits on non‑word characters.
* **Case‑sensitive or case‑insensitive** – toggle with `--case-sensitive`.
* **Minimum token length** – ignore very short words with `--min-length`.
* **Stop‑word removal** – supply a newline‑separated file via `--stop-words`.
* **JSON reporting** – write a machine‑readable report with `--output`.

All logic is contained in a single Python file and requires no external libraries.

## Installation

The tool is a single file, so you can copy `textfile_jaccard_scorer.py` into your project or run it directly:

```bash
python textfile_jaccard_scorer.py fileA.txt fileB.txt
```

If you prefer a convenient wrapper, add a small shell script or alias.

## Usage

```bash
$ python textfile_jaccard_scorer.py --help
usage: textfile_jaccard_scorer.py [-h] [--case-sensitive] [--min-length MIN_LENGTH]
                                 [--stop-words STOP_WORDS] [--output OUTPUT]
                                 file_a file_b

Compute Jaccard similarity of two text files.

positional arguments:
  file_a                Path to first text file
  file_b                Path to second text file

optional arguments:
  -h, --help            show this help message and exit
  --case-sensitive      Do not lower‑case tokens
  --min-length MIN_LENGTH
                        Minimum token length to keep (default: 1)
  --stop-words STOP_WORDS
                        Path to newline‑separated stop‑word list
  --output OUTPUT       Path to write JSON report
```

### Example

```bash
$ echo "Hello world hello" > a.txt
$ echo "hello there" > b.txt
$ python textfile_jaccard_scorer.py a.txt b.txt
Score: 0.3333 | Tokens A: 2 | Tokens B: 2 | Intersection: 1 | Union: 3
```

The score is `1/3 ≈ 0.3333`.  The JSON report (if requested) contains the same fields.

## Testing

The project ships with a comprehensive test suite that can be run with:

```bash
python -m unittest discover -s tests -v
```

The tests create temporary files, invoke the CLI directly, and verify both console output and JSON reports.

## License

This project is released under the MIT License.


## Installation

```bash
pip install git+https://github.com/ScobieWorks/textfile-jaccard-scorer.git
```


## Command-line usage

```bash
textfile-jaccard-scorer --help
```

## Limitations
<!-- generated-limitations:f21326d40f88c8ea6234df5dc5ac5c00e92db3cf9d2e9800cd932dd9dcec7fa6 -->
- The text reader in `textfile_jaccard_scorer.py` uses UTF-8; supply UTF-8 text for that reading path.
<!-- /generated-limitations -->
