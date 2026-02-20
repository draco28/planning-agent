from pathlib import Path

from dotenv import load_dotenv
from os import getenv

load_dotenv()

TOKEN_LIMIT = 8000
COMPRESSION_THRESHOLD = int(TOKEN_LIMIT * 0.75)

API_KEY = getenv("GLM_API_KEY")
BASE_URL = getenv("GLM_BASE_URL")
MODEL_NAME = 'glm-4.7'

DATA_DIR = Path(__file__).parent.parent / 'data'
PLANS_DIR = DATA_DIR / 'plans'
SESSIONS_DIR = DATA_DIR / 'sessions'