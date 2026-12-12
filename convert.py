
import json
from pathlib import Path

ROOT = Path(__file__).parent
PROJECT = ROOT / "default.project.json"

SYNC_RULES = [
    {
        "pattern": "*.server.luau",
        "use": "serverScript",
        "suffix": ".server.luau"
    },
    {
        "pattern": "*.client.luau",
        "use": "moduleScript",
        "suffix": ".client.luau"
    },
    {
        "pattern": "*.local.luau",
        "use": "clientScript",
        "suffix": ".local.luau"
    }
]

def main():
    if not PROJECT.exists():
        print("ERROR: default.project.json not found!")
        return

    with PROJECT.open("r", encoding="utf-8") as f:
        config = json.load(f)

    config["syncRules"] = SYNC_RULES

    with PROJECT.open("w", encoding="utf-8") as f:
        json.dump(config, f, indent=4)

    print("Rojo configuration updated!")
    print("server.luau = Script")
    print("client.luau = ModuleScript")
    print("local.luau = LocalScript")

if __name__ == "__main__":
    main()
