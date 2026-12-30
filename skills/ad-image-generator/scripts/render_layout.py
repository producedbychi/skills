"""Render an HTML ad layout to a PNG at exact pixel size with headless Chrome or Edge.

Usage:
    python render_layout.py LAYOUT.html OUT.png WIDTH HEIGHT

The layout file should set its own page size to WIDTH x HEIGHT (see references/typesetting.md).
When the layout uses data-gap, ink_gaps.js is injected so each gap is measured between letters.
Set the CHROME environment variable to a browser path if it is not found automatically.
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path

PAD = 200
INK_GAPS = Path(__file__).with_name("ink_gaps.js")

CANDIDATES = [
    os.environ.get("CHROME", ""),
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
]


def find_browser():
    for path in CANDIDATES:
        if path and Path(path).is_file():
            return path
    for name in ("google-chrome", "chromium", "chromium-browser", "chrome", "msedge"):
        found = shutil.which(name)
        if found:
            return found
    sys.exit("No Chrome or Edge found. Set the CHROME environment variable to the browser path.")


def with_ink_gaps(layout):
    """Return a temporary copy of the layout with ink_gaps.js inlined, or None when it has no data-gap.

    The copy sits beside the layout so its relative paths still resolve.
    """
    html = layout.read_text(encoding="utf-8")
    if "data-gap" not in html:
        return None
    script = "<script>\n" + INK_GAPS.read_text(encoding="utf-8") + "\n</script>\n"
    end = html.lower().rfind("</body>")
    html = html[:end] + script + html[end:] if end >= 0 else html + script
    temp = layout.with_name(f".{layout.stem}.render.html")
    temp.write_text(html, encoding="utf-8")
    return temp


def main():
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    layout, out, width, height = Path(sys.argv[1]).resolve(), sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    if not layout.is_file():
        sys.exit(f"No layout file at {layout}.")
    temp = with_ink_gaps(layout)
    try:
        capture(temp or layout, Path(out).resolve(), width, height)
    finally:
        if temp:
            temp.unlink(missing_ok=True)


def capture(layout, out_path, width, height):
    layout_url = layout.as_uri()
    # Headless Chrome sometimes gives the page a viewport a few pixels shorter than the window,
    # which leaves a white bar at the bottom. Capture a taller window, then crop to exact size.
    capture_path = out_path.with_name(out_path.stem + ".capture.png")
    cmd = [
        find_browser(),
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        "--force-device-scale-factor=1",
        f"--window-size={width},{height + PAD}",
        # Gives web fonts and images time to load before the capture.
        "--virtual-time-budget=8000",
        f"--screenshot={capture_path}",
        layout_url,
    ]
    subprocess.run(cmd, check=True, capture_output=True)
    if not capture_path.is_file():
        sys.exit("The browser ran but wrote no screenshot.")
    try:
        from PIL import Image
    except ImportError:
        capture_path.replace(out_path)
        print(f"wrote {out_path}; install Pillow to crop the capture to exactly {width}x{height}")
        return
    with Image.open(capture_path) as im:
        if im.width < width or im.height < height:
            sys.exit(f"The capture is {im.width}x{im.height}, smaller than {width}x{height}.")
        im.crop((0, 0, width, height)).save(out_path)
    capture_path.unlink()
    print(f"wrote {out_path} at {width}x{height}")


if __name__ == "__main__":
    main()
