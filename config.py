import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

AIXPLAIN_API_KEY = os.getenv("AIXPLAIN_API_KEY")
MOHAMMADMHSULIMAN_SKILL_ID = os.getenv("MOHAMMADMHSULIMAN_SKILL_ID")

GOOGLE_CREDENTIALS_PATH = os.getenv("GOOGLE_CREDENTIALS_PATH", "credentials.json")
GOOGLE_TOKEN_PATH = os.getenv("GOOGLE_TOKEN_PATH", "token.json")

DRIVE_FOLDER_NAME = "Arabic Video Scripts - سكريبتات محمد سليمان"
SHEETS_LOG_NAME = "Script Ideas Log - سجل أفكار السكريبتات"

DRIVE_FOLDER_ID = os.getenv("DRIVE_FOLDER_ID", "")
SHEETS_LOG_ID = os.getenv("SHEETS_LOG_ID", "")

NEWS_AGENT_ID = os.getenv("NEWS_AGENT_ID", "")
SCRIPT_AGENT_ID = os.getenv("SCRIPT_AGENT_ID", "")

ENV_FILE = Path(".env")
