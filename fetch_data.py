"""Download the paper's three supplementary MATLAB files (S1-S3) from PLOS into data/.

They are about 11 MB each and are published under the article's CC BY 4.0 licence. They are not
committed here; replay.py checks the committed transcription without them, and also every cell
of the three files when they are present. Each download is checked against its SHA-256.
"""
import hashlib
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
URL = "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0315322.{}"
FILES = {   # file id: (paper's name for it, SHA-256 of the published file)
    "s001": ("S1 File coldChainDataA", "55d448c2fe5980c679593c0d1d2ee5631446a37d7a027e08d077ce5fb94c40d3"),
    "s002": ("S2 File coldChainDataD", "991c1c2bf0ff32e987fc2f12b5db384fc45d53151a16da4c5c6e38e24b947ddb"),
    "s003": ("S3 File coldChainDataF", "7b3caf9d47a01114fb64119b2c35e764faef2457258112e7b106936cc6a70927"),
}

(HERE / "data").mkdir(exist_ok=True)
bad = 0
for fid, (name, sha) in FILES.items():
    path = HERE / "data" / f"pone.0315322.{fid}.mat"
    if not (path.exists() and hashlib.sha256(path.read_bytes()).hexdigest() == sha):
        print(f"downloading {name} -> data/{path.name}")
        urllib.request.urlretrieve(URL.format(fid), path)
    ok = hashlib.sha256(path.read_bytes()).hexdigest() == sha
    bad += not ok
    print(f"data/{path.name} ({name}): {'SHA-256 matches' if ok else 'SHA-256 DIFFERS'}")
sys.exit(1 if bad else 0)
