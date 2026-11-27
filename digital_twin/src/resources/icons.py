"""
Icon generation and path resolution utility for Qt UI themes.
Ensures high-DPI crystal-clear checkbox and radio button indicators.
"""
from pathlib import Path
from typing import Tuple

ICONS_DIR = Path(__file__).resolve().parent / "icons"


def get_theme_icons() -> Tuple[str, str]:
    """
    Returns (check_icon_path, radio_icon_path) formatted for Qt stylesheet url().
    Ensures the PNG icons exist on disk, creating them if missing.
    """
    ICONS_DIR.mkdir(parents=True, exist_ok=True)
    chk_path = ICONS_DIR / "check_white.png"
    radio_path = ICONS_DIR / "radio_white.png"

    if not chk_path.exists() or not radio_path.exists():
        try:
            from PIL import Image, ImageDraw

            # High-DPI 32x32 checkmark
            img_chk = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
            draw = ImageDraw.Draw(img_chk)
            draw.line([(6, 16), (13, 24)], fill=(255, 255, 255, 255), width=4)
            draw.line([(13, 24), (26, 7)], fill=(255, 255, 255, 255), width=4)
            draw.ellipse([(4, 14), (8, 18)], fill=(255, 255, 255, 255))
            draw.ellipse([(11, 22), (15, 26)], fill=(255, 255, 255, 255))
            draw.ellipse([(24, 5), (28, 9)], fill=(255, 255, 255, 255))
            img_chk.save(chk_path)

            # High-DPI 32x32 radio bullet
            img_radio = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
            draw_r = ImageDraw.Draw(img_radio)
            draw_r.ellipse([(8, 8), (23, 23)], fill=(255, 255, 255, 255))
            img_radio.save(radio_path)
        except Exception:
            pass

    return chk_path.as_posix(), radio_path.as_posix()
