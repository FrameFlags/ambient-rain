"""Local orchestrator: long renders happen on GitHub in parallel, never here.

Your laptop only triggers the workflow and watches it. Download the
`review-10min` artifact to review locally.

Usage:
  python3 make_long.py --hours 12
  python3 make_long.py --hours 12 --resolution 4K --crf 22
  python3 make_long.py --hours 12 --privacy unlisted   # uploads when finished
  python3 make_long.py --hours 12 --no-upload          # render only
"""
import argparse
import re
import subprocess
import sys
import time


def run(cmd, capture=False):
    print("+", " ".join(cmd))
    r = subprocess.run(cmd, capture_output=capture, text=True)
    if r.returncode != 0:
        if capture:
            print(r.stdout[-3000:])
            print(r.stderr[-3000:], file=sys.stderr)
        sys.exit(r.returncode)
    return r.stdout if capture else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", choices=["1", "8", "12", "24"], default="12")
    ap.add_argument("--resolution", choices=["1080p", "4K"], default="1080p")
    ap.add_argument("--crf", choices=["18", "20", "22", "24", "26", "28"], default="24")
    ap.add_argument("--runner", choices=["ubuntu-latest", "ubuntu-4-core", "ubuntu-8-core"],
                    default="ubuntu-latest")
    ap.add_argument("--privacy", choices=["private", "unlisted", "public"], default="private")
    ap.add_argument("--no-upload", action="store_true",
                    help="Render only, do not upload (default is upload when finished)")
    a = ap.parse_args()

    out = run(["gh", "workflow", "run", "render-upload.yml",
               "-f", f"hours={a.hours}",
               "-f", f"resolution={a.resolution}",
               "-f", f"crf={a.crf}",
               "-f", f"runner={a.runner}",
               "-f", f"upload={'no' if a.no_upload else 'yes'}",
               "-f", f"privacy={a.privacy}"], capture=True)
    time.sleep(8)
    runs = run(["gh", "run", "list", "--workflow", "render-upload.yml",
                "--limit", "1", "--json", "databaseId", "-q", ".[0].databaseId"],
               capture=True).strip()
    print(f"run id: {runs} — watching (Ctrl+C to stop watching, the cloud keeps going)...")
    run(["gh", "run", "watch", runs])
    log = run(["gh", "run", "view", runs, "--log"], capture=True)
    m = re.search(r"https://www\.youtube\.com/watch\?v=[\w-]+", log)
    if m:
        print(f"\nYouTube: {m.group(0)}")
    else:
        print("\nRender-only. Download the review-10min artifact; no video uploaded.")


if __name__ == "__main__":
    main()
