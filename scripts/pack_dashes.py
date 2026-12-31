#!/usr/bin/env python3
"""Build a local release with Enhanced's file-import checks. No upload or installation."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
VERSION = "1.1.0"
HURACAN = "lamborghini-huracan-gt3-iracing"
DASHES = (
    "default/gt-default",
    "gt3-iracing/audi-r8-lms-gt3-iracing",
    "gt3-iracing/bmw-m4-gt3-iracing",
    "gt3-iracing/corvette-z06-gt3r-iracing",
    "gt3-iracing/" + HURACAN,
    "gt3-iracing/lamborghini-temerario-gt3-iracing",
)


def build(exe, work, full_gate):
    files = {}
    for stem in DASHES:
        path = ROOT / "dashes" / (stem + ".json")
        item = json.loads(path.read_text(encoding="utf-8-sig"))
        if item["Id"] != path.stem or item["Author"] != "Skuldgerry" or item["FrameRate"] != 60:
            raise ValueError(f"{path.name} has unexpected metadata")
        if item.get("Source") or item.get("ScriptsFolder") or any(
                k.startswith("logo-") for k in item.get("Images", {})):
            raise ValueError(f"Check the source and images in {path.name}")
        if full_gate:
            flags = ["--ram"] if path.stem == HURACAN else []
            subprocess.run([exe, "gate", path, "--pad", "10,20", "--out",
                            ROOT / "out" / "checks" / path.stem, *flags], check=True)

        # The local package command serializes the dash and checks it with LibraryClient.Check,
        # including the script allow-list enforced by DashShare.Read when a driver imports it.
        subprocess.run([exe, "package", path, work, "--id", path.stem, "--license", "MIT",
                        "--version", VERSION, "--min-plugin", "0.8.12"], check=True,
                       stdout=subprocess.DEVNULL)
        data = (work / "dashes" / path.stem / "dash.json").read_bytes()
        check = json.loads(data)
        for field in ("Id", "Author", "FrameRate", "Pages", "Images", "NativeBackground", "WideTiles"):
            if check.get(field) != item.get(field):
                raise ValueError(f"{path.name} changed {field} during export")
        if len(check["Elements"]) != len(item["Elements"]):
            raise ValueError(f"{path.name} lost elements during export")
        files[path.stem + ".fxdash.json"] = data
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gate", action="store_true", help="also run the long wheel simulations")
    args = parser.parse_args()
    exe = os.environ.get("FXDASH_EXE")
    if not exe or not Path(exe).is_file():
        parser.error("Set FXDASH_EXE to the Enhanced 0.8.12 build of fxdash.exe")
    out = ROOT / "out" / "release" / ("dashes-" + VERSION)
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out) as folder:
        work = Path(folder)
        files = build(exe, work, args.gate)
        archive = "all-dashes-" + VERSION + ".zip"
        with zipfile.ZipFile(work / archive, "w") as pack:
            for name, data in sorted(files.items()):
                (work / name).write_bytes(data)
                info = zipfile.ZipInfo(name)
                info.compress_type = zipfile.ZIP_DEFLATED
                pack.writestr(info, data, compresslevel=9)
        with zipfile.ZipFile(work / archive) as pack:
            if sorted(pack.namelist()) != sorted(files) or any(pack.read(n) != d for n, d in files.items()):
                raise ValueError("The pack differs from the individual exports")
        for name in [*files, archive]:
            (work / name).replace(out / name)
        print(f"Checked {len(files)} dashboards in {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
