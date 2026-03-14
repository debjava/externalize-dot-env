import os
from pathlib import Path

from dotenv import load_dotenv

# Portable approach: find app.env by searching up from current script location
script_dir = Path(__file__).parent
print(f"script dir: {script_dir}")
env_file = script_dir.parent.parent / "app.env"
load_dotenv(env_file)


def display_app_config():
    app_name = os.getenv("APP_NAME")
    app_version = os.getenv("APP_VERSION")
    release_date = os.getenv("RELEASE_DATE")
    print(f"App Name: {app_name}")
    print(f"App Version: {app_version}")
    print(f"Release Date: {release_date}")

if __name__ == "__main__":
    display_app_config()