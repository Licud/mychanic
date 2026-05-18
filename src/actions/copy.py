import os
import shutil


def run(settings: dict):
    source = settings["source"]
    destination = settings["destination"]

    if not os.path.exists(source):
        print(f"👻 Source not found at {source}, skipping...")
        return

    print(f"📋 Copying {source} → {destination}...")

    if os.path.isdir(source):
        shutil.copytree(source, destination, dirs_exist_ok=True)
    else:
        os.makedirs(os.path.dirname(destination), exist_ok=True)
        shutil.copy2(source, destination)

    print(f"✅ Copy complete!")
