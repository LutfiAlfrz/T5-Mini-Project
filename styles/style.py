import os

_QSS_PATH = os.path.join(os.path.dirname(__file__), "style.qss")

def load_stylesheet() -> str:
    with open(_QSS_PATH, "r", encoding="utf-8") as f:
        return f.read()