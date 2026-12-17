#!/usr/bin/env python3
import requests
import json
import subprocess
from pathlib import Path

script_dir = Path(__file__).resolve().parent
SETTINGS_PATH = f"{script_dir}/immichframe/config/Settings.json"
API_KEY_PATH = f"{script_dir}/update-shared-albums-api-key"

with open(API_KEY_PATH, "r") as a:
    key = a.read()

response = requests.get(
    "https://immich.mendess.xyz/api/albums?shared=true",
    headers={"x-api-key": key.strip()},
).json()

for a in response:
    print(a["albumName"])

album_ids = [a["id"] for a in response]

with open(SETTINGS_PATH) as f:
    config = json.load(f)

config["Accounts"][0]["Albums"] = album_ids

tmp_settings = Path(f"{SETTINGS_PATH}.tmp")
with open(tmp_settings, "w") as f:
    json.dump(config, f, indent=2)

tmp_settings.rename(SETTINGS_PATH)


subprocess.run(["docker", "compose", "restart", "immichframe"])
