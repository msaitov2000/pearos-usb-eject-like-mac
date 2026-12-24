#!/usr/bin/env python3
import os
import time
import json
import subprocess
from pathlib import Path

desktop = Path(subprocess.check_output(
    ["xdg-user-dir", "DESKTOP"], text=True
).strip())

while True:
    try:
        data = json.loads(subprocess.check_output(
            ["lsblk", "-J", "-o",
             "NAME,TRAN,MOUNTPOINT,LABEL,TYPE"],
            text=True
        ))

        active = set()

        for disk in data["blockdevices"]:
            if disk.get("tran") != "usb":
                continue

            for part in disk.get("children", [disk]):
                mount = part.get("mountpoint")
                if not mount:
                    continue

                name = part.get("label") or part["name"]
                link = desktop / ("USB-" + part["name"] + ".desktop")
                active.add(link)

                link.write_text(
                    "[Desktop Entry]\n"
                    "Type=Link\n"
                    f"Name={name}\n"
                    f"URL={Path(mount).as_uri()}\n"
                    "Icon=drive-removable-media-usb\n"
                )

        for link in desktop.glob("USB-*.desktop"):
            if link not in active:
                link.unlink()

    except Exception as error:
        print(error)

    time.sleep(3)
