import os
import zipfile


def run(settings: dict):
    path = settings["path"]
    destination = settings.get("destination", os.path.dirname(path))

    if not os.path.exists(path):
        print(f"👻 Zip not found at {path}, skipping...")
        return

    print(f"📦 Extracting {path} to {destination}...")

    with zipfile.ZipFile(path, "r") as z:
        z.extractall(destination)

    print(f"✅ Extracted successfully!")
