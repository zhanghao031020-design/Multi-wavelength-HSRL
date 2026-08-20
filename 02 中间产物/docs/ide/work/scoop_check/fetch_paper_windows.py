import argparse
import subprocess
from pathlib import Path

import fitz


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("url")
    parser.add_argument("name")
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    pdf_path = out_dir / f"{args.name}.pdf"
    text_path = out_dir / f"{args.name}.txt"

    subprocess.run(
        [
            "curl.exe",
            "-fL",
            "--max-time",
            "90",
            "-A",
            "Mozilla/5.0",
            "-o",
            str(pdf_path),
            args.url,
        ],
        check=True,
    )
    if pdf_path.read_bytes()[:4] != b"%PDF":
        raise RuntimeError(f"download is not a PDF: {pdf_path}")

    with fitz.open(pdf_path) as document:
        text = "\n\n".join(page.get_text() for page in document)
    if not text.strip():
        raise RuntimeError(f"PDF extraction produced no text: {pdf_path}")
    text_path.write_text(text, encoding="utf-8")
    print(f"ok: pdf_bytes={pdf_path.stat().st_size} txt_chars={len(text)}")
    print(text_path)


if __name__ == "__main__":
    main()
