#!/usr/bin/env python3
"""Search a local archive of cinematography video transcripts.

The archive is optional and private to the user; it is NOT part of this plugin.
Layout: one folder per channel ("<Channel> - transkripti/"), one .txt per video.
Each .txt starts with: title line, "Channel · date · duration" line, URL line, transcript.

Archive path: env var DOP_TRANSCRIPTS_DIR, default
~/Desktop/12 Beba/07_Podcast_Transkripti/YouTube

Examples:
  search_transcripts.py "negative fill"
  search_transcripts.py "bar scene" "back light" --all
  search_transcripts.py moonlight --channel "Wandering DP" --limit 5
  search_transcripts.py "window" --titles-only

Exit code 0 with results, 1 with no matches, 2 if the archive is not available.
"""

import argparse
import os
import re
import sys
from pathlib import Path

DEFAULT_DIR = "~/Desktop/12 Beba/07_Podcast_Transkripti/YouTube"
SKIP_DIRS = {"_vtt"}


def archive_dir() -> Path:
    return Path(os.path.expanduser(os.environ.get("DOP_TRANSCRIPTS_DIR", DEFAULT_DIR)))


def iter_files(root: Path, channel_filter):
    for sub in sorted(root.iterdir()):
        if not sub.is_dir() or sub.name in SKIP_DIRS or sub.name.startswith("."):
            continue
        channel = sub.name.replace(" - transkripti", "")
        if channel_filter and channel_filter.lower() not in channel.lower():
            continue
        for f in sorted(sub.glob("*.txt")):
            yield channel, f


def parse_header(text: str):
    lines = text.split("\n", 3)
    title = lines[0].strip() if lines else ""
    meta = lines[1].strip() if len(lines) > 1 else ""
    url = lines[2].strip() if len(lines) > 2 else ""
    body = lines[3] if len(lines) > 3 else ""
    if not url.startswith("http"):
        url, body = "", "\n".join(lines[2:])
    return title, meta, url, body


def snippet(body: str, start: int, end: int, width: int) -> str:
    a = max(0, start - width)
    b = min(len(body), end + width)
    s = body[a:b].replace("\n", " ")
    s = re.sub(r"\s+", " ", s).strip()
    return ("…" if a > 0 else "") + s + ("…" if b < len(body) else "")


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("terms", nargs="+", help="keywords or quoted phrases (case-insensitive)")
    p.add_argument("--all", action="store_true", help="require every term in the video (default: any)")
    p.add_argument("--channel", help="only channels whose name contains this text")
    p.add_argument("--limit", type=int, default=10, help="max videos to show (default 10)")
    p.add_argument("--snippets", type=int, default=2, help="snippets per video (default 2)")
    p.add_argument("--width", type=int, default=160, help="characters of context each side (default 160)")
    p.add_argument("--titles-only", action="store_true", help="match against titles only")
    args = p.parse_args()

    root = archive_dir()
    if not root.is_dir():
        print(
            f"Transcript archive not found at: {root}\n"
            "This archive is optional and only exists on the plugin author's machine.\n"
            "Set DOP_TRANSCRIPTS_DIR to point to your own archive, or rely on the\n"
            "distilled reference files in the dop-lighting skill's references/ folder.",
            file=sys.stderr,
        )
        return 2

    patterns = [re.compile(re.escape(t), re.IGNORECASE) for t in args.terms]
    results = []
    for channel, f in iter_files(root, args.channel):
        try:
            text = f.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        title, meta, url, body = parse_header(text)
        haystack = title if args.titles_only else title + "\n" + body
        counts = [len(pat.findall(haystack)) for pat in patterns]
        if args.all and not all(counts):
            continue
        total = sum(counts)
        if total == 0:
            continue
        title_bonus = sum(5 for pat in patterns if pat.search(title))
        snips = []
        if not args.titles_only:
            for pat in patterns:
                for m in pat.finditer(body):
                    snips.append(snippet(body, m.start(), m.end(), args.width))
                    if len(snips) >= args.snippets:
                        break
                if len(snips) >= args.snippets:
                    break
        results.append((total + title_bonus, total, channel, title, meta, url, snips))

    if not results:
        print("No matches.")
        return 1

    results.sort(key=lambda r: (-r[0], r[3]))
    print(f"{len(results)} matching videos; showing {min(args.limit, len(results))}.\n")
    for rank, (_, hits, channel, title, meta, url, snips) in enumerate(results[: args.limit], 1):
        print(f"{rank}. {title}")
        print(f"   {meta or channel} | hits: {hits}")
        if url:
            print(f"   {url}")
        for s in snips:
            print(f"   > {s}")
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
