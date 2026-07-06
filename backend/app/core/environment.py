import os

def get_environment() -> str:
    return os.getenv("KAIRA_ENV", "development").lower()
