#!/usr/bin/env python3
"""Render public printable resume to a directly downloadable PDF."""
from pathlib import Path
from weasyprint import HTML

ROOT = Path(__file__).resolve().parents[1]
html = ROOT / "resume.html"
pdf = ROOT / "Thamil_Resume.pdf"
if not html.exists():
    raise SystemExit("Missing resume.html")
HTML(filename=str(html), base_url=ROOT.as_uri() + "/").write_pdf(str(pdf))
with pdf.open("rb") as f:
    if f.read(5) != b"%PDF-":
        raise SystemExit("Resume PDF build produced invalid output")
print("Generated", pdf.name, pdf.stat().st_size, "bytes")
