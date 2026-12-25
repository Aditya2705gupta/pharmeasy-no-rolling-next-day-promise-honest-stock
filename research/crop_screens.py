"""Make privacy-safe copies of raw phone screens for the deck.

Raw screens (research/screens/) show the delivery pincode/city in headers, the
status bar, and sometimes a doctor's name. Each deck copy keeps only a crop box
that has none of those, and paints over any remaining personal line.
"""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "research" / "screens"
OUT = ROOT / "report" / "screens"

# name: (crop box (left, top, right, bottom), boxes to paint white inside the crop, in raw coords)
SCREENS = {
    "07_search_results": ((0, 380, 1080, 1500), []),
    "08_pdp_top": ((0, 960, 1080, 1940), [(0, 1845, 1080, 1940)]),  # covers "Location: <pincode>"
    "09_pdp_scroll": ((0, 300, 1080, 1620), []),
    "14_cart_clean": ((0, 280, 1080, 1120), []),
    "15_cart_bill": ((0, 640, 1080, 2030), []),
    "20_pdp_rare": ((0, 960, 1080, 1680), []),
    "24_lab_pdp": ((0, 270, 1080, 700), []),
    "31_help_when_receive": ((0, 120, 1080, 900), []),
    "32_help_still_need": ((0, 1990, 1080, 2350), []),
    "35_rx_upload": ((0, 730, 1080, 1530), []),
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (box, covers) in SCREENS.items():
        img = Image.open(RAW / f"{name}.png").convert("RGB")
        draw = ImageDraw.Draw(img)
        for c in covers:
            draw.rectangle(c, fill="white")
        img.crop(box).save(OUT / f"{name}.png")
        print("saved", name)


if __name__ == "__main__":
    main()
