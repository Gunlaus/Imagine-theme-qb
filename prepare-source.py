"""Check out the exact qBittorrent revision used by Imagine and apply its UI patch."""
import argparse
from pathlib import Path
import subprocess

UPSTREAM = "https://github.com/qbittorrent/qBittorrent.git"
REVISION = "f3cfbccd42dc07e7aa174b525f6d6dfd2d0595a0"
TAG = "release-5.3.1"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="New directory for the patched source")
    target = parser.parse_args().directory.resolve()
    if target.exists():
        parser.error(f"the source directory already exists: {target}")
    patch = Path(__file__).resolve().parent / "patches" / "imagine-desktop.patch"
    subprocess.run(["git", "-c", "core.autocrlf=false", "clone", "--depth", "1", "--branch", TAG, UPSTREAM, str(target)], check=True)
    actual = subprocess.check_output(["git", "-C", str(target), "rev-parse", "HEAD"], text=True).strip()
    if actual != REVISION:
        raise SystemExit(f"Unexpected upstream revision: {actual}. Expected {REVISION}.")
    patch_data = patch.read_bytes().replace(b"\r\n", b"\n")
    subprocess.run(["git", "-C", str(target), "apply", "--check", "-"], input=patch_data, check=True)
    subprocess.run(["git", "-C", str(target), "apply", "-"], input=patch_data, check=True)

if __name__ == "__main__":
    main()
