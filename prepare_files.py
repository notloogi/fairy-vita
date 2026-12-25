#!/usr/bin/env python3
"""Make the "fairy" folder for the PS Vita from your own copy of the game.

    python prepare_files.py <your copy: a disc image, or a folder with its files> [folder to make, default: fairy]

Copy the folder it makes to ux0:data/ on the Vita. The videos need ffmpeg (https://ffmpeg.org): on the PATH, or in the same
folder as this script. Without it the game works, but skips its videos. Run the script again later to add them.
Your own copy is only read, never changed. Needs Python 3.8 or newer, nothing else.
"""
import os
import shutil
import struct
import subprocess
import sys
from pathlib import Path

NEED = ["default.xbe", "Fop.xbp", "ResSfx.xbp", "ResTex.xbp", "Text.xbp", "glyphs.xbp", "music.xbp",
        "Characters", "Cutscenes", "Levels", "Sound", "Speech"]
SECTOR = 2048
MAGIC = b"MICROSOFT*XBOX*MEDIA"


def stop(text):
    sys.exit("\n" + text)


class Image:
    """The files of a disc image: (path, size, function that copies it to an open file)."""

    def __init__(self, path):
        self.f = open(path, "rb")
        self.size = os.path.getsize(path)
        for self.base in (0, 0x18300000):      # the game's part alone, or the whole disc
            head = self.read(0x10000, 32, True)
            if head[:20] == MAGIC:
                break
        else:
            stop("This file is not a disc image that this script can read.")
        self.files = []
        self.folder(*struct.unpack_from("<II", head, 20), "", 0)

    def read(self, at, size, short=False):
        self.f.seek(self.base + at)
        data = self.f.read(size)
        if len(data) != size and not short:
            stop("The disc image is damaged or incomplete.")
        return data

    def folder(self, sector, size, parent, depth):
        if not size:
            return
        if depth > 16 or size > 1 << 24:
            stop("The disc image is damaged.")
        table, todo, seen = self.read(sector * SECTOR, size), [0], set()
        while todo:
            at = todo.pop()
            if at in seen or at + 14 > len(table):
                continue
            seen.add(at)
            left, right, start, length, kind, n = struct.unpack_from("<HHIIBB", table, at)
            if left == 0xFFFF:
                continue
            todo += [4 * k for k in (left, right) if k]
            name = table[at + 14:at + 14 + n].decode("latin1")
            if not name or name in (".", "..") or any(c in name for c in '/\\:*?"<>|\0'):
                continue
            if kind & 0x10:
                self.folder(start, length, parent + name + "/", depth + 1)
            else:
                self.files.append((parent + name, length, start * SECTOR))

    def copy(self, at, size, out):
        while size:
            part = self.read(at, min(size, 1 << 22))
            out.write(part)
            at += len(part)
            size -= len(part)


def ffmpeg():
    here = Path(__file__).resolve().parent
    for p in (here / "ffmpeg.exe", here / "ffmpeg"):
        if p.is_file():
            return str(p)
    return shutil.which("ffmpeg")


def convert(ff, src, dst):
    part = dst.with_suffix(".part.mp4")
    r = subprocess.run([ff, "-y", "-hide_banner", "-loglevel", "error", "-i", str(src), "-vf", "scale=720:544:flags=lanczos,setsar=1",
                        "-c:v", "libx264", "-profile:v", "main", "-level", "3.1", "-pix_fmt", "yuv420p", "-preset", "veryfast", "-crf", "22",
                        "-maxrate", "3000k", "-bufsize", "3000k", "-bf", "0", "-g", "60", "-c:a", "aac", "-b:a", "128k", "-ar", "48000",
                        "-ac", "2", "-movflags", "+faststart", str(part)], stdin=subprocess.DEVNULL)
    if r.returncode or not part.is_file():
        part.unlink(missing_ok=True)
        return False
    part.replace(dst)
    return True


def main():
    if len(sys.argv) not in (2, 3):
        stop(__doc__.strip())
    src, out = Path(sys.argv[1]), Path(sys.argv[2] if len(sys.argv) == 3 else "fairy")
    if not src.exists():
        stop(f"Not found: {src}")
    if src.is_dir():
        if not (src / "default.xbe").is_file():
            stop(f"There is no default.xbe in {src}. Choose the folder that has it.")
        if out.resolve() == src.resolve() or src.resolve() in out.resolve().parents:
            stop("Choose a folder outside your own copy for the result.")
        image, files = None, [(p.relative_to(src).as_posix(), p.stat().st_size, p) for p in sorted(src.rglob("*")) if p.is_file()]
    else:
        image = Image(src)
        files = image.files
    have = {f[0].split("/")[0].lower() for f in files}
    gone = [n for n in NEED if n.lower() not in have]
    if gone:
        stop("Not in your copy: " + ", ".join(gone) + ".\nIs it the North American Xbox version, and complete?")

    def write(item, dst):
        if dst.is_file() and dst.stat().st_size == item[1]:
            return
        dst.parent.mkdir(parents=True, exist_ok=True)
        part = dst.with_name(dst.name + ".part")
        with open(part, "wb") as o:
            if image:
                image.copy(item[2], item[1], o)
            else:
                with open(item[2], "rb") as i:
                    shutil.copyfileobj(i, o, 1 << 22)
        part.replace(dst)

    keep = {n.lower() for n in NEED}
    game = [f for f in files if f[0].split("/")[0].lower() in keep]
    video = [f for f in files if f[0].lower().startswith("video/") and f[0].lower().endswith(".xmv")]
    for i, f in enumerate(game, 1):
        print(f"\rGame files: {i} of {len(game)}", end="", flush=True)
        write(f, out / f[0])
    print()

    ff, bad = ffmpeg(), []
    if ff:
        tmp = out.with_name(out.name + "-videos.tmp")
        (out / "Video").mkdir(parents=True, exist_ok=True)
        for i, f in enumerate(video, 1):
            name = Path(f[0]).stem
            dst = out / "Video" / (name + ".mp4")
            print(f"Video {i} of {len(video)}: {name}", flush=True)
            if dst.is_file():
                continue
            raw = tmp / Path(f[0]).name
            write(f, raw)
            if not convert(ff, raw, dst):
                bad.append(name)
            raw.unlink()
        if tmp.is_dir():
            tmp.rmdir()
    print(f"\nReady: {out.resolve()}\nCopy this folder to ux0:data/ on the Vita, so that there is a ux0:data/fairy/default.xbe.")
    if bad:
        print("These videos could not be converted, the game will skip them: " + ", ".join(bad))
    if not ff:
        print("ffmpeg was not found, so there are no videos. The game works without them. To add them, install ffmpeg and run this again.")


if __name__ == "__main__":
    main()
