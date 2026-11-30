"""Free space in /ihome (75 GB quota): delete (--delete) or move to /ix (default) the large files no job needs again.

Why: on 2026-11-30 at 06:29 /ihome reached 75.0 / 75.0 GB and all 18 running SSL jobs failed at once (every run writes
its checkpoints into the repository's outputs folders). The files below are all rebuildable or never read again:
  1. pixels_*.npy in */outputs/cache/   ATRNet-STAR pixel caches of the old Experiments pipelines (1.07 GB each); no
                                         current study reads them, and those pipelines rebuild them if missing
  2. smoke-test outputs                  every file under */outputs/smoke/ (pipeline checks, never a result)
  3. checkpoint.pth of a FINISHED SSL run (run_info.json status "completed" and its backbone*.pth exported): the
     training state, only needed to resume, which a finished run never does
Always kept: backbone*.pth (fine-tunes start from them), every file Git tracks (results, logs, configs), anything of
an unfinished or failed run, files changed in the last hour (a job may be writing them), fine-tune checkpoints.

Run on a login node (standard library only):
  cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && /ix/ageorge/nik96/envs/sarssl/bin/python crc/offload_ihome.py --delete --dry
  cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && /ix/ageorge/nik96/envs/sarssl/bin/python crc/offload_ihome.py --delete
Without --delete the files are moved to $OFFLOAD_DIR (default /ix/ageorge/nik96/ihome_offload) behind a symbolic link.
"""
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
OFF = Path(os.environ.get("OFFLOAD_DIR", "/ix/ageorge/nik96/ihome_offload")) / REPO.name
RECENT = 3600  # seconds


def tracked():
    out = subprocess.run(["git", "-C", str(REPO), "ls-files", "-z"], capture_output=True, check=True).stdout
    return {REPO / p for p in out.decode("utf-8").split("\0") if p}


def candidates():
    keep = tracked()
    for p in sorted(REPO.rglob("*")):
        if ".git" in p.parts or ".venv" in p.parts or p in keep or not (p.is_file() or p.is_symlink()):
            continue
        parts = p.relative_to(REPO).parts
        if p.name.startswith("pixels_") and p.name.endswith(".npy") and "cache" in parts:
            yield "1 pixel cache", p
        elif "smoke" in parts and "outputs" in parts:
            yield "2 smoke-test output", p
        elif p.name == "checkpoint.pth" and "ssl" in parts and not p.is_symlink():
            try:
                status = json.loads((p.parent / "run_info.json").read_text(encoding="utf-8")).get("status")
            except (OSError, ValueError):
                continue
            if status == "completed" and any(b.is_file() for b in p.parent.glob("backbone*.pth")):
                yield "3 finished SSL training state", p


def size(p):
    """Bytes the file takes; for a link into the offload folder, the size of its target there."""
    if p.is_symlink():
        t = Path(os.readlink(p))
        return t.stat().st_size if t.is_file() else 0
    return p.stat().st_size


def delete(p):
    if p.is_symlink():
        t = Path(os.readlink(p))
        if OFF in t.parents and t.is_file():
            t.unlink()  # the moved copy in /ix
    p.unlink()


def move(src):
    if src.is_symlink():
        return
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
    dry, remove = "--dry" in sys.argv, "--delete" in sys.argv
    now = time.time()
    groups, todo, skipped = {}, [], 0
    for group, p in candidates():
        if not p.is_symlink() and now - p.stat().st_mtime < RECENT:
            skipped += 1
            continue
        todo.append((group, p))
        n, s = groups.get(group, (0, 0))
        groups[group] = (n + 1, s + size(p))
    print("action: " + ("DELETE" if remove else f"move to {OFF}"))
    for g in sorted(groups):
        print(f"  {g:32s} {groups[g][0]:5d} files  {groups[g][1] / 1e9:6.1f} GB")
    print(f"  total {sum(s for _, s in groups.values()) / 1e9:.1f} GB; kept {skipped} file(s) changed in the last hour")
    if dry:
        for g, p in todo[:12]:
            print(f"    e.g. {p.relative_to(REPO)}")
        print("(--dry: nothing changed)")
        return
    for i, (g, p) in enumerate(todo, 1):
        delete(p) if remove else move(p)
        if i % 200 == 0 or i == len(todo):
            print(f"  {'deleted' if remove else 'moved'} {i}/{len(todo)}", flush=True)
    if remove:  # empty smoke folders left behind
        for d in sorted(REPO.rglob("*"), key=lambda q: -len(q.parts)):
            if d.is_dir() and not d.is_symlink() and "smoke" in d.parts and ".git" not in d.parts and not any(d.iterdir()):
                d.rmdir()
    print("done; check with: crc-quota")


if __name__ == "__main__":
    main()
