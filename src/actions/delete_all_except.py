import os
import shutil


def run(settings: dict):
    path = settings["path"]
    keep = settings["keep"]

    if not os.path.exists(path):
        print(f"👻 Folder not found at {path}, skipping...")
        return

    if isinstance(keep, str):
        keep = [keep]

    keep_paths = {os.path.join(path, k) for k in keep}

    print(f"🧹 Clearing {path}, sparing: {keep}...")

    for item in os.listdir(path):
        item_path = os.path.join(path, item)

        if item_path in keep_paths:
            continue

        if os.path.isdir(item_path):
            shutil.rmtree(item_path)
        else:
            os.remove(item_path)

    print(f"✅ Done, only the chosen ones remain!")
