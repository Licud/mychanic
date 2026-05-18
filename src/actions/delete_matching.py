import os
import fnmatch


def run(settings: dict):
    path = settings["path"]
    pattern = settings["pattern"]
    skip = settings.get("skip", [])

    if not os.path.exists(path):
        print(f"👻 Folder not found at {path}, skipping...")
        return

    if isinstance(skip, str):
        skip = [skip]

    print(f"🗑️ Deleting files matching '{pattern}' in {path}...")

    deleted = 0
    for item in os.listdir(path):
        if item in skip:
            continue

        if fnmatch.fnmatch(item, pattern):
            item_path = os.path.join(path, item)
            os.remove(item_path)
            print(f"   💨 Jettisoned: {item}")
            deleted += 1

    print(f"✅ {deleted} file(s) deleted!")
