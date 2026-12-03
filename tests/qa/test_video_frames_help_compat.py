# SPDX-License-Identifier: Apache-2.0
"""The video-frames help must import on every declared Python version."""

import subprocess
import sys


def test_video_frames_help_loads() -> None:
    proc = subprocess.run(
        [sys.executable, "-m", "sprite_gen.cli", "video-frames", "--help"],
        capture_output=True,
        encoding="utf-8",
        timeout=20,
    )
    assert proc.returncode == 0, proc.stderr
    assert "usage: sprite-gen video-frames" in proc.stdout
