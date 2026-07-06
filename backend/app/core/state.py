from dataclasses import dataclass
from typing import Any, Optional
from fastapi import FastAPI

@dataclass
class AppState:
    container: Any = None

def get_app_state(app: FastAPI) -> AppState:
    if not hasattr(app.state, "kaira"):
        app.state.kaira = AppState()
    return app.state.kaira
