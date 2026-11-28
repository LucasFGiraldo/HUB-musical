import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env")

SPOTIFY_CLIENT_ID = os.environ.get("SPOTIFY_CLIENT_ID", "")
SPOTIFY_REDIRECT_URI = os.environ.get("SPOTIFY_REDIRECT_URI", "http://127.0.0.1:8888/callback")
DATA_DIR =(ROOT / os.environ.get("HUB_DATA_DIR", "data")).resolve()
FRONTEND_DIR = ROOT / "frontend"
# "off" num servidor que não enxerga a rede de casa (ex.: dentro de uma máquina virtual): sem presença do iPhone
PRESENCE_ENABLED = os.environ.get("HUB_PRESENCE", "on").lower() not in ("off", "0", "false", "no")
