from pathlib import Path

from app import App
from storage import Storage


if __name__ == "__main__":
    storage = Storage(Path(__file__).with_name("grades.csv"))
    App(storage).run()
