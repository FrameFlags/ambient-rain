"""Set a custom thumbnail on an existing video using the repo secret.

Usage (in CI, with YOUTUBE_CLIENT_JSON set):
  python3 scripts/set_thumbnail.py --video-id ID --file assets/thumbnail_12h.jpg
"""
import argparse
import json
import os

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video-id", required=True)
    ap.add_argument("--file", required=True)
    a = ap.parse_args()

    auth = json.loads(os.environ["YOUTUBE_CLIENT_JSON"])
    creds = Credentials(token=None,
                        refresh_token=auth["refresh_token"],
                        token_uri="https://oauth2.googleapis.com/token",
                        client_id=auth["client_id"],
                        client_secret=auth["client_secret"],
                        scopes=SCOPES)
    yt = build("youtube", "v3", credentials=creds)
    media = MediaFileUpload(a.file, mimetype="image/jpeg")
    yt.thumbnails().set(videoId=a.video_id, media_body=media).execute()
    print(f"[thumbnail] set {a.file} on {a.video_id}")


if __name__ == "__main__":
    main()
