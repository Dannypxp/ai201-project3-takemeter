#!/usr/bin/env python3
"""
Download all comments from a YouTube video and save them to a CSV file.

Requires: pip install -U yt-dlp

Usage:
    python youtube_comments_to_csv.py "https://www.youtube.com/watch?v=VIDEO_ID"
    python youtube_comments_to_csv.py "https://www.youtube.com/watch?v=VIDEO_ID" -o my_comments.csv
"""

import argparse
import csv
import json
import os
import subprocess
import sys
import tempfile


def download_info_json(url: str, workdir: str) -> str:
    """Use yt-dlp to fetch video info + comments as a .info.json file."""
    out_template = os.path.join(workdir, "%(id)s.%(ext)s")
    cmd = [
        "yt-dlp",
        "--write-comments",
        "--skip-download",
        "-o", out_template,
        url,
    ]
    print(f"Running: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    print(result.stdout)
    if result.returncode != 0:
        print(result.stderr, file=sys.stderr)
        sys.exit("yt-dlp failed. See error output above.")

    # Find the resulting .info.json file
    json_files = [f for f in os.listdir(workdir) if f.endswith(".info.json")]
    if not json_files:
        sys.exit("No .info.json file was produced. Comments may be disabled on this video.")
    return os.path.join(workdir, json_files[0])


def write_csv(info_json_path: str, csv_path: str) -> int:
    with open(info_json_path, encoding="utf-8") as f:
        data = json.load(f)

    comments = data.get("comments") or []

    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["author", "text", "likes", "timestamp", "reply_to"])
        for c in comments:
            writer.writerow([
                c.get("author", ""),
                (c.get("text") or "").replace("\n", " ").strip(),
                c.get("like_count", 0),
                c.get("timestamp", ""),
                "" if c.get("parent") == "root" else c.get("parent", ""),
            ])

    return len(comments)


def main():
    parser = argparse.ArgumentParser(description="Download YouTube comments to CSV.")
    parser.add_argument("url", help="YouTube video URL")
    parser.add_argument(
        "-o", "--output", default="comments.csv",
        help="Output CSV filename (default: comments.csv)"
    )
    parser.add_argument(
        "--keep-json", action="store_true",
        help="Keep the intermediate .info.json file instead of deleting it"
    )
    args = parser.parse_args()

    with tempfile.TemporaryDirectory() as tmpdir:
        info_json_path = download_info_json(args.url, tmpdir)
        count = write_csv(info_json_path, args.output)

        if args.keep_json:
            kept_path = os.path.basename(info_json_path)
            os.replace(info_json_path, kept_path)
            print(f"Kept raw data at: {kept_path}")

    print(f"Done. Wrote {count} comments to {args.output}")


if __name__ == "__main__":
    main()
