import os


def run(settings: dict):
    path = settings["path"]

    print(f"📁 Creating folder {path}...")
    os.makedirs(path, exist_ok=True)
    print(f"✅ Folder ready!")
