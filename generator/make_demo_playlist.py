"""Builds the static reviewer demo (M3U playlist + XMLTV guide) published on GitHub Pages.

Usage: python3 make_demo_playlist.py OUT_DIR BASE_URL [DAYS]
  OUT_DIR   folder to write playlist.m3u, guide.xml and logos/ into
  BASE_URL  public address of OUT_DIR, e.g. https://dharshqa.github.io/dialtv-demo
  DAYS      guide length from today (default 60). The repo's GitHub Action reruns this daily.

Channel names and logos are invented (demo_catalog.py). The video is public test footage that the
publishers provide for testing players (Apple HLS examples and the Mux test stream of the
Blender open movie Big Buck Bunny, CC BY 3.0). Never add a stream showing a real film or series.
"""
import os
import shutil
import sys
from datetime import datetime, timedelta, timezone
from xml.sax.saxutils import escape, quoteattr

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from demo_catalog import CHANNELS, LIVE_CATEGORIES, PROGRAMMES  # noqa: E402

STREAMS = [
    "https://devstreaming-cdn.apple.com/videos/streaming/examples/img_bipbop_adv_example_fmp4/master.m3u8",
    "https://test-streams.mux.dev/x36xhzz/x36xhzz.m3u8",
    "https://devstreaming-cdn.apple.com/videos/streaming/examples/bipbop_4x3/bipbop_4x3_variant.m3u8",
    "https://devstreaming-cdn.apple.com/videos/streaming/examples/bipbop_16x9/bipbop_16x9_variant.m3u8",
]
SLOT = timedelta(minutes=30)


def main():
    out, base = sys.argv[1], sys.argv[2].rstrip("/")
    days = int(sys.argv[3]) if len(sys.argv) > 3 else 60
    os.makedirs(os.path.join(out, "logos"), exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    groups = dict(LIVE_CATEGORIES)

    lines = [f'#EXTM3U url-tvg="{base}/guide.xml"']
    for i, (cid, name, cat, *_colours) in enumerate(CHANNELS):
        logo = os.path.join(here, "demo-assets", "logos", f"{cid}.png")
        if os.path.exists(logo):
            shutil.copy(logo, os.path.join(out, "logos", f"{cid}.png"))
        lines.append(f'#EXTINF:-1 tvg-id="demo.{cid}" tvg-name="{name}" tvg-logo="{base}/logos/{cid}.png" '
                     f'group-title="{groups[cat]}",{name}')
        lines.append(STREAMS[i % len(STREAMS)])
    with open(os.path.join(out, "playlist.m3u"), "w") as f:
        f.write("\n".join(lines) + "\n")

    start = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0) - timedelta(days=1)
    end = start + timedelta(days=days + 1)
    fmt = "%Y%m%d%H%M%S +0000"
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<tv generator-info-name="Dial TV demo">']
    for cid, name, *_ in CHANNELS:
        xml.append(f'  <channel id="demo.{cid}"><display-name>{escape(name)}</display-name>'
                   f'<icon src={quoteattr(f"{base}/logos/{cid}.png")}/></channel>')
    for ci, (cid, _name, cat, *_) in enumerate(CHANNELS):
        shows, t, i = PROGRAMMES[cat], start, ci * 3 + 1
        while t < end:
            length = SLOT * (1 + (i * 5 + ci * 2) % 4 % 3)  # 30, 60 or 90 minutes
            title, desc = shows[i % len(shows)]
            xml.append(f'  <programme start="{t.strftime(fmt)}" stop="{(t + length).strftime(fmt)}" channel="demo.{cid}">'
                       f'<title>{escape(title)}</title><desc>{escape(desc)}</desc></programme>')
            t, i = t + length, i + 1
    xml.append("</tv>")
    with open(os.path.join(out, "guide.xml"), "w") as f:
        f.write("\n".join(xml) + "\n")


if __name__ == "__main__":
    main()
