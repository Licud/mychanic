import os
import zipfile


def run(settings: dict):
    path = settings["path"]
    skip = settings.get("skip", [])

    if not os.path.exists(path):
        print(f"👻 Folder not found at {path}, skipping...")
        return

    if isinstance(skip, str):
        skip = [skip]

    print(f"📦 Extracting all zips in {path}...")

    for item in os.listdir(path):
        if not item.endswith(".zip") or item in skip:
            continue

        item_path = os.path.join(path, item)
        target_folder = os.path.join(path, os.path.splitext(item)[0])

        print(f"📂 Extracting {item} → {target_folder}...")

        with zipfile.ZipFile(item_path, "r") as z:
            z.extractall(target_folder)

        os.remove(item_path)

    print(f"✅ All zips extracted and cleaned up!")
