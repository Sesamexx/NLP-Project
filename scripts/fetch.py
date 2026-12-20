"""Fetch and verify the QuAC development data and pinned Qwen3 assets."""

import argparse
import hashlib
import shutil
import tempfile
import urllib.request
from pathlib import Path

REVISION = "70d244cc86ccca08cf5af4e1e306ecf908b1ad5e"
QUAC = "https://s3.amazonaws.com/my89public/quac/val_v0.2.json"
MODEL = f"https://huggingface.co/Qwen/Qwen3-1.7B/resolve/{REVISION}/"


def verify(path, expected):
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != expected:
            raise ValueError(f"Checksum mismatch for {path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--weights", action="store_true", help="Also fetch both weight shards")
    parser.add_argument("--root", type=Path, default=Path("."))
    args = parser.parse_args()
    manifest = Path(__file__).resolve().parents[1] / "SHA256SUMS"
    for line in manifest.read_text(encoding="ascii").splitlines():
        expected, name = line.split()
        if name.endswith(".safetensors") and not args.weights:
            continue
        path = args.root / name
        path.parent.mkdir(exist_ok=True, parents=True)
        if path.exists():
            verify(path, expected)
        else:
            url = QUAC if name.startswith("raw/") else MODEL + path.name
            with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
                target = Path(tmp) / path.name
                with urllib.request.urlopen(url, timeout=180) as src, target.open("wb") as dest:
                    shutil.copyfileobj(src, dest, 1024 * 1024)
                verify(target, expected)
                target.replace(path)
        print("Verified", name, flush=True)


if __name__ == "__main__":
    main()
