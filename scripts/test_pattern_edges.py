#!/usr/bin/env python3
"""Measure repeat-edge discontinuity and render an unmarked tiled preview."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps


def load_rgb(path: Path, max_size: int = 1024) -> np.ndarray:
    image = Image.open(path)
    image = ImageOps.exif_transpose(image).convert("RGBA")
    background = Image.new("RGBA", image.size, (255, 255, 255, 255))
    image = Image.alpha_composite(background, image).convert("RGB")
    image.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
    return np.asarray(image, dtype=np.float32) / 255.0


def pair_differences(array: np.ndarray, axis: str) -> np.ndarray:
    if axis == "vertical":
        return np.mean(np.abs(array[:, 1:, :] - array[:, :-1, :]), axis=(0, 2))
    return np.mean(np.abs(array[1:, :, :] - array[:-1, :, :]), axis=(1, 2))


def edge_metric(array: np.ndarray, axis: str) -> dict[str, float]:
    if axis == "vertical":
        seam = float(np.mean(np.abs(array[:, 0, :] - array[:, -1, :])))
    else:
        seam = float(np.mean(np.abs(array[0, :, :] - array[-1, :, :])))

    internal = pair_differences(array, axis)
    baseline = float(np.percentile(internal, 75))
    ratio = seam / max(baseline, 1e-6)
    return {
        "seam_delta": round(seam, 5),
        "internal_p75_delta": round(baseline, 5),
        "seam_ratio": round(ratio, 3),
    }


def classify(vertical: dict[str, float], horizontal: dict[str, float]) -> str:
    ratios = [vertical["seam_ratio"], horizontal["seam_ratio"]]
    deltas = [vertical["seam_delta"], horizontal["seam_delta"]]
    if max(ratios) <= 1.5 and max(deltas) <= 0.08:
        return "pass"
    if max(ratios) <= 2.5 and max(deltas) <= 0.14:
        return "caution"
    return "fail"


def make_preview(source: Path, output: Path, grid: int) -> None:
    tile = ImageOps.exif_transpose(Image.open(source)).convert("RGB")
    canvas = Image.new("RGB", (tile.width * grid, tile.height * grid))
    for row in range(grid):
        for column in range(grid):
            canvas.paste(tile, (column * tile.width, row * tile.height))
    output.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(output, quality=95)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("image", type=Path)
    parser.add_argument("--preview", type=Path)
    parser.add_argument("--grid", type=int, default=2)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    if args.grid < 2 or args.grid > 4:
        parser.error("--grid must be between 2 and 4")

    array = load_rgb(args.image)
    vertical = edge_metric(array, "vertical")
    horizontal = edge_metric(array, "horizontal")
    result = {
        "status": classify(vertical, horizontal),
        "left_right_join": vertical,
        "top_bottom_join": horizontal,
        "method": "edge delta compared with the 75th percentile of internal adjacent-pixel transitions",
    }

    if args.preview:
        make_preview(args.image, args.preview, args.grid)
        result["preview"] = str(args.preview)

    print(json.dumps(result, indent=2) if args.json else result)
    return 0 if result["status"] == "pass" else 2


if __name__ == "__main__":
    raise SystemExit(main())
