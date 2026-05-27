#!/usr/bin/env python3
"""Render a Manim scene with the TikTok vertical preset."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RENDERS_DIR = ROOT / "renders" / "tiktok"

# Vertical resolutions — never use Manim's default 854×480 from -ql on 9:16 frames
RESOLUTION_BY_QUALITY = {
    "l": (576, 1024),
    "m": (720, 1280),
    "h": (1080, 1920),
    "p": (1080, 1920),
    "k": (1080, 1920),
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Render a Manim scene (TikTok 9:16).")
    parser.add_argument(
        "scene_file",
        type=Path,
        help="Path to scene file, e.g. scenes/one_offs/demo_vertical.py",
    )
    parser.add_argument(
        "scene_class",
        nargs="?",
        default=None,
        help="Scene class name (optional if file has one scene)",
    )
    parser.add_argument(
        "-q",
        "--quality",
        choices=["l", "m", "h", "p", "k"],
        default="l",
        help="Manim quality flag (default: l = low, fast preview)",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help="Copy final video to this path under renders/tiktok/",
    )
    args = parser.parse_args()

    scene_path = args.scene_file if args.scene_file.is_absolute() else ROOT / args.scene_file
    if not scene_path.exists():
        print(f"Scene file not found: {scene_path}", file=sys.stderr)
        return 1

    RENDERS_DIR.mkdir(parents=True, exist_ok=True)

    env = os.environ.copy()
    env["PYTHONPATH"] = os.pathsep.join(
        [str(ROOT), str(ROOT / "src"), env.get("PYTHONPATH", "")]
    )

    width, height = RESOLUTION_BY_QUALITY[args.quality]
    cmd = [
        sys.executable,
        "-m",
        "manim",
        "render",
        f"-q{args.quality}",
        "-r",
        f"{width},{height}",
        "--config_file",
        str(ROOT / "manim.cfg"),
        "--media_dir",
        str(ROOT / "media"),
    ]
    if args.scene_class:
        cmd.extend([str(scene_path), args.scene_class])
    else:
        cmd.append(str(scene_path))

    print("Running:", " ".join(cmd))
    result = subprocess.run(cmd, cwd=ROOT, env=env)
    if result.returncode != 0:
        return result.returncode

    if args.output:
        print(f"Note: locate output under {RENDERS_DIR} or media/ after render.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
