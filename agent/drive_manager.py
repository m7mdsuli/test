from datetime import datetime
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from dotenv import set_key

import config

SCOPES = [
    "https://www.googleapis.com/auth/drive",
    "https://www.googleapis.com/auth/documents",
    "https://www.googleapis.com/auth/spreadsheets",
]

SHEET_HEADERS = [
    "#", "عنوان الفكرة", "تاريخ الكتابة", "النوع", "المنصة",
    "رابط السكريبت", "الحالة", "ملاحظات / الأداء",
]


def _get_credentials() -> Credentials:
    creds = None
    token_path = Path(config.GOOGLE_TOKEN_PATH)

    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                config.GOOGLE_CREDENTIALS_PATH, SCOPES
            )
            creds = flow.run_local_server(port=0)
        token_path.write_text(creds.to_json())

    return creds


class DriveManager:
    def __init__(self):
        creds = _get_credentials()
        self.drive = build("drive", "v3", credentials=creds)
        self.docs = build("docs", "v1", credentials=creds)
        self.sheets = build("sheets", "v4", credentials=creds)
        self.folder_id = config.DRIVE_FOLDER_ID or self._get_or_create_folder()
        self.sheet_id = config.SHEETS_LOG_ID or self._get_or_create_log_sheet()

    # ── Drive folder ──────────────────────────────────────────────────────────

    def _get_or_create_folder(self) -> str:
        q = (
            f"name='{config.DRIVE_FOLDER_NAME}' "
            "and mimeType='application/vnd.google-apps.folder' "
            "and trashed=false"
        )
        res = self.drive.files().list(q=q, fields="files(id)").execute()
        files = res.get("files", [])

        if files:
            folder_id = files[0]["id"]
        else:
            meta = {
                "name": config.DRIVE_FOLDER_NAME,
                "mimeType": "application/vnd.google-apps.folder",
            }
            folder_id = self.drive.files().create(body=meta, fields="id").execute()["id"]

        if config.ENV_FILE.exists():
            set_key(str(config.ENV_FILE), "DRIVE_FOLDER_ID", folder_id)
        return folder_id

    # ── Google Sheets log ─────────────────────────────────────────────────────

    def _get_or_create_log_sheet(self) -> str:
        q = (
            f"name='{config.SHEETS_LOG_NAME}' "
            "and mimeType='application/vnd.google-apps.spreadsheet' "
            "and trashed=false"
        )
        res = self.drive.files().list(q=q, fields="files(id)").execute()
        files = res.get("files", [])

        if files:
            sheet_id = files[0]["id"]
        else:
            meta = {
                "name": config.SHEETS_LOG_NAME,
                "mimeType": "application/vnd.google-apps.spreadsheet",
                "parents": [self.folder_id],
            }
            sheet_id = self.drive.files().create(body=meta, fields="id").execute()["id"]
            self._init_sheet_headers(sheet_id)

        if config.ENV_FILE.exists():
            set_key(str(config.ENV_FILE), "SHEETS_LOG_ID", sheet_id)
        return sheet_id

    def _init_sheet_headers(self, sheet_id: str):
        self.sheets.spreadsheets().values().update(
            spreadsheetId=sheet_id,
            range="A1",
            valueInputOption="RAW",
            body={"values": [SHEET_HEADERS]},
        ).execute()

        # Bold + colour the header row
        self.sheets.spreadsheets().batchUpdate(
            spreadsheetId=sheet_id,
            body={
                "requests": [
                    {
                        "repeatCell": {
                            "range": {"sheetId": 0, "startRowIndex": 0, "endRowIndex": 1},
                            "cell": {
                                "userEnteredFormat": {
                                    "backgroundColor": {
                                        "red": 0.07, "green": 0.46, "blue": 0.87
                                    },
                                    "textFormat": {
                                        "bold": True,
                                        "foregroundColor": {"red": 1, "green": 1, "blue": 1},
                                    },
                                    "horizontalAlignment": "CENTER",
                                }
                            },
                            "fields": "userEnteredFormat(backgroundColor,textFormat,horizontalAlignment)",
                        }
                    }
                ]
            },
        ).execute()

    # ── Public helpers ────────────────────────────────────────────────────────

    def get_existing_topics(self) -> list[str]:
        res = self.sheets.spreadsheets().values().get(
            spreadsheetId=self.sheet_id, range="B2:B1000"
        ).execute()
        return [row[0] for row in res.get("values", []) if row]

    def create_script_doc(
        self,
        title: str,
        short_script: str = None,
        long_script: str = None,
    ) -> str:
        today = datetime.now().strftime("%Y-%m-%d")
        doc_title = f"🎬 {title} — {today}"

        doc_id = self.docs.documents().create(body={"title": doc_title}).execute()[
            "documentId"
        ]

        # Move into the scripts folder
        self.drive.files().update(
            fileId=doc_id,
            addParents=self.folder_id,
            removeParents="root",
            fields="id",
        ).execute()

        # Build the full text in one pass
        lines = []
        lines.append(f"🎬 {title}\n")
        lines.append(f"📅 تاريخ الكتابة: {today}\n\n")

        if short_script:
            lines.append("══════════════════════════════════════════\n")
            lines.append("📱 سكريبت قصير — ريلز / شورتس (60-90 ثانية)\n")
            lines.append("══════════════════════════════════════════\n\n")
            lines.append(short_script.strip() + "\n\n")

        if long_script:
            lines.append("══════════════════════════════════════════\n")
            lines.append("🎥 سكريبت طويل — يوتيوب / لينكدإن (8-12 دقيقة)\n")
            lines.append("══════════════════════════════════════════\n\n")
            lines.append(long_script.strip() + "\n")

        full_text = "".join(lines)

        # Insert text then set RTL direction for the whole body
        self.docs.documents().batchUpdate(
            documentId=doc_id,
            body={
                "requests": [
                    {"insertText": {"location": {"index": 1}, "text": full_text}},
                    {
                        "updateParagraphStyle": {
                            "range": {
                                "startIndex": 1,
                                "endIndex": len(full_text) + 1,
                            },
                            "paragraphStyle": {"direction": "RIGHT_TO_LEFT"},
                            "fields": "direction",
                        }
                    },
                ]
            },
        ).execute()

        return f"https://docs.google.com/document/d/{doc_id}/edit"

    def log_script(
        self, title: str, script_type: str, platform: str, doc_url: str
    ):
        # Find next empty row
        res = self.sheets.spreadsheets().values().get(
            spreadsheetId=self.sheet_id, range="A:A"
        ).execute()
        next_row = len(res.get("values", [])) + 1
        row_num = next_row - 1  # exclude header

        type_label = {
            "short": "قصير (ريلز)",
            "long": "طويل (يوتيوب)",
            "both": "قصير + طويل",
        }.get(script_type, script_type)

        self.sheets.spreadsheets().values().append(
            spreadsheetId=self.sheet_id,
            range="A1",
            valueInputOption="RAW",
            body={
                "values": [[
                    row_num,
                    title,
                    datetime.now().strftime("%Y-%m-%d"),
                    type_label,
                    platform,
                    doc_url,
                    "مكتوب ✅",
                    "",
                ]]
            },
        ).execute()
