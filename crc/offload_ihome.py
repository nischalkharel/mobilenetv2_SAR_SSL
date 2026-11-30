"""Free space in /ihome (75 GB quota) by moving large files that no job needs to write again to the group's /ix space,
leaving a symbolic link at the old place, so every path in the repository still works and nothing is deleted.

Why: on 2026-11-30 at 06:29 /ihome reached 75.0 / 75.0 GB and all 18 running SSL jobs failed at once (checkpoints are
written into the repository's outputs folders). Moved, in this order:
  1. pixels_*.npy in */outputs/cache/   ATRNet-STAR pixel caches (1.07 GB each, rebuilt from the images if missing)
  2. *.pth, *.pt in */outputs/smoke/     smoke-test checkpoints
  3. checkpoint.pth of a FINISHED SSL run (run_info.json status "completed" and its backbone*.pth exported): the
     training state, only needed to resume, which a finished run never does. The backbone*.pth files stay in /ihome.
Skipped: symbolic links (already moved), files changed in the last hour (a job may be writing them), fine-tune
checkpoints (best.pt / last.pt of real runs), anything of an unfinished or failed run.

Run on a login node (standard library only):
  cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && /ix/ageorge/nik96/envs/sarssl/bin/python crc/offload_ihome.py --dry
  cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && /ix/ageorge/nik96/envs/sarssl/bin/python crc/offload_ihome.py
Destination: $OFFLOAD_DIR, default /ix/ageorge/nik96/ihome_offload/<path inside the repository>.
To bring a file back: rm the link, then mv the /ix file to the old path.
"""
import json
import os
import shutil
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
OFF = Path(os.environ.get("OFFLOAD_DIR", "/ix/ageorge/nik96/ihome_offload")) / REPO.name
RECENT = 3600  # seconds


def candidates():
    for p in sorted(REPO.rglob("*")):
        if ".git" in p.parts or p.is_symlink() or not p.is_file():
            continue
        parts = p.relative_to(REPO).parts
        if p.name.startswith("pixels_") and p.suffix == ".npy" and "cache" in parts:
            yield "1 pixel cache", p
        elif "smoke" in parts and p.suffix in (".pth", ".pt"):
            yield "2 smoke checkpoint", p
        elif p.name == "checkpoint.pth" and "ssl" in parts:
            info = p.parent / "run_info.json"
            try:
                status = json.loads(info.read_text(encoding="utf-8")).get("status")
            except (OSError, ValueError):
                continue
            if status == "completed" and any(b.is_file() for b in p.parent.glob("backbone*.pth")):
                yield "3 finished SSL training state", p


def move(src):
    dst = OFF / src.relative_to(REPO)
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_name(dst.name + ".part")
    shutil.copy2(src, tmp)
    if tmp.stat().st_size != src.stat().st_size:
        tmp.unlink()
        raise SystemExit(f"ERROR: size mismatch copying {src}; nothing removed")
    os.replace(tmp, dst)
    src.unlink()
    os.symlink(dst, src)


def main():
    dry = "--dry" in sys.argv
    now = time.time()
    groups, todo, skipped = {}, [], 0
    for group, p in candidates():
        if now - p.stat().st_mtime < RECENT:
            skipped += 1
            continue
        todo.append((group, p))
        n, s = groups.get(group, (0, 0))
        groups[group] = (n + 1, s + p.stat().st_size)
    print(f"destination: {OFF}")
    for g in sorted(groups):
        print(f"  {g:32s} {groups[g][0]:4d} files  {groups[g][1] / 1e9:6.1f} GB")
    print(f"  total {sum(s for _, s in groups.values()) / 1e9:.1f} GB; skipped {skipped} file(s) changed in the last hour")
    if dry:
        for g, p in todo[:15]:
            print(f"    e.g. {p.relative_to(REPO)}")
        print("(--dry: nothing moved)")
        return
    for i, (g, p) in enumerate(todo, 1):
        move(p)
        if i % 20 == 0 or i == len(todo):
            print(f"  moved {i}/{len(todo)}", flush=True)
    print("done; check with: crc-quota")


if __name__ == "__main__":
    main()
