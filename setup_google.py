#!/usr/bin/env python3
"""
One-time Google OAuth setup.
Run this before using main.py for the first time.

Steps:
  1. Go to https://console.cloud.google.com/
  2. Create/select a project
  3. Enable: Google Drive API, Google Docs API, Google Sheets API
  4. APIs & Services → Credentials → Create OAuth 2.0 Client ID → Desktop app
  5. Download JSON → save as credentials.json in this folder
  6. Run: python setup_google.py
"""

from pathlib import Path
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = [
    "https://www.googleapis.com/auth/drive",
    "https://www.googleapis.com/auth/documents",
    "https://www.googleapis.com/auth/spreadsheets",
]


def main():
    creds_path = input(
        "Path to credentials JSON file [credentials.json]: "
    ).strip() or "credentials.json"

    if not Path(creds_path).exists():
        print(f"\n❌ Not found: {creds_path}")
        print(__doc__)
        return

    print("\n🔐 Opening browser for Google authentication...")
    flow = InstalledAppFlow.from_client_secrets_file(creds_path, SCOPES)
    creds = flow.run_local_server(port=0)

    Path("token.json").write_text(creds.to_json())
    print("\n✅ token.json saved — you can now run: python main.py")


if __name__ == "__main__":
    main()
