"""LeJEPA and SparK on a RegionSSL pool (here the FAIR-CSAR tiles), for the 3 x 3 grid fill (2026-11-29).

Why this file exists: the SARDet-100K LeJEPA and SparK runs used the detection suite's engine (SARDet/shared/ssl_engine.py),
which can only read the SARDet pool. Plain DINO on FAIR-CSAR (fair_dino_tiles500) ran in the RegionSSL engine, which
reads any pool in RegionSSL/rssl/pools.py. To compare like with like on the FAIR-CSAR row, LeJEPA and SparK run in that
same engine, on the same tiles, with the same scene views (shared/ssl_common.json), so only the SSL method differs.

Nothing about the methods changes: the classes below inherit LeJEPAMethod and SparKMethod unchanged (SARDet/LeJEPA_SARDet
and SARDet/SparK_SARDet train_ssl.py: network, loss, optimizer, schedule, export). They add the two things the RegionSSL
engine asks of a method:
  make_dataset   scene views only (no region file), cut by RegionViewDataset from the pool image, exactly the views the
                 method's own view_plan asks for (LeJEPA: 8 global 224-px views; SparK: 1 global 224-px view)
  train_epoch    the RegionSSL loader yields ((scene views, object views, meta), index); the method's loop expects
                 (views, index), so the scene views are handed through and the (empty) object part is dropped
SparK's reconstruction preview reads its 6 fixed images through the pool instead of the SARDet loader.
"""
import importlib.util
import random
import sys
from pathlib import Path

import torch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "RegionSSL"))
sys.path.insert(0, str(REPO / "SARDet"))
from rssl import pools as P  # noqa: E402
from rssl.region_data import RegionViewDataset  # noqa: E402


def _load(name, path):
    """Import a train_ssl.py by path under its own module name (both files are called train_ssl.py)."""
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


LEJEPA = _load("lejepa_sardet_train_ssl", REPO / "SARDet" / "LeJEPA_SARDet" / "train_ssl.py")
SPARK = _load("spark_sardet_train_ssl", REPO / "SARDet" / "SparK_SARDet" / "train_ssl.py")


class _SceneViews:
    """Wraps the RegionSSL loader so each batch looks like the shared loader's: (list of view tensors, indices)."""

    def __init__(self, loader):
        self.loader = loader

    def __len__(self):
        return len(self.loader)

    def __iter__(self):
        for (scene, objects, _meta), idx in self.loader:
            if objects:
                raise RuntimeError("scene-only method received object views")
            yield scene, idx


class _PoolSceneMixin:
    def make_dataset(self, rows, args, smoke):
        self.pool = P.get(args.pool)
        ds = RegionViewDataset(rows, self.view_plan(args), None, {"objects_per_image": 0}, seed=args.seed, pool=self.pool)
        ds.manifest_info = {"pool": self.pool.name, "sha256": None, "region_source": "none", "object_views": None}
        return ds

    def train_epoch(self, loader, epoch, device, log_every, timing):
        return super().train_epoch(_SceneViews(loader), epoch, device, log_every, timing)


class PoolLeJEPA(_PoolSceneMixin, LEJEPA.LeJEPAMethod):
    name = "lejepa"


def _pool_preview(pool, rows, size, n=6, seed=0):
    """SparK's preview_batch with the pool's loader: n fixed pool images, centre crop of `size`, uint8 (n,1,S,S)."""
    chosen = random.Random(seed).sample(list(rows), min(n, len(rows)))
    views = []
    for r in chosen:
        im = pool.load(r)
        w, h = im.size
        x0, y0 = max(0, (w - size) // 2), max(0, (h - size) // 2)
        im = im.crop((x0, y0, x0 + size, y0 + size))
        views.append(torch.frombuffer(bytearray(im.tobytes()), dtype=torch.uint8).view(1, size, size))
    return torch.stack(views)


class PoolSparK(_PoolSceneMixin, SPARK.SparKMethod):
    name = "spark"

    def build(self, args, rows, n_steps, device):
        original = SPARK.preview_batch          # build() looks this name up in its module at call time
        SPARK.preview_batch = lambda rows_, size, n=6, seed=0: _pool_preview(self.pool, rows_, size, n, seed)
        try:
            super().build(args, rows, n_steps, device)
        finally:
            SPARK.preview_batch = original
