from pathlib import Path

TOKEN_LIMIT = 8000
COMPRESSION_THRESHOLD = int(TOKEN_LIMIT * 0.75)
MODEL_NAME = 'glm-4.7'

DATA_DIR = Path(__file__).parent.parent / 'data'
PLANS_DIR = DATA_DIR / 'plans'
SESSIONS_DIR = DATA_DIR / 'sessions'