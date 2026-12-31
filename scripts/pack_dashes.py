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
VERSION = "1.2.0"
HURACAN = "lamborghini-huracan-gt3-iracing"
DASHES = (
    "default/gt-default",
    "gt3-iracing/aston-martin-vantage-gt3-iracing",
    "gt3-iracing/audi-r8-lms-gt3-iracing",
    "gt3-iracing/bmw-m4-gt3-iracing",
    "gt3-iracing/corvette-z06-gt3r-iracing",
    "gt3-iracing/ferrari-296-gt3-iracing",
    "gt3-iracing/ford-mustang-gt3-iracing",
    "gt3-iracing/lamborghini-huracan-gt3-iracing",
    "gt3-iracing/lamborghini-temerario-gt3-iracing",
    "gt3-iracing/mclaren-720s-gt3-iracing",
    "gt3-iracing/mercedes-amg-gt3-iracing",
    "gt3-iracing/porsche-911-gt3-r-iracing",
)

# Keep the credit embedded in each exported file, even when it is shared on its own.
CREDITS = {
    "aston-martin-vantage-gt3-iracing": (
        'Aston Martin Vantage GT3 EVO for iRacing by Skuldgerry. '
        'Layout reference: iRacing user manual, pp. 7–8.'
    ),
    "ferrari-296-gt3-iracing": (
        'iRacing version by Skuldgerry. Original LMU reference: '
        'Redadeg\'s SimHub dash "LMGT3 Ferrari 296",'
        ' https://lmu-dashboards.com'
    ),
    "ford-mustang-gt3-iracing": (
        'iRacing version by Skuldgerry. Original LMU reference: '
        'Redadeg\'s SimHub dash "LMGT3 Ford Mustang GT3",'
        ' https://lmu-dashboards.com'
    ),
    "mclaren-720s-gt3-iracing": (
        'iRacing version by Skuldgerry. Original LMU reference: '
        'Redadeg\'s SimHub dash "LMGT3 McLaren 720S GT3 Evo",'
        ' https://lmu-dashboards.com'
    ),
    "mercedes-amg-gt3-iracing": (
        'iRacing version by Skuldgerry. Original LMU reference: '
        'Redadeg\'s SimHub dash "LMGT3 Mercedes AMG GT3",'
        ' https://lmu-dashboards.com'
    ),
    "porsche-911-gt3-r-iracing": (
        'iRacing version by Skuldgerry. Original LMU reference: '
        'Redadeg\'s SimHub dash "LMGT3 Porsche 911 GT3 R - standard size DDU",'
        ' https://lmu-dashboards.com'
    ),
}


def build(exe, work, full_gate):
    files = {}
    for stem in DASHES:
        path = ROOT / "dashes" / (stem + ".json")
        item = json.loads(path.read_text(encoding="utf-8-sig"))
        if item["Id"] != path.stem or item["Author"] != "Skuldgerry" or item["FrameRate"] != 60:
            raise ValueError(f"{path.name} has unexpected metadata")
        if item.get("Source") != CREDITS.get(path.stem) or item.get("ScriptsFolder"):
            raise ValueError(f"Check the credit and embedded formulas in {path.name}")
        images = set(item.get("Images", {}))
        used = {e["Image"] for e in item["Elements"] if e.get("Type") == "image"}
        if images != used or any(k.startswith("logo-") for k in images):
            raise ValueError(f"Check the embedded images in {path.name}")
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
        for field in ("Id", "Author", "Source", "FrameRate", "Pages", "PageSets",
                      "PagedBindings", "Images", "NativeBackground", "WideTiles"):
            if check.get(field) != item.get(field):
                raise ValueError(f"{path.name} changed {field} during export")
        if len(check["Elements"]) != len(item["Elements"]):
            raise ValueError(f"{path.name} lost elements during export")
        for a, b in zip(item["Elements"], check["Elements"]):
            for field in ("Name", "Bind", "ColorBind", "Visible", "Watch", "Image", "UpdateHz"):
                if field in a and a[field] != b.get(field):
                    raise ValueError(f"{path.name} changed {field} in {a.get('Name')} during export")
        files[path.stem + ".fxdash.json"] = data
    return files


# Only these layouts pass the official 0.8.1 timing and signal checks at 30 Hz.
OFFICIAL = (
    "gt-default",
    "audi-r8-lms-gt3-iracing",
    "bmw-m4-gt3-iracing",
    "corvette-z06-gt3r-iracing",
    "ford-mustang-gt3-iracing",
    "lamborghini-huracan-gt3-iracing",
    "mclaren-720s-gt3-iracing",
)


def for_official(files):
    result = {}
    for ident in OFFICIAL:
        name = ident + ".fxdash.json"
        item = json.loads(files[name])
        item["FrameRate"] = 30
        if ident == "bmw-m4-gt3-iracing":
            # Official 0.8.1 shares one font across ABS, TC and fractional brake bias.
            popup, = [e for e in item["Elements"] if e["Type"] == "popup" and e["Name"] == "Driver setting"]
            popup["ValueFont"] = 35
        result[name] = (json.dumps(item, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode()
    return result


def write_archive(path, files):
    with zipfile.ZipFile(path, "w") as pack:
        for name, data in sorted(files.items()):
            info = zipfile.ZipInfo(name)
            info.compress_type = zipfile.ZIP_DEFLATED
            pack.writestr(info, data, compresslevel=9)
    with zipfile.ZipFile(path) as pack:
        if sorted(pack.namelist()) != sorted(files) or any(pack.read(n) != d for n, d in files.items()):
            raise ValueError(f"{path.name} differs from its exports")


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
        compatible = "fx-unleashed-0.8.1-dashes-30hz-" + VERSION + ".zip"
        write_archive(work / archive, files)
        write_archive(work / compatible, for_official(files))
        for name, data in files.items():
            (work / name).write_bytes(data)
        for name in [*files, archive, compatible]:
            (work / name).replace(out / name)
        print(f"Checked {len(files)} Enhanced and {len(OFFICIAL)} official layouts in {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
