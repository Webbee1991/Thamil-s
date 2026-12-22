#!/usr/bin/env python3
"""Build the public portfolio's branded social preview and optimized portrait."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "portrait-executive.webp"
WEBP = ROOT / "portrait.webp"
SOCIAL = ROOT / "social-preview.png"

def font(style, size):
    fonts = {"bold": "DejaVuSans-Bold.ttf", "sans": "DejaVuSans.ttf"}
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/" + fonts[style], size)

def build():
    if not SOURCE.is_file():
        raise SystemExit("Missing portrait-executive.webp")
    with Image.open(SOURCE) as file:
        picture = file.convert("RGB")
    optimized = picture.copy()
    optimized.thumbnail((900, 900), Image.Resampling.LANCZOS)
    optimized.save(WEBP, "WEBP", quality=85, method=6)

    card = Image.new("RGB", (1200, 630), "#0b121b")
    d = ImageDraw.Draw(card)
    d.rounded_rectangle((29, 31, 1171, 599), radius=28, outline="#39505a", width=2)
    d.rectangle((32, 31, 43, 599), fill="#8ce2d3")
    d.text((91, 95), "PROJECT MANAGEMENT  /  BUSINESS TRANSFORMATION", font=font("bold", 16), fill="#8ce2d3")
    d.text((88, 167), "CHENTHAMIL", font=font("bold", 57), fill="#f1f4f2")
    d.text((88, 239), "SELVAN", font=font("bold", 79), fill="#f1f4f2")
    d.line((92, 352, 679, 352), fill="#43646d", width=2)
    d.text((91, 384), "Business Operations & Digital Transformation", font=font("bold", 24), fill="#dbe7e9")
    d.text((91, 424), "AI implementation  /  Billing  /  Customer operations", font=font("sans", 18), fill="#acbfc9")
    d.text((91, 532), "webbee1991.github.io/Thamil-s/", font=font("sans", 17), fill="#8ce2d3")
    image = ImageOps.fit(picture, (358, 470), method=Image.Resampling.LANCZOS, centering=(0.5, 0.36))
    mask = Image.new("L", image.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, 357, 469), radius=19, fill=255)
    d.rounded_rectangle((771, 72, 1142, 559), radius=26, fill="#173038", outline="#548578", width=2)
    card.paste(image, (778, 78), mask)
    card.save(SOCIAL, "PNG", optimize=True)
    print(f"Optimized portrait {WEBP.stat().st_size:,} bytes; social preview {SOCIAL.stat().st_size:,} bytes")

if __name__ == "__main__":
    build()
