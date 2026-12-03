#!/usr/bin/env python3
"""Inspect a finished video for OPC Content QA.

Extracts objective metadata + audio loudness/clipping stats via ffprobe/ffmpeg and renders:
1. High-frequency opening frames (0.0s - 2.0s) to audit the critical 2-second Visual Proof.
2. Platform-aware visual overlay (opening_safezone_check.png):
   - Vertical (height > width): 9:16 feed UI safe-zone collision guide.
   - Horizontal/square (width >= height): 3:4 / feed center-crop preview & mismatch alert.
3. Evenly spaced body/ending frames + a single contact sheet grid image.
4. Extracted MP3 audio track (audio.mp3, up to 120s) for direct sonic/voice QA.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any


PLATFORM_ALIASES = {
    "xhs": "xiaohongshu",
    "小红书": "xiaohongshu",
    "xiaohongshu": "xiaohongshu",
    "dy": "douyin",
    "抖音": "douyin",
    "douyin": "douyin",
    "sph": "channels",
    "视频号": "channels",
    "channels": "channels",
    "bili": "bilibili",
    "b站": "bilibili",
    "bilibili": "bilibili",
    "tt": "tiktok",
    "tiktok": "tiktok",
    "yt": "youtube",
    "youtube": "youtube",
    "general": "general",
}


def _find_binary(name: str) -> str:
    """Locate ffmpeg/ffprobe binary in PATH or ~/.local/bin."""
    found = shutil.which(name)
    if found:
        return found
    local_candidate = Path.home() / ".local" / "bin" / name
    if local_candidate.exists():
        return str(local_candidate)
    raise FileNotFoundError(
        f"Required binary '{name}' not found in PATH or ~/.local/bin."
    )


def _run_cmd(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, capture_output=True, text=True, check=False)


def _parse_fps(rate_str: str | None) -> float | None:
    if not rate_str or rate_str == "0/0":
        return None
    if "/" in rate_str:
        num, den = rate_str.split("/", 1)
        try:
            den_f = float(den)
            return round(float(num) / den_f, 3) if den_f else None
        except ValueError:
            return None
    try:
        return round(float(rate_str), 3)
    except ValueError:
        return None


def probe_video(ffprobe_bin: str, video_path: Path) -> dict[str, Any]:
    """Return structured technical metadata for the video."""
    proc = _run_cmd(
        [
            ffprobe_bin,
            "-v",
            "error",
            "-print_format",
            "json",
            "-show_format",
            "-show_streams",
            str(video_path),
        ]
    )
    if proc.returncode != 0:
        raise RuntimeError(f"ffprobe failed: {proc.stderr.strip()}")

    data = json.loads(proc.stdout)
    streams = data.get("streams", [])
    fmt = data.get("format", {})

    video_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    audio_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)

    duration = float(fmt.get("duration") or (video_stream or {}).get("duration") or 0.0)
    width = (video_stream or {}).get("width")
    height = (video_stream or {}).get("height")
    aspect = None
    if width and height:
        gcd = math.gcd(int(width), int(height))
        aspect = f"{int(width) // gcd}:{int(height) // gcd}"

    return {
        "file": str(video_path),
        "size_mb": round(video_path.stat().st_size / (1024 * 1024), 2),
        "duration_sec": round(duration, 2),
        "width": width,
        "height": height,
        "aspect_ratio": aspect,
        "fps": _parse_fps((video_stream or {}).get("r_frame_rate")),
        "video_codec": (video_stream or {}).get("codec_name"),
        "has_audio": audio_stream is not None,
        "audio_codec": (audio_stream or {}).get("codec_name") if audio_stream else None,
    }


def _parse_db_field(label: str, stderr: str) -> tuple[float | None, bool]:
    """Parse ffmpeg volumedetect dB value, handling `-inf dB` digital silence."""
    match = re.search(rf"{label}:\s*(-?inf|[-\d.]+)\s*dB", stderr, flags=re.IGNORECASE)
    if not match:
        return None, False
    raw = match.group(1).lower()
    if raw == "-inf":
        return None, True
    try:
        return float(raw), False
    except ValueError:
        return None, False


def detect_audio_levels(ffmpeg_bin: str, video_path: Path) -> dict[str, Any]:
    """Check mean/max audio volume to catch muted or clipping exports."""
    proc = _run_cmd(
        [
            ffmpeg_bin,
            "-i",
            str(video_path),
            "-af",
            "volumedetect",
            "-vn",
            "-sn",
            "-dn",
            "-f",
            "null",
            "-",
        ]
    )
    stderr = proc.stderr or ""
    mean_db, mean_is_inf = _parse_db_field("mean_volume", stderr)
    max_db, _ = _parse_db_field("max_volume", stderr)
    return {
        "mean_volume_db": mean_db,
        "max_volume_db": max_db,
        "likely_silent": mean_is_inf or (mean_db is not None and mean_db <= -60.0),
        "clipping_risk": max_db is not None and max_db >= -0.5,
    }


def extract_audio_mp3(
    ffmpeg_bin: str, video_path: Path, out_path: Path, max_seconds: int = 120
) -> bool:
    """Extract an MP3 audio track (capped to max_seconds) for sonic inspection."""
    proc = _run_cmd(
        [
            ffmpeg_bin,
            "-y",
            "-v",
            "error",
            "-t",
            str(max_seconds),
            "-i",
            str(video_path),
            "-vn",
            "-c:a",
            "libmp3lame",
            "-q:a",
            "3",
            str(out_path),
        ]
    )
    return proc.returncode == 0 and out_path.exists()


def extract_frame(ffmpeg_bin: str, video_path: Path, ts: float, out_path: Path) -> bool:
    """Extract a single scaled PNG frame at timestamp `ts`."""
    proc = _run_cmd(
        [
            ffmpeg_bin,
            "-y",
            "-v",
            "error",
            "-ss",
            f"{ts:.3f}",
            "-i",
            str(video_path),
            "-frames:v",
            "1",
            "-vf",
            "scale=640:-2",
            str(out_path),
        ]
    )
    return proc.returncode == 0 and out_path.exists()


def build_vertical_safezone_overlay(
    ffmpeg_bin: str, source_frame: Path, out_path: Path
) -> bool:
    """Draw translucent 9:16 UI safe-zone guides (Top 14%, Bottom 35%, Right 15%)."""
    vf = (
        "drawbox=x=0:y=0:w=iw:h=ih*0.14:color=red@0.28:t=fill,"
        "drawbox=x=0:y=ih*0.65:w=iw:h=ih*0.35:color=red@0.28:t=fill,"
        "drawbox=x=iw*0.85:y=ih*0.14:w=iw*0.15:h=ih*0.51:color=orange@0.25:t=fill,"
        "drawbox=x=0:y=ih*0.14:w=iw*0.85:h=ih*0.51:color=lime@0.75:t=3"
    )
    proc = _run_cmd(
        [
            ffmpeg_bin,
            "-y",
            "-v",
            "error",
            "-i",
            str(source_frame),
            "-vf",
            vf,
            str(out_path),
        ]
    )
    return proc.returncode == 0 and out_path.exists()


def build_landscape_crop_preview(
    ffmpeg_bin: str, source_frame: Path, out_path: Path
) -> bool:
    """Draw a cyan 3:4 center-crop guide and bottom-15% bar warning on landscape frames."""
    vf = (
        "drawbox=x=(iw-min(iw\\,ih*3/4))/2:y=0:w=min(iw\\,ih*3/4):h=ih:color=cyan@0.85:t=4,"
        "drawbox=x=0:y=ih*0.85:w=iw:h=ih*0.15:color=red@0.22:t=fill"
    )
    proc = _run_cmd(
        [
            ffmpeg_bin,
            "-y",
            "-v",
            "error",
            "-i",
            str(source_frame),
            "-vf",
            vf,
            str(out_path),
        ]
    )
    return proc.returncode == 0 and out_path.exists()


def evaluate_aspect_ratio(
    width: int | None, height: int | None, platform: str
) -> dict[str, Any]:
    """Assess aspect-ratio suitability for the target platform."""
    if not width or not height:
        return {"orientation": "unknown", "platform": platform, "aspect_mismatch_warning": None}

    orientation = "vertical" if height > width else ("square" if height == width else "horizontal")
    warning = None
    if orientation != "vertical" and platform in {"xiaohongshu", "douyin", "tiktok", "channels"}:
        if platform == "xiaohongshu":
            warning = (
                "Non-vertical video on Xiaohongshu loses feed height; upload a custom 3:4 cover "
                "and inspect opening_safezone_check.png (cyan box) to verify center 3:4 crop safety."
            )
        else:
            warning = (
                f"Non-vertical video on {platform} loses mobile feed real estate and risks bottom "
                "player-bar occlusion; check opening_safezone_check.png before publishing."
            )
    return {
        "orientation": orientation,
        "platform": platform,
        "aspect_mismatch_warning": warning,
    }


def build_contact_sheet(
    ffmpeg_bin: str, frame_paths: list[Path], out_path: Path, cols: int = 4
) -> bool:
    """Combine extracted frames into a single grid image for fast review."""
    if not frame_paths:
        return False
    rows = math.ceil(len(frame_paths) / cols)
    list_file = out_path.parent / "frames_concat.txt"
    lines = [
        f"file '{str(p.resolve()).replace(chr(39), chr(39) + chr(92) + chr(39) + chr(39))}'"
        for p in frame_paths
    ]
    list_file.write_text("\n".join(lines), encoding="utf-8")

    proc = _run_cmd(
        [
            ffmpeg_bin,
            "-y",
            "-v",
            "error",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(list_file),
            "-vf",
            f"scale=360:-2,tile={cols}x{rows}",
            "-frames:v",
            "1",
            str(out_path),
        ]
    )
    list_file.unlink(missing_ok=True)
    return proc.returncode == 0 and out_path.exists()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Inspect a finished video for OPC Content QA."
    )
    parser.add_argument("video", help="Path to local video file (.mp4, .mov, etc.)")
    parser.add_argument(
        "--platform",
        default="general",
        help="Target platform: xhs, douyin, channels, bilibili, tiktok, youtube, general",
    )
    parser.add_argument(
        "--out-dir",
        help="Optional output directory for frames and audio (defaults to a temp folder)",
    )
    parser.add_argument(
        "--body-samples",
        type=int,
        default=7,
        help="Number of evenly spaced samples after the 2s opening (default: 7)",
    )
    parser.add_argument(
        "--max-audio-sec",
        type=int,
        default=120,
        help="Maximum seconds of audio to extract to audio.mp3 (default: 120)",
    )
    args = parser.parse_args()

    platform = PLATFORM_ALIASES.get(args.platform.strip().lower(), args.platform.strip().lower())
    video_path = Path(args.video).expanduser().resolve()
    if not video_path.exists() or not video_path.is_file():
        print(json.dumps({"ok": False, "error": f"Video file not found: {video_path}"}))
        return 1

    try:
        ffprobe_bin = _find_binary("ffprobe")
        ffmpeg_bin = _find_binary("ffmpeg")
        meta = probe_video(ffprobe_bin, video_path)
    except Exception as exc:
        print(json.dumps({"ok": False, "error": str(exc)}))
        return 1

    out_dir = (
        Path(args.out_dir).expanduser().resolve()
        if args.out_dir
        else Path(tempfile.mkdtemp(prefix="opc_qa_"))
    )
    out_dir.mkdir(parents=True, exist_ok=True)

    duration = meta["duration_sec"]
    audio_file = None
    audio_clipped_to_sec = None
    if meta["has_audio"]:
        audio_stats = detect_audio_levels(ffmpeg_bin, video_path)
        mp3_candidate = out_dir / "audio.mp3"
        if extract_audio_mp3(ffmpeg_bin, video_path, mp3_candidate, args.max_audio_sec):
            audio_file = str(mp3_candidate)
            if duration > args.max_audio_sec:
                audio_clipped_to_sec = args.max_audio_sec
    else:
        audio_stats = {
            "mean_volume_db": None,
            "max_volume_db": None,
            "likely_silent": True,
            "clipping_risk": False,
        }

    safe_end = max(0.0, duration - 0.1)

    # 1. Opening 0-2s high-frequency timestamps
    opening_targets = [t for t in (0.0, 0.5, 1.0, 1.5, 2.0) if t <= safe_end]
    if not opening_targets and duration >= 0:
        opening_targets = [0.0]

    opening_frames: list[dict[str, Any]] = []
    for idx, ts in enumerate(opening_targets):
        frame_file = out_dir / f"open_{idx}_{ts:.1f}s.png"
        if extract_frame(ffmpeg_bin, video_path, ts, frame_file):
            opening_frames.append({"timestamp_sec": ts, "path": str(frame_file)})

    # 2. Platform-aware safe-zone / 3:4 crop guide on opening frame
    width, height = meta.get("width"), meta.get("height")
    aspect_check = evaluate_aspect_ratio(width, height, platform)
    safezone_path = None
    if opening_frames:
        target_open = opening_frames[1] if len(opening_frames) > 1 else opening_frames[0]
        candidate = out_dir / "opening_safezone_check.png"
        if aspect_check["orientation"] == "vertical":
            if build_vertical_safezone_overlay(ffmpeg_bin, Path(target_open["path"]), candidate):
                safezone_path = str(candidate)
        else:
            if build_landscape_crop_preview(ffmpeg_bin, Path(target_open["path"]), candidate):
                safezone_path = str(candidate)

    # 3. Body & ending timestamps (> 2.0s through near-end)
    body_frames: list[dict[str, Any]] = []
    if duration > 2.5 and args.body_samples > 0:
        start_t = 2.5
        span = max(0.1, safe_end - start_t)
        count = args.body_samples
        for i in range(count):
            ts = round(start_t + (span * i / max(1, count - 1)), 2)
            frame_file = out_dir / f"body_{i:02d}_{ts:.1f}s.png"
            if extract_frame(ffmpeg_bin, video_path, ts, frame_file):
                body_frames.append({"timestamp_sec": ts, "path": str(frame_file)})

    all_frame_paths = [Path(item["path"]) for item in opening_frames + body_frames]
    contact_sheet_path = out_dir / "contact_sheet.png"
    has_sheet = build_contact_sheet(ffmpeg_bin, all_frame_paths, contact_sheet_path)

    result = {
        "ok": True,
        "output_dir": str(out_dir),
        "metadata": meta,
        "aspect_check": aspect_check,
        "audio_stats": audio_stats,
        "audio_file": audio_file,
        "audio_clipped_to_sec": audio_clipped_to_sec,
        "opening_frames": opening_frames,
        "opening_safezone_check": safezone_path,
        "body_frames": body_frames,
        "contact_sheet": str(contact_sheet_path) if has_sheet else None,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
