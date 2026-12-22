#!/usr/bin/env python3
"""Validate the approved resume and its links before Pages packages the site.

Use the checked-in PDF as supplied. Rendering the HTML here would replace
the approved pagination and the QR code that points back to the portfolio.
"""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / "Thamil_Resume.pdf"


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.downloads = []
        self.pdf_links = []

    def handle_starttag(self, tag, attrs):
        if tag != "a":
            return
        attributes = dict(attrs)
        href = urlsplit(attributes.get("href") or "").path
        if href.lower().endswith(".pdf"):
            self.pdf_links.append(href)
        if "download" in attributes:
            self.downloads.append(href)


def main():
    data = PDF.read_bytes()
    if not data.startswith(b"%PDF-") or not data.rstrip().endswith(b"%%EOF"):
        raise SystemExit(f"Missing or incomplete resume in {PDF.name}")
    for page in ("index.html", "resume.html"):
        links = Links()
        links.feed((ROOT / page).read_text(encoding="utf-8"))
        links.close()
        if not links.downloads or set(links.downloads + links.pdf_links) != {PDF.name}:
            raise SystemExit(f"Check the resume links in {page}")
    print(f"Verified {PDF.name} ({len(data):,} bytes) and both pages' PDF links")


if __name__ == "__main__":
    main()
