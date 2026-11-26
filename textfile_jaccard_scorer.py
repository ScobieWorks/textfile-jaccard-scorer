import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path


def tokenise(text: str, case_sensitive: bool, min_len: int, stop_words: set[str]) -> list[str]:
    """Return a list of tokens extracted from *text*.

    *text* is normalised using Unicode NFKC, split on non‑word characters,
    optionally lower‑cased, filtered by *min_len* and *stop_words*.
    """
    # Normalise Unicode
    text = unicodedata.normalize("NFKC", text)
    # Split on non‑word characters
    raw_tokens = re.split(r"\W+", text)
    tokens: list[str] = []
    for tok in raw_tokens:
        if not tok:
            continue
        if not case_sensitive:
            tok = tok.lower()
        if len(tok) < min_len:
            continue
        if tok in stop_words:
            continue
        tokens.append(tok)
    return tokens


def compute_jaccard(tokens_a: list[str], tokens_b: list[str]) -> float:
    """Compute the Jaccard similarity of two token lists.

    The function builds sets from the lists, then returns the ratio of the
    intersection size to the union size.  If the union is empty the score is
    defined as 0.0.
    """
    set_a = set(tokens_a)
    set_b = set(tokens_b)
    inter = set_a & set_b
    union = set_a | set_b
    return len(inter) / len(union) if union else 0.0


def write_report(result_path: str | Path, report: dict) -> None:
    """Write *report* as JSON to *result_path*.

    The function uses the built‑in ``open`` and ``json.dump``; it does not
    create directories or modify the path.
    """
    with open(result_path, "w", encoding="utf-8") as stream:
        json.dump(report, stream, indent=2)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Compute Jaccard similarity of two text files.")
    parser.add_argument("file_a", help="Path to first text file")
    parser.add_argument("file_b", help="Path to second text file")
    parser.add_argument("--case-sensitive", action="store_true", help="Do not lower‑case tokens")
    parser.add_argument("--min-length", type=int, default=1, help="Minimum token length to keep")
    parser.add_argument("--stop-words", type=Path, help="Path to newline‑separated stop‑word list")
    parser.add_argument("--output", type=Path, help="Path to write JSON report")

    args = parser.parse_args(argv)

    # Load stop‑words if provided
    stop_words: set[str] = set()
    if args.stop_words:
        stop_words = set(line.strip() for line in args.stop_words.read_text(encoding="utf-8").splitlines() if line.strip())

    # Read and tokenise files
    text_a = Path(args.file_a).read_text(encoding="utf-8")
    text_b = Path(args.file_b).read_text(encoding="utf-8")
    tokens_a = tokenise(text_a, args.case_sensitive, args.min_length, stop_words)
    tokens_b = tokenise(text_b, args.case_sensitive, args.min_length, stop_words)

    # Compute similarity
    score = compute_jaccard(tokens_a, tokens_b)
    set_a = set(tokens_a)
    set_b = set(tokens_b)
    inter = set_a & set_b
    union = set_a | set_b

    # Print summary
    print(f"Score: {score:.4f} | Tokens A: {len(set_a)} | Tokens B: {len(set_b)} | Intersection: {len(inter)} | Union: {len(union)}")

    # Optional JSON report
    if args.output:
        report = {
            "score": score,
            "tokens_a": len(set_a),
            "tokens_b": len(set_b),
            "intersection": len(inter),
            "union": len(union),
        }
        write_report(args.output, report)


if __name__ == "__main__":
    main()
