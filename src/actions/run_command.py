import subprocess


def run(settings: dict):
    command = settings["command"]
    ignore_errors = settings.get("ignore_errors", False)

    print(f"⚙️ Running: {command}")

    result = subprocess.run(command, capture_output=True, text=True, shell=True)

    if result.stdout:
        print(result.stdout.strip())

    if result.returncode != 0:
        if ignore_errors:
            print(f"⚠️ Command exited with code {result.returncode}, ignoring...")
        else:
            raise Exception(f"🚨 Command failed with code {result.returncode}: {result.stderr.strip()}")
    else:
        print(f"✅ Command completed successfully!")
