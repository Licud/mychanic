import os
import shutil


def run(settings: dict):
    path = settings["path"]

    if not os.path.exists(path):
        print(f"👻 Nothing to delete at {path}, moving on...")
        return

    if os.path.isdir(path):
        shutil.rmtree(path)
        print(f"💥 Folder obliterated: {path}")
    else:
        os.remove(path)
        print(f"🗑️ File deleted: {path}")
