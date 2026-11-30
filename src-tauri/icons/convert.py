"""Regenerate BMM++ artwork: uv run --with pillow src-tauri/icons/convert.py

Requires rsvg-convert and the project's Bun dependencies.
"""
from pathlib import Path
from shutil import copyfile
from subprocess import run
from tempfile import TemporaryDirectory

from PIL import Image


root = Path(__file__).resolve().parents[2]
icons = root / "src-tauri/icons"
images = root / "images"


def render(source, target, width):
    run(["rsvg-convert", "-w", str(width), "-o", target, source], check=True)


with TemporaryDirectory() as temp:
    temp = Path(temp)
    chip = temp / "chip.png"
    render(images / "chip.svg", chip, 1024)
    run(["bun", "run", "tauri", "icon", str(chip), "-o", str(temp)], cwd=root, check=True)
    for name in ("32x32.png", "128x128.png", "128x128@2x.png", "icon.ico", "icon.icns"):
        copyfile(temp / name, icons / name)
    render(images / "chip.svg", icons / "512x512.png", 512)
    copyfile(icons / "128x128.png", root / "static/favicon.png")

    # Keep the fallback subdued: a missing mod thumbnail isn't an app advert.
    cover = Image.new("RGB", (960, 540), "#381c2a")
    design = Image.open(chip).convert("RGBA")
    mark = design.resize((144, 144), Image.Resampling.NEAREST)
    cover.paste(mark, (408, 198), mark.getchannel("A").point(lambda a: a // 3))
    cover.save(root / "static/images/cover.jpg", quality=90)

    banner = Image.new("RGB", (1284, 640), "#381c2a")
    mark = design.resize((240, 240), Image.Resampling.NEAREST)
    banner.paste(mark, (522, 64), mark)
    render(images / "title.svg", temp / "title.png", 900)
    wordmark = Image.open(temp / "title.png").convert("RGBA")
    banner.paste(wordmark, (192, 330), wordmark)
    banner.save(images / "GitHub Template.png")
