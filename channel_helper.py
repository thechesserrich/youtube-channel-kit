#!/usr/bin/env python3
"""Small helpers for YouTube creators. No installs and no API keys needed."""

import argparse
import sys

TITLE_LIMIT = 100
DESCRIPTION_LIMIT = 5000


def check_title(title):
    """Return (length, ok, note) for a video title."""
    length = len(title)
    ok = 0 < length <= TITLE_LIMIT
    if length == 0:
        note = "Title is empty."
    elif ok:
        note = "Title fits."
    else:
        note = "Title is {} characters too long.".format(length - TITLE_LIMIT)
    return length, ok, note


def format_chapter(seconds, label):
    """Format one chapter line as '0:00 Label'."""
    minutes, sec = divmod(int(seconds), 60)
    hours, minutes = divmod(minutes, 60)
    if hours:
        stamp = "{}:{:02d}:{:02d}".format(hours, minutes, sec)
    else:
        stamp = "{}:{:02d}".format(minutes, sec)
    return "{} {}".format(stamp, label.strip())


def build_chapters(entries):
    """Build a chapter list from 'seconds Label' lines. The first must be 0."""
    lines = []
    for raw in entries:
        raw = raw.strip()
        if not raw:
            continue
        parts = raw.split(None, 1)
        if len(parts) != 2 or not parts[0].isdigit():
            raise ValueError("Bad chapter line: {!r}".format(raw))
        lines.append((int(parts[0]), format_chapter(parts[0], parts[1])))
    if not lines:
        raise ValueError("No chapters given.")
    lines.sort(key=lambda item: item[0])
    if lines[0][0] != 0:
        raise ValueError("The first chapter must start at 0 seconds.")
    return "\n".join(line for _, line in lines)


def build_description(title, summary, chapters, links):
    """Build a video description and report if it is too long."""
    blocks = [title.strip(), "", summary.strip()]
    if chapters.strip():
        blocks += ["", "Chapters:", chapters.strip()]
    if links.strip():
        blocks += ["", "Links:", links.strip()]
    text = "\n".join(blocks)
    if len(text) > DESCRIPTION_LIMIT:
        raise ValueError(
            "Description is {} characters too long.".format(len(text) - DESCRIPTION_LIMIT)
        )
    return text


def main(argv=None):
    parser = argparse.ArgumentParser(description="Helpers for YouTube creators.")
    sub = parser.add_subparsers(dest="command", required=True)

    title_cmd = sub.add_parser("title", help="Check the length of a title.")
    title_cmd.add_argument("text")

    desc_cmd = sub.add_parser("description", help="Build a description from a text file.")
    desc_cmd.add_argument("--title", required=True)
    desc_cmd.add_argument("--summary", required=True)
    desc_cmd.add_argument("--chapters-file", help="File with 'seconds Label' lines.")
    desc_cmd.add_argument("--links", default="", help="Links, one per line.")

    args = parser.parse_args(argv)

    if args.command == "title":
        length, ok, note = check_title(args.text)
        print("{}/{} characters. {}".format(length, TITLE_LIMIT, note))
        return 0 if ok else 1

    chapters = ""
    if args.chapters_file:
        with open(args.chapters_file, encoding="utf-8") as handle:
            chapters = build_chapters(handle.readlines())
    print(build_description(args.title, args.summary, chapters, args.links))
    return 0


if __name__ == "__main__":
    sys.exit(main())
