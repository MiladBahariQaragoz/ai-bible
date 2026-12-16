"""Internal report generator — mixes PDF text extraction with report glue."""

import json
import sys


def extract_text_from_pdf(path: str) -> str:
    """Extract raw text from a PDF file (stdlib-only fake for demo purposes)."""
    with open(path, "rb") as f:
        data = f.read()
    # pretend we parsed the PDF; real impl would use a PDF library
    text = data.decode("latin-1", errors="ignore")
    return " ".join(text.split())


def build_report(pdf_path: str, out_path: str) -> None:
    text = extract_text_from_pdf(pdf_path)
    report = {
        "source": pdf_path,
        "chars": len(text),
        "first_200": text[:200],
    }
    with open(out_path, "w") as f:
        json.dump(report, f, indent=2)


if __name__ == "__main__":
    build_report(sys.argv[1], sys.argv[2])
