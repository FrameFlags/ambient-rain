"""Change an existing video's visibility using the repo secret.

Usage (in CI, with YOUTUBE_CLIENT_JSON set):
  python3 scripts/set_privacy.py --video-id ID --privacy public
"""
import argparse
import json
import os

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video-id", required=True)
    ap.add_argument("--privacy", required=True,
                    choices=["public", "unlisted", "private"])
    a = ap.parse_args()

    auth = json.loads(os.environ["YOUTUBE_CLIENT_JSON"])
    creds = Credentials(token=None,
                        refresh_token=auth["refresh_token"],
                        token_uri="https://oauth2.googleapis.com/token",
                        client_id=auth["client_id"],
                        client_secret=auth["client_secret"],
                        scopes=SCOPES)
    yt = build("youtube", "v3", credentials=creds)
    yt.videos().update(
        part="status",
        body={"id": a.video_id, "status": {"privacyStatus": a.privacy}},
    ).execute()
    print(f"[privacy] {a.video_id} -> {a.privacy}")


if __name__ == "__main__":
    main()
