
import os
import shutil

SOURCE = "src"
OUTPUT = "build_src"

if os.path.exists(OUTPUT):
    shutil.rmtree(OUTPUT)

os.makedirs(OUTPUT)

SERVICES = [
    "ServerScriptService",
    "ReplicatedStorage",
    "ServerStorage",
    "StarterGui",
    "StarterPack",
    "StarterPlayer/StarterPlayerScripts",
    "StarterPlayer/StarterCharacterScripts",
    "Workspace",
    "Lighting",
    "SoundService"
]

for service in SERVICES:
    os.makedirs(os.path.join(OUTPUT, service), exist_ok=True)

if os.path.exists(SOURCE):
    for root, dirs, files in os.walk(SOURCE):
        for filename in files:
            old_path = os.path.join(root, filename)
            relative = os.path.relpath(old_path, SOURCE)

            if filename.endswith(".script.luau"):
                new_name = filename[:-len(".script.luau")] + ".server.luau"
            elif filename.endswith(".local.luau"):
                new_name = filename[:-len(".local.luau")] + ".client.luau"
            elif filename.endswith(".module.luau"):
                new_name = filename[:-len(".module.luau")] + ".luau"
            else:
                new_name = filename

            destination = os.path.join(
                OUTPUT,
                os.path.dirname(relative),
                new_name
            )

            os.makedirs(os.path.dirname(destination), exist_ok=True)
            shutil.copy2(old_path, destination)

print("Luau conversion preparation complete!")
