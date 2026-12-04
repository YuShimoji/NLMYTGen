"""NLMYTGen CLI -- 単一エントリポイント。

Usage:
    python -m src.cli.main build-csv <input>... [-o output.csv] [--speaker-map K1=V1,K2=V2] [--dry-run] [--stats]
    python -m src.cli.main build-cue-packet <input> [-o packet.md] [--format markdown|json] [--bundle-dir DIR]
    python -m src.cli.main build-diagram-packet <input> [-o packet.md] [--format markdown|json] [--bundle-dir DIR]
    python -m src.cli.main patch-ymmp <ymmp> <ir-json> --face-map face.json --bg-map bg.json [-o patched.ymmp]
    python -m src.cli.main patch-ymmp <ymmp> <ir-json> --skit-group-registry registry.json --skit-group-template-source templates.ymmp [--skit-group-only] [-o patched.ymmp]
    python -m src.cli.main audit-skit-group <ymmp> <ir-json> --skit-group-registry registry.json [--format text|json]
    python -m src.cli.main validate <input>
    python -m src.cli.main inspect <input> [--speaker-map K1=V1,K2=V2]
    python -m src.cli.main diagnose-script <input> [--speaker-map ...] [--format text|json] [--strict]
    python -m src.cli.main doctor-runtime [--profile code|review|render|regenerate|all] [--require-profile PROFILE] [--artifact-root PATH] [--deep] [--format text|json]
    python -m src.cli.main validate-factory-package --package factory_package.json [--require-lifecycle STATE] [--check-live] [--format text|json]
    python -m src.cli.main evaluate-factory-queue --queue factory_queue.json [--check-live] [--execute-safe-stages] --format json
    python -m src.cli.main execute-factory-queue --queue factory_queue.json --change-set change_set.json [--authority-file authorities.json] [--execute] [--resume-journal journal.json] --format json
    python -m src.cli.main build-portable-review-bundle --packet packet-dir --output bundle-dir --archive bundle.zip [--descriptor descriptor.json] --format json
    python -m src.cli.main validate-portable-review-bundle --bundle bundle-dir-or.zip [--check-machine-open] --format json
    python -m src.cli.main ingest-portable-review-bundle --archive bundle.zip --registry registry.json --destination recipient-dir --authority authority.json --recipient-id ID [--available-named-terminal-id ID] [--resume-existing-transport] --format json
    python -m src.cli.main advance-factory-package --queue factory_queue.json --package-id ID --to-lifecycle source_project_ready|rendered --authority-id ID [--execute] --format json
    python -m src.cli.main build-episode-video --factory-package factory_package_v2.json --dry-run
    python -m src.cli.main generate-map <input> [--unlabeled] [--format text|json]
    python -m src.cli.main fetch-topics [URL...] [--opml feeds.opml] [--reader opml|inoreader] [-n 20] [--after YYYY-MM-DD] [--format text|json|markdown] [--with-fetch-report]
    python -m src.cli.main list-feed-sources [--opml feeds.opml] [--reader opml|inoreader] [--format markdown|json]
    python -m src.cli.main rss-smoke [--opml feeds.opml] [--reader opml|inoreader] [--format markdown|json]
    python -m src.cli.main validate-ir <ir.json> [--palette ...] [--format text|json]
    python -m src.cli.main validate-newsroom-handoff [packet.json] [--format text|json]
    python -m src.cli.main prove-newsroom-g28-slot-linkage [packet.json] [--format markdown|json] [-o readback]
    python -m src.cli.main plan-newsroom-transfer [packet.json] [--slot-linkage readback.json] [--format markdown|json] [-o readback]
    python -m src.cli.main adapt-newsroom-export-fixture <fixture.json> [--out-packet packet.json] [--out-readback readback.json] [--format text|json]
    python -m src.cli.main validate-background-skit-blueprint <blueprint.json> --script <txt> --ymmp <ymmp> [--fps 60] [--format text|json]
    python -m src.cli.main emit-packaging-brief-template [-o path] [--format markdown|json]
    python -m src.cli.main init-episode-run --episode-id ID [--root DIR] [--force] [--format text|json]
    python -m src.cli.main episode-run-handoff --episode-id ID [--root DIR] [--format text|json]
    python -m src.cli.main build-session-manifest --video-id ID [artifact paths...] [--format markdown|json] [-o path]
    python -m src.cli.main build-dashboard-readiness-ingest --package production_pilots/pkg [--output DIR] [--artifact-id ID] [--format text|json]
    python -m src.cli.main build-gui-dashboard-panel --package production_pilots/pkg [--ingest-dir DIR] [--output DIR] [--artifact-id ID] [--format text|json]
    python -m src.cli.main build-yymm4-import-preview-pack --package production_pilots/pkg [--output DIR] [--artifact-id ID] [--format text|json]
    python -m src.cli.main build-thumbnail-visual-proof-pack --package production_pilots/pkg [--output DIR] [--artifact-id ID] [--format text|json]
    python -m src.cli.main build-surface-alignment-pack --package production_pilots/pkg [--output DIR] [--artifact-id ID] [--format text|json]
    python -m src.cli.main build-surface-reviewer-packet --package production_pilots/pkg [--alignment-dir DIR] [--output DIR] [--artifact-id ID] [--format text|json]
    python -m src.cli.main build-focused-review-brief --package production_pilots/pkg [--reviewer-packet-dir DIR] [--output DIR] [--artifact-id ID] [--format text|json]
    python -m src.cli.main build-review-cockpit-compact --package production_pilots/pkg [--focused-brief-dir DIR] [--reviewer-packet-dir DIR] [--output DIR] [--artifact-id ID] [--format text|json]
    python -m src.cli.main build-review-layout-research --package production_pilots/pkg [--cockpit-dir DIR] [--focused-brief-dir DIR] [--reviewer-packet-dir DIR] [--output DIR] [--artifact-id ID] [--format text|json]
    python -m src.cli.main build-guided-decision-flow-prototype --package production_pilots/pkg [--layout-research-dir DIR] [--cockpit-dir DIR] [--reviewer-packet-dir DIR] [--output DIR] [--artifact-id ID] [--explicit-yymm4-observation] [--format text|json]
    python -m src.cli.main build-review-layout-second-pass --package production_pilots/pkg [--guided-flow-dir DIR] [--layout-research-dir DIR] [--cockpit-dir DIR] [--reviewer-packet-dir DIR] [--output DIR] [--artifact-id ID] [--format text|json]
    python -m src.cli.main build-split-view-decision-evidence-prototype --package production_pilots/pkg [--second-pass-dir DIR] [--guided-flow-dir DIR] [--cockpit-dir DIR] [--reviewer-packet-dir DIR] [--output DIR] [--artifact-id ID] [--explicit-yymm4-observation] [--format text|json]
    python -m src.cli.main build-review-console-redesign-prototype --package production_pilots/pkg [--current-split-view-dir DIR] [--second-pass-dir DIR] [--guided-flow-dir DIR] [--cockpit-dir DIR] [--reviewer-packet-dir DIR] [--output DIR] [--artifact-id ID] [--explicit-yymm4-observation] [--format text|json]
    python -m src.cli.main build-primary-artifact-review-console --package production_pilots/pkg [--current-console-dir DIR] [--second-pass-dir DIR] [--guided-flow-dir DIR] [--cockpit-dir DIR] [--reviewer-packet-dir DIR] [--output DIR] [--artifact-id ID] [--explicit-yymm4-observation] [--format text|json]
    python -m src.cli.main build-japanese-graphic-review-console --package production_pilots/pkg [--current-console-dir DIR] [--second-pass-dir DIR] [--guided-flow-dir DIR] [--cockpit-dir DIR] [--reviewer-packet-dir DIR] [--lane-map-path PATH] [--output DIR] [--artifact-id ID] [--explicit-yymm4-observation] [--format text|json]
    python -m src.cli.main build-output-video-layer-proof --package production_pilots/pkg [--output DIR] [--artifact-id ID] [--format text|json]
    python -m src.cli.main build-output-template-readiness-pack --package production_pilots/pkg [--output DIR] [--artifact-id ID] [--format text|json]
    python -m src.cli.main build-real-input-intake-readiness-pack --package production_pilots/pkg [--output DIR] [--artifact-id ID] [--format text|json]
    python -m src.cli.main build-editing-operations-readiness-pack --package production_pilots/pkg [--output DIR] [--artifact-id ID] [--format text|json]
    python -m src.cli.main build-yukkuri-benchmark-pack [--registry registry.json] [--output DIR] [--artifact-id ID] [--format text|json]
    python -m src.cli.main audit-thumbnail-template <ymmp> [--format text|json]
    python -m src.cli.main patch-thumbnail-template <ymmp> --patch patch.json [-o patched.ymmp] [--dry-run] [--format text|json]
    python -m src.cli.main probe-ymmp-variations <ymmp> [-o review.ymmp] [--review-seed canvas.ymmp] [--format text|json]
    python -m src.cli.main build-motion-recipes [--brief brief.json] [--recipe-id goal_id] [--out-ymmp review.ymmp] [--out-readback readback.json] [--out-manifest manifest.md]
    python -m src.cli.main score-thumbnail-s8 --scores '{"single_claim":2,...}' [--payload ...] [--format text|json]
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter
from math import ceil
from pathlib import Path

from src.pipeline.normalize import normalize, analyze_speaker_roles
from src.pipeline.cue_packet import build_cue_packet_payload, render_cue_packet_markdown
from src.pipeline.cue_proof import render_cue_workflow_proof
from src.pipeline.diagram_brief import build_diagram_brief_payload, render_diagram_brief_markdown
from src.pipeline.diagram_proof import render_diagram_workflow_proof
from src.pipeline.diagram_rerun import (
    render_diagram_baseline_notes_template,
    render_diagram_quickstart,
    render_diagram_rerun_diff_template,
    render_diagram_rerun_prompt,
)
from src.pipeline.assemble_csv import (
    assemble,
    balance_subtitle_lines,
    display_width,
    estimate_display_lines,
    find_unmapped_speakers,
    reflow_subtitles,
    reflow_subtitles_measured,
    reflow_subtitles_v2,
    split_long_utterances,
)
from src.pipeline.text_measure import EastAsianWidthMeasurer, TextMeasurer, WpfTextMeasurer
from src.pipeline.validate_handoff import validate, has_errors, Severity
from src.pipeline.script_diagnostics import (
    diagnose_script,
    diagnostics_to_jsonable,
    has_error as diagnostics_has_error,
)
from src.pipeline.thumbnail_s8_score import score_thumbnail_s8


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")


def _parse_kv_pairs(lines: list[str]) -> dict[str, str]:
    """key=value ペアのリストを辞書に変換する。# コメントと空行をスキップ。"""
    result: dict[str, str] = {}
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            continue
        key, value = line.split("=", 1)
        key, value = key.strip(), value.strip()
        if key and value:
            result[key] = value
    return result


def _parse_speaker_map(raw: str) -> dict[str, str]:
    """'Host1=れいむ,Host2=まりさ' 形式の文字列を辞書に変換する。"""
    return _parse_kv_pairs(raw.split(","))


def _load_speaker_map_file(path: Path) -> dict[str, str]:
    """話者マッピングファイルを読み込む。JSON または key=value 形式。"""
    text = path.read_text(encoding="utf-8")

    if path.suffix.lower() == ".json":
        data = json.loads(text)
        if not isinstance(data, dict):
            raise ValueError(f"Speaker map JSON must be an object: {path}")
        return {str(k): str(v) for k, v in data.items()}

    return _parse_kv_pairs(text.splitlines())


def _resolve_speaker_map(args: argparse.Namespace) -> dict[str, str] | None:
    """--speaker-map と --speaker-map-file を統合する。"""
    result: dict[str, str] = {}

    if getattr(args, "speaker_map_file", None):
        result.update(_load_speaker_map_file(Path(args.speaker_map_file)))

    if getattr(args, "speaker_map", None):
        result.update(_parse_speaker_map(args.speaker_map))

    return result or None


def _positive_percent(raw: str) -> float:
    """argparse 用: 0 より大きい倍率パーセントだけを受け付ける。"""
    try:
        value = float(raw)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be a positive number") from exc
    if value <= 0:
        raise argparse.ArgumentTypeError("must be greater than 0")
    return value


def _positive_float(raw: str) -> float:
    """argparse 用: 0 より大きい数値だけを受け付ける。"""
    try:
        value = float(raw)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be a positive number") from exc
    if value <= 0:
        raise argparse.ArgumentTypeError("must be greater than 0")
    return value


def _wrap_safety_value(raw: str) -> float:
    """argparse 用: wrap safety は 0 < value <= 1 の範囲に限定する。"""
    value = _positive_float(raw)
    if value > 1:
        raise argparse.ArgumentTypeError("must be less than or equal to 1")
    return value


def _effective_chars_per_line(chars_per_line: int, subtitle_font_scale: float) -> int:
    """基準 chars_per_line を字幕フォント倍率で補正する。"""
    if chars_per_line <= 0:
        return chars_per_line
    return max(1, int(chars_per_line * 100 / subtitle_font_scale))


def _animation_scalar_value(raw) -> float | None:
    """YMM4 の Animation 型から代表値を取り出す。"""
    if isinstance(raw, (int, float)):
        return float(raw)
    if not isinstance(raw, dict):
        return None
    values = raw.get("Values")
    if not isinstance(values, list) or not values:
        return None
    first_value = values[0]
    if not isinstance(first_value, dict):
        return None
    value = first_value.get("Value")
    if isinstance(value, (int, float)):
        return float(value)
    return None


def _iter_mapping_nodes(raw):
    """YMM4 JSON 内の dict ノードを再帰走査する。"""
    if isinstance(raw, dict):
        yield raw
        for value in raw.values():
            yield from _iter_mapping_nodes(value)
    elif isinstance(raw, list):
        for value in raw:
            yield from _iter_mapping_nodes(value)


def _subtitle_font_size_entries_from_ymmp(data: dict) -> list[dict]:
    """YMM4 project 内の字幕フォントサイズ候補を抽出する。"""
    entries: list[dict] = []
    for node in _iter_mapping_nodes(data):
        if "FontSize" not in node:
            continue
        if not any(key in node for key in ("Font", "JimakuVisibility", "IsJimakuVisible")):
            continue
        font_size = _animation_scalar_value(node.get("FontSize"))
        if font_size is None or font_size <= 0:
            continue
        node_type = str(node.get("$type", ""))
        source = "voice_item" if "VoiceItem" in node_type or "Serif" in node else "character"
        entries.append(
            {
                "font_size": font_size,
                "font": node.get("Font"),
                "character": node.get("CharacterName") or node.get("Name"),
                "jimaku_visibility": node.get("JimakuVisibility"),
                "source": source,
            }
        )
    return entries


def _infer_subtitle_font_scale_from_ymmp(path: Path, base_font_size: float) -> tuple[float, float, int, dict]:
    """YMM4 project の字幕 FontSize から倍率を推定する。最大値を採用して安全側に倒す。"""
    with path.open("r", encoding="utf-8-sig") as file:
        data = json.load(file)
    entries = _subtitle_font_size_entries_from_ymmp(data)
    if not entries:
        raise ValueError(f"Subtitle FontSize not found in YMM4 project: {path}")
    selected = max(entries, key=lambda entry: entry["font_size"])
    if selected.get("font") is None:
        font_candidates = [entry for entry in entries if entry.get("font")]
        if font_candidates:
            selected = {**selected, "font": max(font_candidates, key=lambda entry: entry["font_size"]).get("font")}
    font_size = selected["font_size"]
    return font_size * 100 / base_font_size, font_size, len(entries), selected


def _resolve_subtitle_font_scale(args: argparse.Namespace) -> tuple[float, dict]:
    """明示倍率または YMM4 project から字幕フォント倍率を決める。"""
    explicit_scale = getattr(args, "subtitle_font_scale", None)
    if explicit_scale is not None:
        return explicit_scale, {"source": "manual"}

    source_ymmp = getattr(args, "subtitle_font_source_ymmp", None)
    if source_ymmp:
        base_font_size = getattr(args, "subtitle_base_font_size", 45.0)
        inferred_scale, font_size, entry_count, selected = _infer_subtitle_font_scale_from_ymmp(
            Path(source_ymmp),
            base_font_size,
        )
        return inferred_scale, {
            "source": "ymmp",
            "font_size": font_size,
            "font": selected.get("font"),
            "character": selected.get("character"),
            "base_font_size": base_font_size,
            "font_entry_count": entry_count,
            "source_ymmp": str(source_ymmp),
        }

    return 100.0, {"source": "default"}


def _default_wpf_measure_exe() -> Path:
    env_path = os.environ.get("NLMYTGEN_WPF_MEASURE_EXE")
    if env_path:
        return Path(env_path)
    return (
        Path(__file__).resolve().parents[2]
        / "tools"
        / "MeasureTextWpf"
        / "bin"
        / "Release"
        / "net8.0-windows"
        / "win-x64"
        / "publish"
        / "MeasureTextWpf.exe"
    )


def _resolve_text_measurer(
    args: argparse.Namespace,
    subtitle_font_info: dict,
) -> tuple[TextMeasurer | None, dict | None]:
    """--wrap-px 指定時の計測バックエンドを構築する。"""
    wrap_px = getattr(args, "wrap_px", None)
    if wrap_px is None:
        return None, None

    backend = getattr(args, "measure_backend", None)
    font_family = getattr(args, "font_family", None) or subtitle_font_info.get("font")
    font_size = getattr(args, "font_size", None) or subtitle_font_info.get("font_size")
    letter_spacing = float(getattr(args, "letter_spacing", 0.0) or 0.0)
    if backend is None:
        backend = "wpf" if (font_family and font_size) else "eaw"

    info = {
        "backend": backend,
        "wrap_px": wrap_px,
        "wrap_safety": getattr(args, "wrap_safety", 0.94),
        "effective_wrap_px": wrap_px * getattr(args, "wrap_safety", 0.94),
        "font_family": font_family,
        "font_size": font_size,
        "letter_spacing": letter_spacing,
    }

    if backend == "eaw":
        return EastAsianWidthMeasurer(), info

    if backend != "wpf":
        raise ValueError(f"Unsupported measure backend: {backend}")
    if not font_family:
        raise ValueError("--measure-backend wpf requires --font-family or --subtitle-font-source-ymmp with Font")
    if not font_size:
        raise ValueError("--measure-backend wpf requires --font-size or --subtitle-font-source-ymmp with FontSize")

    exe_path = Path(getattr(args, "measure_exe", None) or _default_wpf_measure_exe())
    if not exe_path.exists():
        raise FileNotFoundError(
            f"WPF measure helper not found: {exe_path}. "
            "Build it with: dotnet publish tools/MeasureTextWpf -c Release -r win-x64 --self-contained false"
        )
    info["measure_exe"] = str(exe_path)
    return WpfTextMeasurer(exe_path, font_family, float(font_size), letter_spacing), info


def _build_stats_payload(
    output,
    chars_per_line: int = 0,
    max_display_lines: int = 0,
    subtitle_font_scale: float = 100.0,
    effective_chars_per_line: int | None = None,
    subtitle_font_info: dict | None = None,
    measure_info: dict | None = None,
    measurer: TextMeasurer | None = None,
) -> dict:
    """話者統計とはみ出し候補を JSON 用 dict にまとめる（GUI / --format json 用）。"""
    speaker_counts = Counter(row.speaker for row in output.rows)
    speaker_chars = Counter()
    for row in output.rows:
        speaker_chars[row.speaker] += len(row.text.replace("\n", ""))

    speakers_out: list[dict] = []
    for speaker in sorted(speaker_counts):
        count = speaker_counts[speaker]
        chars = speaker_chars[speaker]
        avg = chars // count if count else 0
        speakers_out.append(
            {
                "speaker": speaker,
                "utterances": count,
                "total_chars": chars,
                "avg_chars": avg,
            }
        )
    total_chars = sum(speaker_chars.values())
    payload: dict = {
        "speakers": speakers_out,
        "total_utterances": len(output.rows),
        "total_chars": total_chars,
        "overflow_candidates": [],
        "overflow_params": None,
    }

    if chars_per_line > 0 and max_display_lines > 0:
        effective_cpl = (
            effective_chars_per_line
            if effective_chars_per_line is not None
            else _effective_chars_per_line(chars_per_line, subtitle_font_scale)
        )
        payload["overflow_params"] = {
            "chars_per_line": chars_per_line,
            "subtitle_font_scale": subtitle_font_scale,
            "effective_chars_per_line": effective_cpl,
            "max_display_lines": max_display_lines,
        }
        if subtitle_font_info:
            payload["overflow_params"]["subtitle_font_scale_source"] = subtitle_font_info.get("source")
            if subtitle_font_info.get("font") is not None:
                payload["overflow_params"]["subtitle_font"] = subtitle_font_info["font"]
            if subtitle_font_info.get("font_size") is not None:
                payload["overflow_params"]["subtitle_font_size"] = subtitle_font_info["font_size"]
            if subtitle_font_info.get("base_font_size") is not None:
                payload["overflow_params"]["subtitle_base_font_size"] = subtitle_font_info["base_font_size"]
            if subtitle_font_info.get("font_entry_count") is not None:
                payload["overflow_params"]["subtitle_font_entry_count"] = subtitle_font_info["font_entry_count"]
            if subtitle_font_info.get("source_ymmp") is not None:
                payload["overflow_params"]["subtitle_font_source_ymmp"] = subtitle_font_info["source_ymmp"]
        if measure_info:
            payload["overflow_params"]["measure_backend"] = measure_info.get("backend")
            payload["overflow_params"]["wrap_px"] = measure_info.get("wrap_px")
            payload["overflow_params"]["wrap_safety"] = measure_info.get("wrap_safety")
            payload["overflow_params"]["effective_wrap_px"] = measure_info.get("effective_wrap_px")
            payload["overflow_params"]["font_family"] = measure_info.get("font_family")
            payload["overflow_params"]["font_size"] = measure_info.get("font_size")
            payload["overflow_params"]["letter_spacing"] = measure_info.get("letter_spacing")
            if measure_info.get("measure_exe") is not None:
                payload["overflow_params"]["measure_exe"] = measure_info.get("measure_exe")
        overflow: list[dict] = []
        for i, row in enumerate(output.rows):
            w = display_width(row.text)
            measured_width = None
            if measurer is not None and measure_info:
                line_limit = float(measure_info["effective_wrap_px"])
                measured_widths = [measurer.width(chunk) for chunk in row.text.split("\n")]
                lines = sum(max(1, ceil(width / line_limit)) for width in measured_widths)
                measured_width = max(measured_widths) if measured_widths else 0.0
            else:
                lines = estimate_display_lines(row.text, effective_cpl)
            if lines > max_display_lines:
                item = {
                    "row": i + 1,
                    "speaker": row.speaker,
                    "estimated_lines": lines,
                    "display_width": w,
                }
                if measured_width is not None:
                    item["measured_width"] = round(measured_width, 2)
                overflow.append(item)
        payload["overflow_candidates"] = overflow

    return payload


def _print_stats(
    output,
    chars_per_line: int = 0,
    max_display_lines: int = 0,
    subtitle_font_scale: float = 100.0,
    effective_chars_per_line: int | None = None,
    subtitle_font_info: dict | None = None,
    measure_info: dict | None = None,
    measurer: TextMeasurer | None = None,
    file=sys.stdout,
):
    """話者ごとの発話統計を表示する。

    chars_per_line > 0 かつ max_display_lines > 0 のとき、
    推定行数が max_display_lines を超える行をはみ出し候補として警告する。
    """
    payload = _build_stats_payload(
        output,
        chars_per_line,
        max_display_lines,
        subtitle_font_scale=subtitle_font_scale,
        effective_chars_per_line=effective_chars_per_line,
        subtitle_font_info=subtitle_font_info,
        measure_info=measure_info,
        measurer=measurer,
    )

    print("--- Stats ---", file=file)
    for entry in payload["speakers"]:
        sp = entry["speaker"]
        count = entry["utterances"]
        chars = entry["total_chars"]
        avg = entry["avg_chars"]
        print(f"  {sp}: {count} utterances, {chars} chars (avg {avg})", file=file)
    print(
        f"  Total: {payload['total_utterances']} utterances, {payload['total_chars']} chars",
        file=file,
    )

    op = payload["overflow_params"]
    if op:
        cpl = op["chars_per_line"]
        effective_cpl = op["effective_chars_per_line"]
        font_scale = op["subtitle_font_scale"]
        mdl = op["max_display_lines"]
        oc = payload["overflow_candidates"]
        measure_backend = op.get("measure_backend")
        if oc:
            if measure_backend:
                header = (
                    f"--- Overflow candidates (>{mdl} lines at {op.get('effective_wrap_px'):g}px; "
                    f"backend={measure_backend}) ---"
                )
            elif effective_cpl == cpl and font_scale == 100:
                header = f"--- Overflow candidates (>{mdl} lines at {cpl} chars/line) ---"
            else:
                header = (
                    f"--- Overflow candidates (>{mdl} lines at effective {effective_cpl} chars/line; "
                    f"base={cpl}, font_scale={font_scale:g}%) ---"
                )
            print(header, file=file)
            for item in oc:
                width_note = f"display_width={item['display_width']}"
                if "measured_width" in item:
                    width_note += f", measured_width={item['measured_width']}"
                print(
                    f"  [WARN] row {item['row']}: {item['speaker']}, "
                    f"推定{item['estimated_lines']}行 ({width_note})",
                    file=file,
                )
        else:
            if measure_backend:
                fit_target = f"{op.get('effective_wrap_px'):g}px; backend={measure_backend}"
            elif effective_cpl == cpl and font_scale == 100:
                fit_target = f"{cpl} chars/line"
            else:
                fit_target = f"effective {effective_cpl} chars/line; base={cpl}, font_scale={font_scale:g}%"
            print(
                f"--- No overflow candidates (all within {mdl} lines at {fit_target}) ---",
                file=file,
            )
        if op.get("subtitle_font_scale_source") == "ymmp":
            print(
                f"Subtitle font scale inferred from YMM4: {font_scale:g}% "
                f"(font_size={op.get('subtitle_font_size')}, base={op.get('subtitle_base_font_size')})",
                file=file,
            )


def _build_one(
    input_path: Path,
    output_path: Path,
    args: argparse.Namespace,
    *,
    json_result: dict | None = None,
) -> bool:
    """単一ファイルの build-csv 処理。成功なら True を返す。

    json_result が渡された場合、結果データをそこに書き込む。
    """
    speaker_map = _resolve_speaker_map(args)
    unlabeled = getattr(args, "unlabeled", False)
    script = normalize(input_path, unlabeled=unlabeled)

    if speaker_map:
        unmapped = find_unmapped_speakers(script, speaker_map)
        for name in sorted(unmapped):
            print(f"[WARN] unmapped speaker: {name}", file=sys.stderr)

    merge = getattr(args, "merge_consecutive", False)
    output = assemble(script, speaker_map=speaker_map, merge_consecutive=merge)

    max_lines = getattr(args, "max_lines", None)
    max_length = getattr(args, "max_length", None)
    use_dw = getattr(args, "display_width", False)
    chars_per_line = getattr(args, "chars_per_line", 40)
    subtitle_font_scale, subtitle_font_info = _resolve_subtitle_font_scale(args)
    effective_chars_per_line = _effective_chars_per_line(chars_per_line, subtitle_font_scale)
    text_measurer, measure_info = _resolve_text_measurer(args, subtitle_font_info)
    balance_lines = getattr(args, "balance_lines", False)
    reflow_v2 = getattr(args, "reflow_v2", False)

    if max_lines:
        if text_measurer is not None and measure_info is not None:
            output = reflow_subtitles_measured(
                output,
                max_width=float(measure_info["effective_wrap_px"]),
                max_lines=max_lines,
                measurer=text_measurer,
            )
        elif reflow_v2:
            output = reflow_subtitles_v2(
                output,
                chars_per_line=effective_chars_per_line,
                max_lines=max_lines,
            )
        elif balance_lines:
            output = reflow_subtitles_v2(
                output,
                chars_per_line=effective_chars_per_line,
                max_lines=max_lines,
            )
        else:
            effective_max = effective_chars_per_line * max_lines
            output = split_long_utterances(output, max_length=effective_max, use_display_width=True)
    elif max_length:
        output = split_long_utterances(output, max_length=max_length, use_display_width=use_dw)

    results = validate(output)
    for r in results:
        prefix = "ERROR" if r.severity == Severity.ERROR else "WARN"
        print(f"[{prefix}] row {r.row_index}: {r.message}", file=sys.stderr)

    if json_result is not None:
        max_lines = getattr(args, "max_lines", None)
        use_dw = getattr(args, "display_width", False)
        chars_per_line = getattr(args, "chars_per_line", 40)
        stats_cpl = chars_per_line if (use_dw or max_lines) else 0
        stats_lines = max_lines if max_lines else (2 if (use_dw or max_lines) else 0)
        json_result["stats"] = _build_stats_payload(
            output,
            stats_cpl,
            stats_lines,
            subtitle_font_scale=subtitle_font_scale,
            effective_chars_per_line=effective_chars_per_line if stats_cpl > 0 else None,
            subtitle_font_info=subtitle_font_info,
            measure_info=measure_info,
            measurer=text_measurer,
        )

    if has_errors(results):
        print(f"Validation errors found. CSV not written: {input_path.name}", file=sys.stderr)
        if json_result is not None:
            json_result.update({"success": False, "error": "validation_errors"})
        return False

    if getattr(args, "stats", False) or getattr(args, "dry_run", False):
        stats_cpl = chars_per_line if (use_dw or max_lines) else 0
        stats_lines = max_lines if max_lines else (2 if (use_dw or max_lines) else 0)
        _print_stats(
            output,
            chars_per_line=stats_cpl,
            max_display_lines=stats_lines,
            subtitle_font_scale=subtitle_font_scale,
            effective_chars_per_line=effective_chars_per_line if stats_cpl > 0 else None,
            subtitle_font_info=subtitle_font_info,
            measure_info=measure_info,
            measurer=text_measurer,
        )

    if getattr(args, "dry_run", False):
        print("--- Preview (first 5 rows) ---")
        for row in output.rows[:5]:
            print(f"  {row.speaker},{row.text}")
        if len(output.rows) > 5:
            print(f"  ... ({len(output.rows) - 5} more rows)")
        print("(dry-run: CSV not written)")
        if json_result is not None:
            json_result.update({
                "success": True, "dry_run": True,
                "rows": len(output.rows),
                "speakers": dict(Counter(r.speaker for r in output.rows)),
            })
        return True

    output.write(output_path)
    print(f"Written: {output_path} ({len(output.rows)} rows)")

    if json_result is not None:
        json_result.update({
            "success": True,
            "output": str(output_path),
            "rows": len(output.rows),
            "speakers": dict(Counter(r.speaker for r in output.rows)),
        })
    return True


def _cmd_build_csv(args: argparse.Namespace) -> int:
    """build-csv: 入力ファイル → YMM4 CSV 生成。複数ファイル対応。"""
    inputs = [Path(p) for p in args.input]
    fmt = getattr(args, "format", "text")

    if getattr(args, "balance_lines", False) and not args.max_lines:
        raise ValueError("--balance-lines requires --max-lines")
    if getattr(args, "wrap_px", None) is not None and not args.max_lines:
        raise ValueError("--wrap-px requires --max-lines")

    if len(inputs) == 1:
        input_path = inputs[0]
        if args.output:
            output_path = Path(args.output)
        else:
            output_path = input_path.with_name(f"{input_path.stem}_ymm4.csv")
        jr: dict | None = {"input": str(input_path)} if fmt == "json" else None
        try:
            success = _build_one(input_path, output_path, args, json_result=jr)
        except (ValueError, FileNotFoundError) as exc:
            if fmt == "json":
                jr = {"input": str(input_path), "success": False, "error": str(exc)}
                print(json.dumps(jr, ensure_ascii=False))
            else:
                print(f"Error: {exc}", file=sys.stderr)
            return 1
        if fmt == "json":
            print(json.dumps(jr, ensure_ascii=False))
        return 0 if success else 1

    # 複数ファイル
    if args.output:
        print("[WARN] -o is ignored with multiple inputs (each file gets {stem}_ymm4.csv)", file=sys.stderr)

    ok, fail = 0, 0
    results_list = []
    for input_path in inputs:
        output_path = input_path.with_name(f"{input_path.stem}_ymm4.csv")
        if fmt != "json":
            print(f"--- {input_path.name} ---")
        try:
            success = _build_one(input_path, output_path, args)
            if success:
                ok += 1
            else:
                fail += 1
            if fmt == "json":
                results_list.append({
                    "input": str(input_path),
                    "output": str(output_path),
                    "success": success,
                })
        except (ValueError, FileNotFoundError) as e:
            if fmt != "json":
                print(f"Error: {e}", file=sys.stderr)
            fail += 1
            if fmt == "json":
                results_list.append({
                    "input": str(input_path),
                    "output": None,
                    "success": False,
                    "error": str(e),
                })

    if fmt == "json":
        print(json.dumps({"batch": results_list, "ok": ok, "fail": fail}, ensure_ascii=False))
    else:
        print(f"\n=== Batch: {ok} succeeded, {fail} failed (of {len(inputs)} files) ===")
    return 1 if fail > 0 else 0




def _cmd_validate(args: argparse.Namespace) -> int:
    """validate: 入力ファイルのパース + 出力検証。"""
    input_path = Path(args.input)
    unlabeled = getattr(args, "unlabeled", False)

    script = normalize(input_path, unlabeled=unlabeled)
    print(f"OK: {len(script.utterances)} utterances parsed")

    speakers = sorted(set(u.speaker for u in script.utterances))
    print(f"Speakers: {', '.join(speakers)}")

    # handoff validation も実行
    output = assemble(script)
    results = validate(output)
    for r in results:
        prefix = "ERROR" if r.severity == Severity.ERROR else "WARN"
        print(f"[{prefix}] row {r.row_index}: {r.message}", file=sys.stderr)

    if has_errors(results):
        return 1
    return 0


def _cmd_inspect(args: argparse.Namespace) -> int:
    """inspect: 入力の詳細分析。マッピング結果のプレビュー。"""
    input_path = Path(args.input)
    speaker_map = _resolve_speaker_map(args)
    unlabeled = getattr(args, "unlabeled", False)

    script = normalize(input_path, unlabeled=unlabeled)

    print(f"Input: {input_path}")
    print(f"Utterances: {len(script.utterances)}")

    # 入力側の話者一覧
    input_speakers = sorted(set(u.speaker for u in script.utterances))
    print(f"Input speakers: {', '.join(input_speakers)}")

    if speaker_map:
        unmapped = find_unmapped_speakers(script, speaker_map)
        print("Speaker mapping:")
        for k, v in speaker_map.items():
            status = "(used)" if k in {u.speaker for u in script.utterances} else "(unused)"
            print(f"  {k} -> {v} {status}")
        if unmapped:
            print(f"Unmapped: {', '.join(sorted(unmapped))}")

    # ロール推定（--unlabeled 時に特に有用）
    if unlabeled:
        roles = analyze_speaker_roles(script)
        print("Speaker role analysis:")
        role_labels = {"host": "host (introduces topics, longer explanations)",
                       "guest": "guest (questions, short responses, reactions)",
                       "unknown": "unknown"}
        for sp in input_speakers:
            r = roles[sp]
            role_desc = role_labels.get(r["role"], r["role"])
            print(f"  {sp}: {role_desc}")
            print(f"    {r['utterances']} utterances, avg {r['avg_length']:.0f} chars")
            print(f"    short responses: {r['short_responses']}, questions: {r['questions']}, topic intros: {r['topic_intros']}")

        # speaker-map の推奨順序を提示
        host_sp = next((sp for sp in input_speakers if roles[sp]["role"] == "host"), None)
        guest_sp = next((sp for sp in input_speakers if roles[sp]["role"] == "guest"), None)
        if host_sp and guest_sp and not speaker_map:
            print(f"\nRecommended --speaker-map (host={host_sp}, guest={guest_sp}):")
            print(f"  To map host to character A and guest to character B:")
            print(f"  --speaker-map \"{host_sp}=<charA>,{guest_sp}=<charB>\"")

    output = assemble(script, speaker_map=speaker_map)
    _print_stats(output)

    return 0


def _cmd_diagnose_script(args: argparse.Namespace) -> int:
    """B-18: 台本機械診断を stdout に出す。"""
    input_path = Path(args.input)
    speaker_map = _resolve_speaker_map(args)
    unlabeled = getattr(args, "unlabeled", False)
    script = normalize(input_path, unlabeled=unlabeled)
    results = diagnose_script(
        script,
        speaker_map=speaker_map,
        expected_explainer=args.expected_explainer,
        expected_listener=args.expected_listener,
        long_run_threshold=args.long_run_threshold,
        listener_avg_ratio=args.listener_avg_ratio,
        strict=args.strict,
    )
    fmt = getattr(args, "diag_format", "text")
    meta: dict = {
        "input": str(input_path.resolve()),
        "utterance_count": len(script.utterances),
        "mapped_speaker_keys": sorted(set(speaker_map.keys())) if speaker_map else [],
    }
    if fmt == "json":
        payload = diagnostics_to_jsonable(results, meta=meta)
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        for d in results:
            sev = d.severity.name
            idx = "" if d.utterance_index is None else f" utt#{d.utterance_index}"
            print(f"[{sev}] {d.code}{idx}: {d.message}")
            print(f"  HINT: {d.hint}")
    return 1 if diagnostics_has_error(results) else 0


def _cmd_fetch_topics(args: argparse.Namespace) -> int:
    """fetch-topics: RSS/Atom フィードからトピック候補を取得する。"""
    from datetime import date
    from src.contracts.feed_source import FeedSource
    from src.feed.fetch import fetch_feed
    from src.feed.inoreader import fetch_inoreader_entries, load_inoreader_sources
    from src.feed.sources import load_opml_sources

    if args.limit < 1:
        print("Error: --limit must be a positive integer", file=sys.stderr)
        return 1
    if args.timeout < 1:
        print("Error: --timeout must be a positive integer", file=sys.stderr)
        return 1

    reader = getattr(args, "reader", "opml")
    after_date: str | None = None
    if getattr(args, "after", None):
        try:
            date.fromisoformat(args.after)
            after_date = args.after
        except ValueError:
            print(f"Error: invalid date format: {args.after} (expected YYYY-MM-DD)", file=sys.stderr)
            return 1

    fetched_entries = []
    source_reports: list[dict[str, object]] = []
    targets: list[tuple[str, FeedSource | None]] = []

    if reader == "inoreader":
        if getattr(args, "opml", None) or args.urls:
            print("Error: --reader inoreader cannot be combined with URL arguments or --opml.", file=sys.stderr)
            return 1
        try:
            sources = load_inoreader_sources()
            fetched_entries = fetch_inoreader_entries(limit=args.limit, sources=sources)
        except (ValueError, OSError) as e:
            print(f"Error fetching Inoreader stream: {e}", file=sys.stderr)
            return 1
        source_reports = [_feed_fetch_report(source.feed_url, source, status="listed") for source in sources]
        entry_counts = Counter(entry.source_url for entry in fetched_entries)
        for report in source_reports:
            count = entry_counts.get(report.get("feed_url"), 0)
            report["entry_count"] = count
            if count:
                report["status"] = "fetched"
    else:
        if getattr(args, "opml", None):
            sources = load_opml_sources(args.opml)
            if not sources and not args.urls:
                print("No feed sources found in OPML.", file=sys.stderr)
                return 0
            targets.extend((source.feed_url, source) for source in sources)
        targets.extend((url, None) for url in args.urls)

        if not targets:
            print("Error: fetch-topics requires at least one URL, --opml, or --reader inoreader.", file=sys.stderr)
            return 1

        for url, source in targets:
            report = _feed_fetch_report(url, source)
            try:
                if source is None:
                    entries = fetch_feed(url, timeout=args.timeout)
                else:
                    entries = fetch_feed(url, timeout=args.timeout, source=source)
            except (ValueError, OSError) as e:
                report["status"] = "error"
                report["error"] = str(e)
                source_reports.append(report)
                print(f"Error fetching {url}: {e}", file=sys.stderr)
                continue
            report["status"] = "fetched" if entries else "empty"
            report["entry_count"] = len(entries)
            source_reports.append(report)
            fetched_entries.extend(entries)

    all_entries = fetched_entries

    if after_date:
        all_entries = [e for e in all_entries if e.published and e.published >= after_date]

    matched_entries = all_entries
    all_entries = all_entries[:args.limit]
    _annotate_feed_fetch_reports(source_reports, matched_entries, all_entries)

    if not all_entries and not getattr(args, "with_fetch_report", False):
        print("No entries found.", file=sys.stderr)
        return 0

    fmt = getattr(args, "format", "text")
    output_lines: list[str] = []

    if fmt == "json":
        if getattr(args, "with_fetch_report", False):
            data = {
                "entries": [_feed_entry_to_json(e) for e in all_entries],
                "sources": source_reports,
            }
        else:
            data = [_feed_entry_to_json(e) for e in all_entries]
        output_lines.append(json.dumps(data, ensure_ascii=False, indent=2))
    elif fmt == "markdown":
        output_lines.append(_render_feed_entries_markdown(all_entries))
        if getattr(args, "with_fetch_report", False):
            output_lines.append("")
            output_lines.append(_render_feed_fetch_report_markdown(source_reports))
    else:
        seen_sources: set[str | None] = set()
        for entry in all_entries:
            if entry.source_url not in seen_sources:
                seen_sources.add(entry.source_url)
                today = date.today().isoformat()
                if entry.source_title:
                    output_lines.append(f"# Source: {entry.source_title} <{entry.source_url}> ({today})")
                else:
                    output_lines.append(f"# Source: {entry.source_url} ({today})")
            output_lines.append(entry.title)
        if getattr(args, "with_fetch_report", False):
            output_lines.append("")
            output_lines.append(_render_feed_fetch_report_text(source_reports))

    text = "\n".join(output_lines) + "\n"

    if getattr(args, "output", None):
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text, encoding="utf-8")
        print(f"Written: {out_path} ({len(all_entries)} entries)")
    else:
        sys.stdout.write(text)

    return 0


def _cmd_list_feed_sources(args: argparse.Namespace) -> int:
    """list-feed-sources: OPML から AI 側の購読一覧を表示する。"""
    from src.feed.inoreader import load_inoreader_sources
    from src.feed.sources import load_opml_sources

    reader = getattr(args, "reader", "opml")
    if reader == "inoreader":
        if getattr(args, "opml", None):
            print("Error: --reader inoreader cannot be combined with --opml.", file=sys.stderr)
            return 1
        try:
            sources = load_inoreader_sources()
        except (ValueError, OSError) as e:
            print(f"Error loading Inoreader subscriptions: {e}", file=sys.stderr)
            return 1
    else:
        if not getattr(args, "opml", None):
            print("Error: list-feed-sources requires --opml or --reader inoreader.", file=sys.stderr)
            return 1
        sources = load_opml_sources(args.opml)
    fmt = getattr(args, "format", "markdown")
    if fmt == "json":
        sys.stdout.write(json.dumps([_feed_source_to_json(s) for s in sources], ensure_ascii=False, indent=2) + "\n")
    else:
        sys.stdout.write(_render_feed_sources_markdown(sources) + "\n")
    return 0


def _cmd_rss_smoke(args: argparse.Namespace) -> int:
    """rss-smoke: live RSS source/fetch smoke with sanitized evidence output."""
    from datetime import date
    from src.feed.fetch import fetch_feed
    from src.feed.inoreader import fetch_inoreader_entries, load_inoreader_sources
    from src.feed.sources import load_opml_sources

    reader = getattr(args, "reader", "opml")
    after_date: str | None = None
    if getattr(args, "after", None):
        try:
            date.fromisoformat(args.after)
            after_date = args.after
        except ValueError:
            print(f"Error: invalid date format: {args.after} (expected YYYY-MM-DD)", file=sys.stderr)
            return 1

    source_reports: list[dict[str, object]] = []
    entries = []
    raw_input_location = "environment token"

    if reader == "inoreader":
        if getattr(args, "opml", None):
            print("Error: --reader inoreader cannot be combined with --opml.", file=sys.stderr)
            return 1
        try:
            sources = load_inoreader_sources()
            entries = fetch_inoreader_entries(limit=args.limit, sources=sources)
        except (ValueError, OSError) as e:
            print(f"Error fetching Inoreader smoke data: {e}", file=sys.stderr)
            return 1
        source_reports = [_feed_fetch_report(source.feed_url, source, status="listed") for source in sources]
        entry_counts = Counter(entry.source_url for entry in entries)
        for report in source_reports:
            count = entry_counts.get(report.get("feed_url"), 0)
            report["entry_count"] = count
            if count:
                report["status"] = "fetched"
    else:
        if not getattr(args, "opml", None):
            print("Error: rss-smoke requires --opml or --reader inoreader.", file=sys.stderr)
            return 1
        raw_input_location = f"not committed ({args.opml})"
        try:
            sources = load_opml_sources(args.opml)
        except (ValueError, OSError) as e:
            print(f"Error loading OPML smoke data: {e}", file=sys.stderr)
            return 1
        for source in sources:
            report = _feed_fetch_report(source.feed_url, source)
            try:
                source_entries = fetch_feed(source.feed_url, timeout=args.timeout, source=source)
            except (ValueError, OSError) as e:
                report["status"] = "error"
                report["error"] = str(e)
                source_reports.append(report)
                continue
            report["status"] = "fetched" if source_entries else "empty"
            report["entry_count"] = len(source_entries)
            source_reports.append(report)
            entries.extend(source_entries)

    matched_entries = entries
    if after_date:
        matched_entries = [entry for entry in entries if entry.published and entry.published >= after_date]
    shown_entries = matched_entries[:args.limit]
    _annotate_feed_fetch_reports(source_reports, matched_entries, shown_entries)

    evidence = _build_rss_smoke_evidence(
        input_kind="Inoreader read-only" if reader == "inoreader" else "OPML export",
        raw_input_location=raw_input_location,
        sources=sources,
        reports=source_reports,
        entries=shown_entries,
        after_date=after_date,
        limit=args.limit,
    )

    fmt = getattr(args, "format", "markdown")
    text = (
        json.dumps(evidence, ensure_ascii=False, indent=2)
        if fmt == "json"
        else _render_rss_smoke_evidence_markdown(evidence)
    )
    text += "\n"

    if getattr(args, "output", None):
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text, encoding="utf-8")
        print(f"Written: {out_path}")
    else:
        sys.stdout.write(text)

    return 0


def _feed_entry_to_json(entry) -> dict[str, object]:
    return {
        "title": entry.title,
        "published": entry.published,
        "source": entry.source_url,
        "url": entry.url,
        "summary": entry.summary,
        "source_title": entry.source_title,
        "source_categories": list(entry.source_categories),
    }


def _feed_source_to_json(source) -> dict[str, object]:
    return {
        "feed_url": source.feed_url,
        "title": source.title,
        "html_url": source.html_url,
        "categories": list(source.categories),
        "reader": source.reader,
        "reader_feed_id": source.reader_feed_id,
        "icon_url": source.icon_url,
    }


def _feed_fetch_report(url: str, source=None, *, status: str = "pending") -> dict[str, object]:
    return {
        "feed_url": source.feed_url if source else url,
        "title": source.title if source else None,
        "categories": list(source.categories) if source else [],
        "reader": source.reader if source else "url",
        "reader_feed_id": source.reader_feed_id if source else None,
        "status": status,
        "entry_count": 0,
        "matched_count": 0,
        "shown_count": 0,
        "error": None,
    }


def _annotate_feed_fetch_reports(reports: list[dict[str, object]], matched_entries, shown_entries) -> None:
    matched_counts = Counter(entry.source_url for entry in matched_entries)
    shown_counts = Counter(entry.source_url for entry in shown_entries)
    for report in reports:
        feed_url = report.get("feed_url")
        report["matched_count"] = matched_counts.get(feed_url, 0)
        report["shown_count"] = shown_counts.get(feed_url, 0)


def _build_rss_smoke_evidence(
    *,
    input_kind: str,
    raw_input_location: str,
    sources,
    reports: list[dict[str, object]],
    entries,
    after_date: str | None,
    limit: int,
) -> dict[str, object]:
    status_counts = Counter(str(report.get("status")) for report in reports)
    categories = {
        category
        for source in sources
        for category in getattr(source, "categories", ())
    }
    has_errors = status_counts.get("error", 0) > 0
    has_sources = len(sources) > 0
    has_entries = len(entries) > 0
    duplicate_title_count = _duplicate_source_title_count(sources)
    duplicate_feed_url_count = _duplicate_source_url_count(sources)

    return {
        "input_kind": input_kind,
        "raw_input_location": raw_input_location,
        "source_count": len(sources),
        "category_count": len(categories),
        "source_list_match": "manual_required" if has_sources else "needs_fix",
        "fetch_status_counts": {key: status_counts.get(key, 0) for key in ("fetched", "empty", "error", "listed")},
        "fetch_error_breakdown": _fetch_error_breakdown(reports),
        "duplicate_source_summary": {
            "duplicate_feed_url_count": duplicate_feed_url_count,
            "duplicate_title_count": duplicate_title_count,
            "handling": "manual_review" if duplicate_title_count else "none",
        },
        "representative_entry_fields": {
            "url": _entry_field_presence(entries, "url"),
            "summary": _entry_field_presence(entries, "summary"),
            "source_title": _entry_field_presence(entries, "source_title"),
            "source_categories": _entry_categories_presence(entries),
        },
        "source_categories_propagation": _source_categories_propagation_summary(sources, reports, entries),
        "notable_fixes_needed": _rss_smoke_fix_notes(has_sources, has_entries, has_errors),
        "after": after_date,
        "limit": limit,
        "next_move": _rss_smoke_next_move(input_kind, has_sources, has_entries, has_errors),
        "manual_hands_on": _rss_smoke_manual_hands_on(input_kind),
    }


def _duplicate_source_title_count(sources) -> int:
    titles = Counter(
        getattr(source, "title", None)
        for source in sources
        if getattr(source, "title", None)
    )
    return sum(1 for count in titles.values() if count > 1)


def _duplicate_source_url_count(sources) -> int:
    urls = Counter(
        getattr(source, "feed_url", None)
        for source in sources
        if getattr(source, "feed_url", None)
    )
    return sum(1 for count in urls.values() if count > 1)


def _fetch_error_breakdown(reports: list[dict[str, object]]) -> dict[str, int]:
    categories = Counter(
        _fetch_error_category(str(report.get("error") or ""))
        for report in reports
        if report.get("status") == "error"
    )
    return dict(sorted(categories.items()))


def _fetch_error_category(error: str) -> str:
    text = error.lower()
    if "timed out" in text or "timeout" in text:
        return "timeout"
    if "ssl" in text or "certificate" in text:
        return "ssl_error"
    if "http error 403" in text:
        return "http_403"
    if "http error 404" in text:
        return "http_404"
    if "http error" in text:
        match = re.search(r"http error (\d+)", text)
        return f"http_{match.group(1)}" if match else "http_error"
    if (
        "not well-formed" in text
        or "unrecognised feed format" in text
        or "mismatched tag" in text
        or "syntax error" in text
    ):
        return "parse_or_non_feed"
    if "forcibly closed" in text or "connection reset" in text or "remote end closed" in text:
        return "connection_closed"
    if "temporary failure" in text or "name or service not known" in text or "getaddrinfo failed" in text:
        return "dns_resolution"
    if "urlopen error" in text:
        return "urlopen_error_other"
    return "other"


def _source_categories_propagation_summary(sources, reports: list[dict[str, object]], entries) -> dict[str, object]:
    source_records_with_categories = sum(1 for source in sources if getattr(source, "categories", ()))
    source_records_without_categories = len(sources) - source_records_with_categories
    fetched_sources_with_categories = sum(
        1
        for report in reports
        if report.get("status") == "fetched" and report.get("categories")
    )
    matched_entries_from_categorized_sources = sum(
        int(report.get("matched_count") or 0)
        for report in reports
        if report.get("categories")
    )
    shown_entries_from_categorized_sources = sum(
        1 for entry in entries if getattr(entry, "source_categories", ())
    )
    if source_records_with_categories == 0:
        diagnosis = "parser_has_no_categories"
    elif matched_entries_from_categorized_sources > 0 and shown_entries_from_categorized_sources == 0:
        diagnosis = "representative_sample_from_uncategorized_sources"
    elif shown_entries_from_categorized_sources > 0:
        diagnosis = "propagated_to_representative_entries"
    else:
        diagnosis = "no_categorized_entries_matched"
    return {
        "source_records_with_categories": source_records_with_categories,
        "source_records_without_categories": source_records_without_categories,
        "fetched_sources_with_categories": fetched_sources_with_categories,
        "matched_entries_from_categorized_sources": matched_entries_from_categorized_sources,
        "shown_entries_from_categorized_sources": shown_entries_from_categorized_sources,
        "diagnosis": diagnosis,
    }


def _entry_field_presence(entries, attr: str) -> str:
    if not entries:
        return "absent"
    present = sum(1 for entry in entries if getattr(entry, attr, None))
    if present == 0:
        return "absent"
    if present == len(entries):
        return "present"
    return "partial"


def _entry_categories_presence(entries) -> str:
    if not entries:
        return "absent"
    present = sum(1 for entry in entries if getattr(entry, "source_categories", ()))
    if present == 0:
        return "absent"
    if present == len(entries):
        return "present"
    return "partial"


def _rss_smoke_fix_notes(has_sources: bool, has_entries: bool, has_errors: bool) -> list[str]:
    notes: list[str] = []
    if not has_sources:
        notes.append("source list is empty")
    if has_errors:
        notes.append("one or more feeds failed to fetch")
    if has_sources and not has_entries:
        notes.append("no representative entries were returned")
    return notes or ["none"]


def _rss_smoke_next_move(input_kind: str, has_sources: bool, has_entries: bool, has_errors: bool) -> str:
    if not has_sources:
        return "export a subscription OPML or verify the Inoreader token scope"
    if has_errors:
        return "clean failed feeds or rerun after confirming network/token access"
    if not has_entries:
        return "keep the source list, then rerun with a wider date window or later feed activity"
    if input_kind.startswith("OPML"):
        return "compare source list with the human RSS reader; if it matches, keep OPML as source of truth"
    return "compare source list with the human Inoreader view; if it matches, keep the read-only adapter path"


def _rss_smoke_manual_hands_on(input_kind: str) -> list[str]:
    if input_kind.startswith("OPML"):
        return [
            "Export OPML from the human RSS reader into an ignored path such as _local/rss/feeds.opml.xml.",
            "Compare source_count/category_count and spot-check feed titles/categories against the reader UI.",
            "Commit only this sanitized evidence, not the raw OPML or full article bodies.",
        ]
    return [
        "Create or retrieve a temporary Inoreader OAuth access token outside this repo.",
        "Set NLMYTGEN_INOREADER_ACCESS_TOKEN only for the smoke command, then remove it from the shell.",
        "Compare source_count/category_count and spot-check feed titles/categories against the Inoreader UI.",
        "Commit only this sanitized evidence, not tokens or full article bodies.",
    ]


def _render_feed_entries_markdown(entries) -> str:
    lines = [
        "| categories | source | published | title | url |",
        "|---|---|---|---|---|",
    ]
    for entry in entries:
        lines.append(
            "| "
            + " | ".join(
                [
                    _markdown_cell(" / ".join(entry.source_categories)),
                    _markdown_cell(entry.source_title or entry.source_url),
                    _markdown_cell(entry.published),
                    _markdown_cell(entry.title),
                    _markdown_cell(entry.url),
                ]
            )
            + " |"
        )
    return "\n".join(lines)


def _render_feed_fetch_report_markdown(reports: list[dict[str, object]]) -> str:
    lines = [
        "## Fetch report",
        "",
        "| status | entries | matched | shown | categories | title | feed_url | error |",
        "|---|---:|---:|---:|---|---|---|---|",
    ]
    for report in reports:
        lines.append(
            "| "
            + " | ".join(
                [
                    _markdown_cell(report.get("status")),
                    _markdown_cell(report.get("entry_count")),
                    _markdown_cell(report.get("matched_count")),
                    _markdown_cell(report.get("shown_count")),
                    _markdown_cell(" / ".join(report.get("categories") or [])),
                    _markdown_cell(report.get("title")),
                    _markdown_cell(report.get("feed_url")),
                    _markdown_cell(report.get("error")),
                ]
            )
            + " |"
        )
    return "\n".join(lines)


def _render_feed_fetch_report_text(reports: list[dict[str, object]]) -> str:
    lines = ["# Fetch report"]
    for report in reports:
        feed_url = report.get("feed_url")
        status = report.get("status")
        entry_count = report.get("entry_count")
        matched_count = report.get("matched_count")
        shown_count = report.get("shown_count")
        error = report.get("error")
        suffix = f" error={error}" if error else ""
        lines.append(f"{status}: {feed_url} entries={entry_count} matched={matched_count} shown={shown_count}{suffix}")
    return "\n".join(lines)


def _render_rss_smoke_evidence_markdown(evidence: dict[str, object]) -> str:
    status_counts = evidence["fetch_status_counts"]
    error_breakdown = evidence.get("fetch_error_breakdown", {})
    duplicate_summary = evidence.get("duplicate_source_summary", {})
    fields = evidence["representative_entry_fields"]
    category_propagation = evidence.get("source_categories_propagation", {})
    manual_steps = evidence["manual_hands_on"]
    error_breakdown_text = ", ".join(
        f"{category}={count}" for category, count in error_breakdown.items()
    ) or "none"
    lines = [
        "# RSS Live Smoke Evidence",
        "",
        f"- input kind: {evidence['input_kind']}",
        f"- raw input location: {evidence['raw_input_location']}",
        f"- source count: {evidence['source_count']}",
        f"- category count: {evidence['category_count']}",
        f"- source-list match: {evidence['source_list_match']}",
        (
            "- fetch status counts: "
            f"fetched={status_counts['fetched']}, "
            f"empty={status_counts['empty']}, "
            f"error={status_counts['error']}, "
            f"listed={status_counts['listed']}"
        ),
        (
            "- representative entry fields: "
            f"url={fields['url']}, "
            f"summary={fields['summary']}, "
            f"source_title={fields['source_title']}, "
            f"source_categories={fields['source_categories']}"
        ),
        f"- fetch error breakdown: {error_breakdown_text}",
        (
            "- duplicate source summary: "
            f"feed_url_duplicates={duplicate_summary.get('duplicate_feed_url_count', 0)}, "
            f"title_duplicates={duplicate_summary.get('duplicate_title_count', 0)}, "
            f"handling={duplicate_summary.get('handling', 'none')}"
        ),
        (
            "- source_categories propagation: "
            f"source_records_with_categories={category_propagation.get('source_records_with_categories', 0)}, "
            f"source_records_without_categories={category_propagation.get('source_records_without_categories', 0)}, "
            f"fetched_sources_with_categories={category_propagation.get('fetched_sources_with_categories', 0)}, "
            f"matched_entries_from_categorized_sources={category_propagation.get('matched_entries_from_categorized_sources', 0)}, "
            f"shown_entries_from_categorized_sources={category_propagation.get('shown_entries_from_categorized_sources', 0)}, "
            f"diagnosis={category_propagation.get('diagnosis', 'unknown')}"
        ),
        f"- notable fixes needed: {', '.join(evidence['notable_fixes_needed'])}",
        f"- after: {_markdown_cell(evidence.get('after'))}",
        f"- limit: {evidence['limit']}",
        f"- next move: {evidence['next_move']}",
        "",
        "## Manual Hands-On",
        "",
    ]
    lines.extend(f"{index}. {step}" for index, step in enumerate(manual_steps, start=1))
    return "\n".join(lines)


def _render_feed_sources_markdown(sources) -> str:
    lines = [
        "| categories | title | feed_url | html_url | reader |",
        "|---|---|---|---|---|",
    ]
    for source in sources:
        lines.append(
            "| "
            + " | ".join(
                [
                    _markdown_cell(" / ".join(source.categories)),
                    _markdown_cell(source.title),
                    _markdown_cell(source.feed_url),
                    _markdown_cell(source.html_url),
                    _markdown_cell(source.reader),
                ]
            )
            + " |"
        )
    return "\n".join(lines)


def _markdown_cell(value: object) -> str:
    if value is None or value == "":
        return "-"
    text = str(value).replace("\r", " ").replace("\n", " ").strip()
    return text.replace("|", "\\|") or "-"


def _cmd_generate_map(args: argparse.Namespace) -> int:
    """generate-map: 入力ファイルから話者マッピングテンプレートを生成する。"""
    input_path = Path(args.input)
    unlabeled = getattr(args, "unlabeled", False)
    script = normalize(input_path, unlabeled=unlabeled)

    speakers = sorted(set(u.speaker for u in script.utterances))
    fmt = getattr(args, "format", "text")

    # ロール推定（--unlabeled 時）
    roles = analyze_speaker_roles(script) if unlabeled else {}

    if fmt == "json":
        data = {s: s for s in speakers}
        if roles:
            data["_roles"] = {s: roles[s]["role"] for s in speakers}
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print("# Speaker map template")
        print(f"# Generated from: {input_path.name}")
        print(f"# Edit the values (right side of =) to YMM4 character names")
        if roles:
            for s in speakers:
                role = roles[s]["role"]
                hint = "host: longer explanations, topic intros" if role == "host" else "guest: short responses, questions"
                print(f"# {s} = {hint}")
        for s in speakers:
            print(f"{s}={s}")

    return 0


def _cmd_build_cue_packet(args: argparse.Namespace) -> int:
    """build-cue-packet: 外部 LLM/Automation 用の cue memo packet を生成する。"""
    input_path = Path(args.input)
    script = normalize(input_path, unlabeled=getattr(args, "unlabeled", False))
    speaker_map = _resolve_speaker_map(args)

    payload = build_cue_packet_payload(
        script,
        source_name=input_path.name,
        speaker_map=speaker_map,
    )

    fmt = getattr(args, "format", "markdown")
    bundle_dir_raw = getattr(args, "bundle_dir", None)

    if bundle_dir_raw:
        bundle_dir = Path(bundle_dir_raw)
        bundle_dir.mkdir(parents=True, exist_ok=True)
        stem = input_path.stem
        md_path = bundle_dir / f"{stem}_cue_packet.md"
        json_path = bundle_dir / f"{stem}_cue_packet.json"
        proof_path = bundle_dir / f"{stem}_cue_workflow_proof.md"

        packet_markdown = render_cue_packet_markdown(payload)
        packet_json = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
        packet_command = f"python -m src.cli.main build-cue-packet {input_path}"
        proof_text = render_cue_workflow_proof(
            source_name=input_path.name,
            packet_markdown_name=md_path.name,
            packet_json_name=json_path.name,
            packet_command=packet_command,
            payload=payload,
        )

        md_path.write_text(packet_markdown, encoding="utf-8")
        json_path.write_text(packet_json, encoding="utf-8")
        if not proof_path.exists():
            proof_path.write_text(proof_text, encoding="utf-8")
        print(f"Written bundle: {md_path}, {json_path}, {proof_path}")
        return 0

    if fmt == "json":
        text = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    else:
        text = render_cue_packet_markdown(payload)

    if getattr(args, "output", None):
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text, encoding="utf-8")
        print(f"Written: {out_path}")
    else:
        sys.stdout.write(text)

    return 0


def _cmd_build_diagram_packet(args: argparse.Namespace) -> int:
    """build-diagram-packet: 外部 LLM/Automation 用の diagram brief packet を生成する。"""
    input_path = Path(args.input)
    script = normalize(input_path, unlabeled=getattr(args, "unlabeled", False))
    speaker_map = _resolve_speaker_map(args)

    payload = build_diagram_brief_payload(
        script,
        source_name=input_path.name,
        speaker_map=speaker_map,
    )

    fmt = getattr(args, "format", "markdown")
    bundle_dir_raw = getattr(args, "bundle_dir", None)

    if bundle_dir_raw:
        bundle_dir = Path(bundle_dir_raw)
        bundle_dir.mkdir(parents=True, exist_ok=True)
        stem = input_path.stem
        md_path = bundle_dir / f"{stem}_diagram_packet.md"
        json_path = bundle_dir / f"{stem}_diagram_packet.json"
        proof_path = bundle_dir / f"{stem}_diagram_workflow_proof.md"
        rerun_prompt_path = bundle_dir / f"{stem}_diagram_rerun_prompt.txt"
        rerun_diff_path = bundle_dir / f"{stem}_diagram_rerun_diff_template.md"
        quickstart_path = bundle_dir / f"{stem}_diagram_quickstart.md"
        baseline_notes_path = bundle_dir / f"{stem}_diagram_baseline_notes.md"

        packet_markdown = render_diagram_brief_markdown(payload)
        packet_json = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
        packet_command = f"python -m src.cli.main build-diagram-packet {input_path}"
        proof_text = render_diagram_workflow_proof(
            source_name=input_path.name,
            packet_markdown_name=md_path.name,
            packet_json_name=json_path.name,
            packet_command=packet_command,
            payload=payload,
        )
        rerun_prompt_text = render_diagram_rerun_prompt()
        rerun_diff_text = render_diagram_rerun_diff_template()
        baseline_notes_text = render_diagram_baseline_notes_template(
            target_diagram_count=payload["response_preferences"]["target_diagram_count"],
            section_seeds=payload["context"].get("section_seeds"),
        )
        quickstart_text = render_diagram_quickstart(
            packet_name=md_path.name,
            rerun_prompt_name=rerun_prompt_path.name,
            diff_template_name=rerun_diff_path.name,
            proof_log_name=proof_path.name,
            baseline_notes_name=baseline_notes_path.name if baseline_notes_path.exists() else None,
        )

        md_path.write_text(packet_markdown, encoding="utf-8")
        json_path.write_text(packet_json, encoding="utf-8")
        if not proof_path.exists():
            proof_path.write_text(proof_text, encoding="utf-8")
        if not baseline_notes_path.exists():
            baseline_notes_path.write_text(baseline_notes_text, encoding="utf-8")
        rerun_prompt_path.write_text(rerun_prompt_text, encoding="utf-8")
        rerun_diff_path.write_text(rerun_diff_text, encoding="utf-8")
        quickstart_path.write_text(quickstart_text, encoding="utf-8")
        print(
            "Written bundle: "
            f"{md_path}, {json_path}, {proof_path}, {rerun_prompt_path}, "
            f"{rerun_diff_path}, {quickstart_path}, {baseline_notes_path}"
        )
        return 0

    if fmt == "json":
        text = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    else:
        text = render_diagram_brief_markdown(payload)

    if getattr(args, "output", None):
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text, encoding="utf-8")
        print(f"Written: {out_path}")
    else:
        sys.stdout.write(text)

    return 0


def _add_speaker_map_args(parser: argparse.ArgumentParser) -> None:
    """--speaker-map / --speaker-map-file 引数を追加する。"""
    parser.add_argument(
        "--speaker-map",
        help="Speaker name mapping (e.g., Host1=れいむ,Host2=まりさ)",
    )
    parser.add_argument(
        "--speaker-map-file",
        help="Speaker map file (.json or key=value text)",
    )


def _add_unlabeled_arg(parser: argparse.ArgumentParser) -> None:
    """--unlabeled 引数を追加する。"""
    parser.add_argument(
        "--unlabeled", action="store_true",
        help="Treat input as unlabeled text (alternating Speaker_A/Speaker_B)",
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="nlmytgen",
        description="NotebookLM transcript to YMM4 CSV pipeline",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_episode_video = subparsers.add_parser(
        "build-episode-video",
        help="Build one manifest-locked episode through validated internal-review MP4",
    )
    p_episode_source = p_episode_video.add_mutually_exclusive_group(required=True)
    p_episode_source.add_argument("--episode", help="Episode manifest path")
    p_episode_source.add_argument(
        "--factory-package",
        help="Factory Package v2 descriptor; currently accepted for write-free dry-run only",
    )
    p_episode_video.add_argument(
        "--render", action="store_true", help="Run YMM4 output and validate the review MP4"
    )
    p_episode_video.add_argument(
        "--dry-run", action="store_true", help="Validate inputs and print the stage plan without writes"
    )
    p_episode_video.add_argument(
        "--resume", action="store_true", help="Verify and continue an existing run without overwriting media"
    )
    p_episode_video.add_argument(
        "--run-id",
        help="Optional safe run destination override; episode content remains unchanged",
    )
    p_episode_video.add_argument(
        "--force",
        action="store_true",
        help="Archive the existing local run and rebuild it from protected inputs",
    )

    p_factory_validate = subparsers.add_parser(
        "validate-factory-package",
        help="Validate and normalize one tracked Factory Package v2 descriptor",
    )
    p_factory_validate.add_argument(
        "--package",
        required=True,
        type=Path,
        help="Repository-relative Factory Package v2 descriptor",
    )
    p_factory_validate.add_argument(
        "--check-live",
        action="store_true",
        help="Read-only hash check for declared live/private artifacts when present",
    )
    p_factory_validate.add_argument(
        "--require-lifecycle",
        choices=[
            "package_prepared",
            "source_project_ready",
            "rendered",
            "human_accepted",
        ],
        help="Require the normalized package lifecycle to have reached this state",
    )
    p_factory_validate.add_argument(
        "--format",
        choices=["text", "json"],
        default="json",
        dest="factory_format",
        help="Output format (default: json)",
    )

    p_factory_queue = subparsers.add_parser(
        "evaluate-factory-queue",
        help="Evaluate a bounded mixed-version Factory Package queue",
    )
    p_factory_queue.add_argument(
        "--queue",
        required=True,
        type=Path,
        help="Repository-relative Factory Queue v1 descriptor",
    )
    p_factory_queue.add_argument(
        "--check-live",
        action="store_true",
        help="Read-only hash check for declared live/private artifacts when present",
    )
    p_factory_queue.add_argument(
        "--execute-safe-stages",
        action="store_true",
        help="Run validation-only package dry-runs without product writes",
    )
    p_factory_queue.add_argument(
        "--format",
        choices=["json"],
        default="json",
        dest="factory_queue_format",
        help="Output format (json only)",
    )

    p_factory_execute = subparsers.add_parser(
        "execute-factory-queue",
        help="Plan or execute one exact bounded Factory Queue change set",
    )
    p_factory_execute.add_argument(
        "--queue",
        required=True,
        type=Path,
        help="Exact Factory Queue v1 descriptor",
    )
    p_factory_execute.add_argument(
        "--change-set",
        required=True,
        type=Path,
        help="Versioned bounded change-set descriptor",
    )
    p_factory_execute.add_argument(
        "--authority-file",
        type=Path,
        default=None,
        help="One-shot authority set required only for mutating execute mode",
    )
    p_factory_execute.add_argument(
        "--execute",
        action="store_true",
        help="Execute exact selected entries serially; default is plan-only",
    )
    p_factory_execute.add_argument(
        "--resume-journal",
        type=Path,
        default=None,
        help="Exact prior execution journal for append-only resume",
    )
    p_factory_execute.add_argument(
        "--format",
        choices=["json"],
        default="json",
        dest="factory_execute_format",
        help="Output format (json only)",
    )

    p_portable_build = subparsers.add_parser(
        "build-portable-review-bundle",
        help="Build one immutable offline review bundle and deterministic ZIP",
    )
    p_portable_build.add_argument(
        "--packet",
        required=True,
        type=Path,
        help="Exact repository-relative queue-derived review packet directory",
    )
    p_portable_build.add_argument(
        "--output",
        required=True,
        type=Path,
        help="New versioned repository-relative bundle directory",
    )
    p_portable_build.add_argument(
        "--archive",
        required=True,
        type=Path,
        help="New versioned repository-relative ZIP archive",
    )
    p_portable_build.add_argument(
        "--descriptor",
        type=Path,
        default=None,
        help="Exact tracked bundle descriptor; auto-resolved when omitted",
    )
    p_portable_build.add_argument(
        "--format",
        choices=["json"],
        default="json",
        dest="portable_build_format",
        help="Output format (json only)",
    )

    p_portable_validate = subparsers.add_parser(
        "validate-portable-review-bundle",
        help="Validate a portable review bundle directory or ZIP without playback",
    )
    p_portable_validate.add_argument(
        "--bundle",
        required=True,
        type=Path,
        help="Portable review bundle directory or ZIP",
    )
    p_portable_validate.add_argument(
        "--check-machine-open",
        action="store_true",
        help="Decode bundled media and check offline-open prerequisites silently",
    )
    p_portable_validate.add_argument(
        "--format",
        choices=["json"],
        default="json",
        dest="portable_validate_format",
        help="Output format (json only)",
    )

    p_portable_ingest = subparsers.add_parser(
        "ingest-portable-review-bundle",
        help="Ingest one authorized local review bundle into a recipient registry",
    )
    p_portable_ingest.add_argument(
        "--archive",
        required=True,
        type=Path,
        help="Exact local portable review bundle ZIP",
    )
    p_portable_ingest.add_argument(
        "--registry",
        required=True,
        type=Path,
        help="Recipient-side append-only registry JSON",
    )
    p_portable_ingest.add_argument(
        "--destination",
        required=True,
        type=Path,
        help="New recipient transport destination",
    )
    p_portable_ingest.add_argument(
        "--authority",
        required=True,
        type=Path,
        help="Exact recipient and transport authority JSON",
    )
    p_portable_ingest.add_argument(
        "--recipient-id",
        required=True,
        help="Expected recipient identity",
    )
    p_portable_ingest.add_argument(
        "--available-named-terminal-id",
        help="Exact currently available named-terminal identity",
    )
    p_portable_ingest.add_argument(
        "--resume-existing-transport",
        action="store_true",
        help=(
            "Revalidate and register a complete existing transport after an "
            "interrupted registry update"
        ),
    )
    p_portable_ingest.add_argument(
        "--format",
        choices=["json"],
        default="json",
        dest="portable_ingest_format",
        help="Output format (json only)",
    )

    p_factory_advance = subparsers.add_parser(
        "advance-factory-package",
        help="Plan or execute one bounded queue-selected lifecycle promotion",
    )
    p_factory_advance.add_argument(
        "--queue",
        required=True,
        type=Path,
        help="Exact predecessor Factory Queue descriptor",
    )
    p_factory_advance.add_argument(
        "--package-id",
        required=True,
        help="Package ID selected by the bounded queue",
    )
    p_factory_advance.add_argument(
        "--to-lifecycle",
        required=True,
        help="Requested lifecycle: source_project_ready or rendered",
    )
    p_factory_advance.add_argument(
        "--authority-id",
        required=True,
        help="Exact supervisor authority ID for the requested lifecycle edge",
    )
    p_factory_advance.add_argument(
        "--render-authority-id",
        default=None,
        help="Deprecated duplicate authority field; rejected by bounded operations",
    )
    p_factory_advance.add_argument(
        "--execute",
        action="store_true",
        help="Execute the exact bounded lifecycle edge; default is plan-only",
    )
    p_factory_advance.add_argument(
        "--format",
        choices=["json"],
        default="json",
        dest="factory_advance_format",
        help="Output format (json only)",
    )

    # build-csv
    p_build = subparsers.add_parser("build-csv", help="Build YMM4 CSV from input")
    p_build.add_argument("input", nargs="+", help="Input file path(s) (.txt or .csv)")
    p_build.add_argument("-o", "--output", help="Output CSV path")
    _add_speaker_map_args(p_build)
    _add_unlabeled_arg(p_build)
    p_build.add_argument("--merge-consecutive", action="store_true",
                         help="Merge consecutive utterances from the same speaker")
    p_build.add_argument("--max-length", type=int, metavar="N",
                         help="Split utterances longer than N chars at sentence boundaries")
    p_build.add_argument("--display-width", action="store_true",
                         help="Use display width (fullwidth=2, halfwidth=1) for --max-length")
    p_build.add_argument("--max-lines", type=int, metavar="N",
                         help="Split to fit within N display lines (uses --chars-per-line)")
    p_build.add_argument("--chars-per-line", type=int, default=40, metavar="N",
                         help="Display width per line for --max-lines (default: 40)")
    p_build.add_argument("--subtitle-font-scale", type=_positive_percent, metavar="PERCENT",
                         help="Subtitle font scale percent used to narrow effective chars/line (default: 100)")
    p_build.add_argument("--subtitle-font-source-ymmp",
                         help="YMM4 project to infer subtitle font scale from FontSize when scale is omitted")
    p_build.add_argument("--subtitle-base-font-size", type=_positive_percent, default=45.0, metavar="N",
                         help="Base YMM4 subtitle FontSize treated as 100%% for --subtitle-font-source-ymmp (default: 45)")
    p_build.add_argument("--wrap-px", type=_positive_float, metavar="PX",
                         help="Measured subtitle line width in pixels/units; enables measured reflow with --max-lines")
    p_build.add_argument("--wrap-safety", type=_wrap_safety_value, default=0.94, metavar="RATIO",
                         help="Safety factor applied to --wrap-px (default: 0.94)")
    p_build.add_argument("--measure-backend", choices=["eaw", "wpf"],
                         help="Measured reflow backend for --wrap-px (default: wpf when font data exists, otherwise eaw)")
    p_build.add_argument("--font-family",
                         help="Font family for --measure-backend wpf; inferred from --subtitle-font-source-ymmp when possible")
    p_build.add_argument("--font-size", type=_positive_float, metavar="PX",
                         help="Font size for --measure-backend wpf; inferred from --subtitle-font-source-ymmp when possible")
    p_build.add_argument("--letter-spacing", type=float, default=0.0, metavar="PX",
                         help="Additional per-character spacing for measured text width (default: 0)")
    p_build.add_argument("--measure-exe",
                         help="Path to MeasureTextWpf.exe (or set NLMYTGEN_WPF_MEASURE_EXE)")
    p_build.add_argument("--balance-lines", action="store_true",
                         help="Insert a natural line break for 2-line subtitles (requires --max-lines)")
    p_build.add_argument("--reflow-v2", action="store_true",
                         help="Use v2 reflow algorithm (balanced page+line splitting, requires --max-lines)")
    p_build.add_argument("--dry-run", action="store_true", help="Preview without writing")
    p_build.add_argument("--stats", action="store_true", help="Show speaker statistics")
    p_build.add_argument("--format", choices=["text", "json"], default="text",
                         help="Output format for results (default: text)")

    # validate
    p_validate = subparsers.add_parser("validate", help="Validate input file")
    p_validate.add_argument("input", help="Input file path (.txt or .csv)")
    _add_unlabeled_arg(p_validate)

    # build-cue-packet
    p_cue = subparsers.add_parser(
        "build-cue-packet",
        help="Build a text-only cue packet for external LLM/Automation",
    )
    p_cue.add_argument("input", help="Input file path (.txt or .csv)")
    p_cue.add_argument("-o", "--output", help="Output packet path (default: stdout)")
    p_cue.add_argument("--format", choices=["markdown", "json"], default="markdown",
                       help="Packet format (default: markdown)")
    p_cue.add_argument("--bundle-dir",
                       help="Write packet markdown/json plus a workflow-proof template into DIR")
    _add_speaker_map_args(p_cue)
    _add_unlabeled_arg(p_cue)

    # build-diagram-packet
    p_diagram = subparsers.add_parser(
        "build-diagram-packet",
        help="Build a text-only diagram brief packet for external LLM/Automation",
    )
    p_diagram.add_argument("input", help="Input file path (.txt or .csv)")
    p_diagram.add_argument("-o", "--output", help="Output packet path (default: stdout)")
    p_diagram.add_argument("--format", choices=["markdown", "json"], default="markdown",
                           help="Packet format (default: markdown)")
    p_diagram.add_argument("--bundle-dir",
                           help="Write packet markdown/json plus a workflow-proof template into DIR")
    _add_speaker_map_args(p_diagram)
    _add_unlabeled_arg(p_diagram)

    # inspect
    p_inspect = subparsers.add_parser("inspect", help="Inspect input and preview mapping")
    p_inspect.add_argument("input", help="Input file path (.txt or .csv)")
    _add_speaker_map_args(p_inspect)
    _add_unlabeled_arg(p_inspect)

    # fetch-topics
    p_fetch = subparsers.add_parser("fetch-topics", help="Fetch topic candidates from RSS/Atom feeds")
    p_fetch.add_argument("urls", nargs="*", metavar="URL", help="RSS/Atom feed URL(s)")
    p_fetch.add_argument("--opml", help="OPML subscription list exported from a human RSS reader")
    p_fetch.add_argument("--reader", choices=["opml", "inoreader"], default="opml", help="Feed reader source (default: opml/direct URL)")
    p_fetch.add_argument("-o", "--output", help="Output file path (default: stdout)")
    p_fetch.add_argument("-n", "--limit", type=int, default=20, help="Max entries to show (default: 20)")
    p_fetch.add_argument("--after", metavar="YYYY-MM-DD", help="Only entries published after this date")
    p_fetch.add_argument("--format", choices=["text", "json", "markdown"], default="text", help="Output format (default: text)")
    p_fetch.add_argument("--timeout", type=int, default=10, help="HTTP timeout in seconds (default: 10)")
    p_fetch.add_argument("--with-fetch-report", action="store_true", help="Include per-feed fetch coverage report")

    # list-feed-sources
    p_sources = subparsers.add_parser("list-feed-sources", help="List feed subscriptions from OPML")
    p_sources.add_argument("--opml", help="OPML subscription list exported from a human RSS reader")
    p_sources.add_argument("--reader", choices=["opml", "inoreader"], default="opml", help="Feed reader source (default: opml)")
    p_sources.add_argument("--format", choices=["markdown", "json"], default="markdown", help="Output format (default: markdown)")

    # rss-smoke
    p_rss_smoke = subparsers.add_parser("rss-smoke", help="Run RSS source/fetch smoke and emit sanitized evidence")
    p_rss_smoke.add_argument("--opml", help="OPML subscription list exported from a human RSS reader")
    p_rss_smoke.add_argument("--reader", choices=["opml", "inoreader"], default="opml", help="Feed reader source (default: opml)")
    p_rss_smoke.add_argument("-o", "--output", help="Output evidence file path (default: stdout)")
    p_rss_smoke.add_argument("-n", "--limit", type=int, default=20, help="Max entries to inspect (default: 20)")
    p_rss_smoke.add_argument("--after", metavar="YYYY-MM-DD", help="Only entries published after this date")
    p_rss_smoke.add_argument("--format", choices=["markdown", "json"], default="markdown", help="Output format (default: markdown)")
    p_rss_smoke.add_argument("--timeout", type=int, default=10, help="HTTP timeout in seconds (default: 10)")

    # generate-map
    p_genmap = subparsers.add_parser("generate-map", help="Generate speaker map template from input")
    p_genmap.add_argument("input", help="Input file path (.txt or .csv)")
    _add_unlabeled_arg(p_genmap)
    p_genmap.add_argument("--format", choices=["text", "json"], default="text",
                          help="Output format (default: text)")

    # extract-template
    p_extract = subparsers.add_parser(
        "extract-template",
        help="Extract face_map / bg_map from an existing ymmp",
    )
    p_extract.add_argument("ymmp", help="Input ymmp file path")
    p_extract.add_argument("-o", "--output-dir",
                           help="Output directory for face_map.json and bg_map.json")
    p_extract.add_argument("--format", choices=["json", "summary"], default="summary",
                           help="Output format (default: summary to stdout)")
    p_extract.add_argument("--labeled", action="store_true",
                           help="Use Remark field as IR label (character-scoped output)")

    # measure-timeline-routes
    p_measure = subparsers.add_parser(
        "measure-timeline-routes",
        help="Inspect motion / transition / bg_anim candidate routes in a ymmp",
    )
    p_measure.add_argument("ymmp", help="Input ymmp file path")
    p_measure.add_argument("-o", "--output", help="Output report path")
    p_measure.add_argument("--expect",
                           help="Expected route contract JSON (category -> [routes])")
    p_measure.add_argument("--profile",
                           help="Contract profile name inside --expect JSON")
    p_measure.add_argument("--format", choices=["text", "json"], default="text",
                           help="Output format (default: text)")

    # probe-ymmp-variations
    p_variation = subparsers.add_parser(
        "probe-ymmp-variations",
        help="Inspect manual YMM4 clips and optionally append conservative review variants",
    )
    p_variation.add_argument("ymmp", help="Input ymmp file path")
    p_variation.add_argument(
        "-o",
        "--output",
        help="Output review ymmp path; when omitted, no ymmp is written",
    )
    p_variation.add_argument(
        "--review-seed",
        help=(
            "YMM4-saved full project canvas used for -o review output; "
            "keeps source templates as extraction inputs only"
        ),
    )
    p_variation.add_argument(
        "--review-spacing",
        type=int,
        default=120,
        help="Frame spacing between appended review variants (default: 120)",
    )
    p_variation.add_argument(
        "--format",
        choices=["json", "text"],
        default="json",
        help="Output report format (default: json)",
    )

    # build-motion-recipes
    p_motion_recipes = subparsers.add_parser(
        "build-motion-recipes",
        help="G-26: build purpose-driven YMM4 motion recipe review artifacts",
    )
    p_motion_recipes.add_argument(
        "--brief",
        default="samples/recipe_briefs/g26_motion_recipe_brief.v1.json",
        help="Motion recipe brief JSON (default: samples/recipe_briefs/g26_motion_recipe_brief.v1.json)",
    )
    p_motion_recipes.add_argument(
        "--recipe-id",
        help="Build only the matching recipe goal_id (default: build all brief recipes)",
    )
    p_motion_recipes.add_argument(
        "--seed",
        default="samples/canonical.ymmp",
        help="YMM4-saved full project canvas seed (default: samples/canonical.ymmp)",
    )
    p_motion_recipes.add_argument(
        "--template-source",
        default="samples/templates/skit_group/delivery_v1_templates.ymmp",
        help="YMM4 template source with GroupItem/ImageItem actor clips",
    )
    p_motion_recipes.add_argument(
        "--effect-catalog",
        default="samples/effect_catalog.json",
        help="YMM4 effect catalog JSON (default: samples/effect_catalog.json)",
    )
    p_motion_recipes.add_argument(
        "--effect-samples",
        default="samples/_probe/b2/effect_full_samples.json",
        help="Optional concrete effect sample JSON (default: samples/_probe/b2/effect_full_samples.json)",
    )
    p_motion_recipes.add_argument(
        "--motion-library",
        default="samples/tachie_motion_map_library.json",
        help="Motion preset library JSON (default: samples/tachie_motion_map_library.json)",
    )
    p_motion_recipes.add_argument(
        "--corpus-ymmp",
        default="_tmp/g26/composition/演出_palette_v2.ymmp",
        help="Optional candidate composition corpus ymmp (default: _tmp/g26/composition/演出_palette_v2.ymmp)",
    )
    p_motion_recipes.add_argument(
        "--out-ymmp",
        "--out-yMMP",
        dest="out_ymmp",
        default=None,
        help="Output review ymmp path",
    )
    p_motion_recipes.add_argument(
        "--out-readback",
        default=None,
        help="Output machine readback JSON path",
    )
    p_motion_recipes.add_argument(
        "--out-manifest",
        default=None,
        help="Output review manifest markdown path",
    )
    p_motion_recipes.add_argument(
        "--format",
        choices=["json", "text"],
        default="json",
        help="Output summary format (default: json)",
    )

    # patch-ymmp
    p_patch = subparsers.add_parser(
        "patch-ymmp",
        help="Apply production IR to an existing ymmp (face + bg + slot patch)",
    )
    p_patch.add_argument("ymmp", help="Input ymmp file path")
    p_patch.add_argument("ir_json", help="Production IR JSON file path")
    p_patch.add_argument("--face-map", help="Face label → parts file path mapping (JSON)")
    p_patch.add_argument("--face-map-bundle", help="G-19: Face map bundle registry JSON (multi-body)")
    p_patch.add_argument("--bg-map", help="BG label → image/video file path mapping (JSON)")
    p_patch.add_argument("--slot-map", help="Slot label -> x/y/zoom mapping (JSON or registry)")
    p_patch.add_argument("--overlay-map", help="Overlay label -> image asset mapping (JSON or registry)")
    p_patch.add_argument("--se-map", help="SE label -> audio asset mapping (JSON or registry)")
    p_patch.add_argument(
        "--timeline-profile",
        choices=[
            "motion_only",
            "motion_bg_anim_minimal",
            "motion_bg_anim_effects",
            "production_ai_monitoring_lane",
            "group_motion_only",
        ],
        default=None,
        help="G-17: timeline_route_contract.json のプロファイル (maps と併用)",
    )
    p_patch.add_argument(
        "--motion-map",
        help="G-17: JSON motion ラベル → {video_effect: {...}} (プロファイル適用時)",
    )
    p_patch.add_argument(
        "--tachie-motion-map",
        help="Phase2: JSON motion ラベル → VideoEffects 配列（--timeline-profile 未指定時に区間分割適用）",
    )
    p_patch.add_argument(
        "--transition-map",
        help="JSON: transition ラベル → VoiceItem へマージするフィールド辞書",
    )
    p_patch.add_argument(
        "--bg-anim-map",
        help="JSON: bg_anim ラベル → {video_effect: {...}} (Layer 0 Image/Video の VideoEffects へ)",
    )
    p_patch.add_argument(
        "--group-motion-map",
        help="A案: group_motion ラベル → {x,y,zoom}（既存 GroupItem の幾何）",
    )
    p_patch.add_argument(
        "--skit-group-registry",
        help="G-24: skit_group canonical anchor / exact-fallback-manual_note registry JSON",
    )
    p_patch.add_argument(
        "--skit-group-template-source",
        help="G-24: repo-tracked ymmp template library for skit_group GroupItem placement",
    )
    p_patch.add_argument(
        "--skit-group-only",
        action="store_true",
        help="G-24: apply only skit_group GroupItem placement; skip face/bg/timeline patch paths",
    )
    p_patch.add_argument(
        "--skit-group-compact-review",
        action="store_true",
        help="G-24: place skit_group cues sequentially for compact visual review instead of production timing",
    )
    p_patch.add_argument(
        "--skit-group-review-spacing",
        type=int,
        default=240,
        help="G-24: frame spacing for --skit-group-compact-review (default: 240)",
    )
    p_patch.add_argument(
        "--timeline-contract",
        help="timeline_route_contract.json のパス (省略時は samples/timeline_route_contract.json)",
    )
    p_patch.add_argument("-o", "--output", help="Output ymmp path (default: <input>_patched.ymmp)")
    p_patch.add_argument("--dry-run", action="store_true", help="Preview changes without writing")

    # apply-production
    p_apply = subparsers.add_parser(
        "apply-production",
        help="One-command S-6 pipeline: extract maps + patch ymmp",
    )
    p_apply.add_argument("production_ymmp", help="Production ymmp (CSV imported)")
    p_apply.add_argument("ir_json", help="Production IR JSON")
    p_apply.add_argument("--palette", help="Palette ymmp for face_map extraction")
    p_apply.add_argument("--face-map", help="Pre-built face_map.json (skip extraction)")
    p_apply.add_argument("--face-map-bundle", help="G-19: Face map bundle registry JSON (multi-body)")
    p_apply.add_argument("--bg-map", help="BG label → file path mapping (JSON)")
    p_apply.add_argument("--slot-map", help="Slot label -> x/y/zoom mapping (JSON or registry)")
    p_apply.add_argument("--overlay-map", help="Overlay label -> image asset mapping (JSON or registry)")
    p_apply.add_argument("--se-map", help="SE label -> audio asset mapping (JSON or registry)")
    p_apply.add_argument(
        "--timeline-profile",
        choices=[
            "motion_only",
            "motion_bg_anim_minimal",
            "motion_bg_anim_effects",
            "production_ai_monitoring_lane",
            "group_motion_only",
        ],
        default=None,
        help="G-17: timeline_route_contract.json のプロファイル",
    )
    p_apply.add_argument(
        "--motion-map",
        help="G-17: JSON motion ラベル → {video_effect: {...}}",
    )
    p_apply.add_argument(
        "--tachie-motion-map",
        help="Phase2: JSON motion ラベル → VideoEffects 配列",
    )
    p_apply.add_argument(
        "--transition-map",
        help="JSON: transition ラベル → VoiceItem フィールド",
    )
    p_apply.add_argument(
        "--bg-anim-map",
        help="JSON: bg_anim ラベル → {video_effect: {...}}",
    )
    p_apply.add_argument(
        "--group-motion-map",
        help="A案: group_motion ラベル → {x,y,zoom}（既存 GroupItem の幾何）",
    )
    p_apply.add_argument(
        "--skit-group-registry",
        help="G-24: skit_group canonical anchor / exact-fallback-manual_note registry JSON",
    )
    p_apply.add_argument(
        "--skit-group-template-source",
        help="G-24: repo-tracked ymmp template library for skit_group GroupItem placement",
    )
    p_apply.add_argument(
        "--skit-group-only",
        action="store_true",
        help="G-24: apply only skit_group GroupItem placement; skip face/bg/timeline patch paths",
    )
    p_apply.add_argument(
        "--skit-group-compact-review",
        action="store_true",
        help="G-24: place skit_group cues sequentially for compact visual review instead of production timing",
    )
    p_apply.add_argument(
        "--skit-group-review-spacing",
        type=int,
        default=240,
        help="G-24: frame spacing for --skit-group-compact-review (default: 240)",
    )
    p_apply.add_argument(
        "--strict-skit-group-intents",
        action="store_true",
        help="Fail when motion_target layer entries use labels outside the skit_group registry",
    )
    p_apply.add_argument(
        "--timeline-contract",
        help="timeline_route_contract.json のパス",
    )
    p_apply.add_argument("--refresh-maps", action="store_true",
                         help="Force re-extract face_map from palette even if file exists")
    p_apply.add_argument("--csv", help="CSV file for auto row_start/row_end annotation")
    p_apply.add_argument("--prompt-doc",
                         help="Prompt markdown for face contract drift check"
                              " (default: docs/S6-production-memo-prompt.md)")
    p_apply.add_argument("-o", "--output", help="Output ymmp path")
    p_apply.add_argument("--dry-run", action="store_true", help="Preview without writing")
    p_apply.add_argument("--format", choices=["text", "json"], default="text",
                         help="Output format for results (default: text)")

    # annotate-row-range
    p_annot = subparsers.add_parser(
        "annotate-row-range",
        help="Auto-annotate IR with row_start/row_end from CSV alignment",
    )
    p_annot.add_argument("ir_json", help="Production IR JSON")
    p_annot.add_argument("csv", help="YMM4 CSV file (build-csv output)")
    p_annot.add_argument("-o", "--output", help="Output IR JSON path")
    p_annot.add_argument("--force", action="store_true",
                         help="Overwrite existing row_start/row_end")
    p_annot.add_argument("--keep-existing", action="store_true",
                         help="Skip utterances with existing row_start/row_end")
    p_annot.add_argument("--dry-run", action="store_true",
                         help="Preview without writing")

    # validate-ir
    p_valir = subparsers.add_parser(
        "validate-ir",
        help="Check IR quality before apply-production (face distribution, unknown labels, etc.)",
    )
    p_valir.add_argument("ir_json", help="Production IR JSON")
    p_valir.add_argument("--face-map", help="face_map.json for unknown label check")
    p_valir.add_argument("--face-map-bundle", help="G-19: Face map bundle registry JSON (multi-body)")
    p_valir.add_argument("--palette", help="Palette ymmp (alternative to --face-map)")
    p_valir.add_argument("--slot-map", help="Slot label -> x/y/zoom mapping (JSON or registry)")
    p_valir.add_argument("--overlay-map", help="Overlay label -> image asset mapping (JSON or registry)")
    p_valir.add_argument("--se-map", help="SE label -> audio asset mapping (JSON or registry)")
    p_valir.add_argument(
        "--motion-map",
        help="G-17: motion 台帳 JSON のラベル（MOTION_MAP_UNKNOWN_LABEL 用）",
    )
    p_valir.add_argument(
        "--tachie-motion-map",
        help="Phase2: VideoEffects 配列台帳 JSON のラベル（MOTION_MAP_UNKNOWN_LABEL 用）",
    )
    p_valir.add_argument(
        "--group-motion-map",
        help="A案: group_motion 台帳 JSON のラベル（GROUP_MOTION_UNKNOWN_LABEL 用）",
    )
    p_valir.add_argument(
        "--skit-group-registry",
        help="G-24: skit_group intent vocabulary registry JSON",
    )
    p_valir.add_argument(
        "--strict-skit-group-intents",
        action="store_true",
        help="Fail when motion_target layer entries use labels outside the skit_group registry",
    )
    p_valir.add_argument("--prompt-doc",
                         help="Prompt markdown for face contract drift check"
                              " (default: docs/S6-production-memo-prompt.md)")
    p_valir.add_argument("--format", choices=["text", "json"], default="text",
                         help="text: human report to stdout; json: machine summary on stdout, meta on stderr")

    # validate-newsroom-handoff
    p_newsroom_handoff = subparsers.add_parser(
        "validate-newsroom-handoff",
        help="Validate a newsroom -> NLMYTGen portable packet boundary",
    )
    p_newsroom_handoff.add_argument(
        "packet_json",
        nargs="?",
        default="samples/_probe/newsroom_handoff/minimal_episode_packet.json",
        help="Newsroom handoff packet JSON",
    )
    p_newsroom_handoff.add_argument("--format", choices=["text", "json"], default="text")

    # prove-newsroom-g28-slot-linkage
    p_g28_linkage = subparsers.add_parser(
        "prove-newsroom-g28-slot-linkage",
        help="Build a UI-independent readback from newsroom visuals to G-28 slots",
    )
    p_g28_linkage.add_argument(
        "packet_json",
        nargs="?",
        default="samples/_probe/newsroom_handoff/minimal_episode_packet.json",
        help="Newsroom handoff packet JSON",
    )
    p_g28_linkage.add_argument("-o", "--output", help="Output readback path")
    p_g28_linkage.add_argument("--format", choices=["markdown", "json"], default="markdown")

    # plan-newsroom-transfer
    p_newsroom_transfer = subparsers.add_parser(
        "plan-newsroom-transfer",
        help="Build a non-YMM4 transfer-planning proof for a newsroom packet",
    )
    p_newsroom_transfer.add_argument(
        "packet_json",
        nargs="?",
        default="samples/_probe/newsroom_handoff/minimal_episode_packet.json",
        help="Newsroom handoff packet JSON",
    )
    p_newsroom_transfer.add_argument(
        "--slot-linkage",
        default="samples/_probe/newsroom_handoff/g28_slot_linkage_readback.json",
        help="G-28 slot-linkage readback JSON",
    )
    p_newsroom_transfer.add_argument(
        "--review-console-doc",
        default="docs/verification/NEWSROOM_REVIEW_CONSOLE_CONSUMER_V1_2026-06-20.md",
        help="Review Console consumer verification doc",
    )
    p_newsroom_transfer.add_argument("-o", "--output", help="Output readback path")
    p_newsroom_transfer.add_argument("--format", choices=["markdown", "json"], default="markdown")

    # adapt-newsroom-export-fixture
    p_newsroom_adapter = subparsers.add_parser(
        "adapt-newsroom-export-fixture",
        help="Adapt a fake newsroom export fixture into a fail-closed NLMYTGen packet",
    )
    p_newsroom_adapter.add_argument(
        "newsroom_fixture_path",
        help="Fake newsroom export fixture JSON",
    )
    p_newsroom_adapter.add_argument(
        "--out-packet",
        help="Output adapted NLMYTGen packet JSON path",
    )
    p_newsroom_adapter.add_argument(
        "--out-readback",
        help="Output adapter proof readback JSON path",
    )
    p_newsroom_adapter.add_argument("--format", choices=["text", "json"], default="text")

    # validate-background-skit-blueprint
    p_skit_blueprint = subparsers.add_parser(
        "validate-background-skit-blueprint",
        help="Validate source-backed background skit blueprint before IR/YMM4 timing",
    )
    p_skit_blueprint.add_argument("blueprint_json", help="Background skit blueprint JSON")
    p_skit_blueprint.add_argument("--script", required=True, help="Source script .txt")
    p_skit_blueprint.add_argument(
        "--ymmp",
        help="YMM4 project used for total duration readback; missing path returns blocked",
    )
    p_skit_blueprint.add_argument("--fps", type=float, default=60.0, help="YMM4 fps (default: 60)")
    p_skit_blueprint.add_argument("--format", choices=["text", "json"], default="text")

    # audit-skit-group
    p_skit_audit = subparsers.add_parser(
        "audit-skit-group",
        help="G-24: preflight audit for canonical skit_group anchor and template resolution",
    )
    p_skit_audit.add_argument("ymmp", help="Input ymmp file path")
    p_skit_audit.add_argument("ir_json", help="Production IR JSON file path")
    p_skit_audit.add_argument(
        "--skit-group-registry",
        required=True,
        help="skit_group registry JSON with canonical_groups/templates/intent_fallbacks",
    )
    p_skit_audit.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    # score-evidence (H-04)
    p_score_ev = subparsers.add_parser(
        "score-evidence",
        help="H-04: Score evidence richness from brief + category scores",
    )
    p_score_ev.add_argument("brief", help="H-01 Packaging brief (JSON or Markdown)")
    p_score_ev.add_argument("--scores", required=True,
                            help="Category scores JSON: {\"number\": 3, \"anecdote\": 1, ...}")
    p_score_ev.add_argument("--format", choices=["json", "text"], default="text")

    # score-visual-density (H-03)
    p_score_vd = subparsers.add_parser(
        "score-visual-density",
        help="H-03: Score visual density from brief + category scores",
    )
    p_score_vd.add_argument("brief", help="H-01 Packaging brief (JSON or Markdown)")
    p_score_vd.add_argument("--scores", required=True,
                            help="Category scores JSON: {\"scene_variety\": 2, ...}")
    p_score_vd.add_argument("--format", choices=["json", "text"], default="text")

    # score-thumbnail-s8 (Lane E probe)
    p_score_thumb = subparsers.add_parser(
        "score-thumbnail-s8",
        help="Lane E probe: score S-8 thumbnail quality from manual category scores",
    )
    p_score_thumb.add_argument(
        "--scores",
        required=True,
        help=(
            "Category scores JSON: "
            "{\"single_claim\": 0-3, \"specificity\": 0-3, "
            "\"title_alignment\": 0-3, \"mobile_readability\": 0-3}"
        ),
    )
    p_score_thumb.add_argument(
        "--payload",
        help="Optional metadata JSON: {\"run_id\":\"...\",\"video_slug\":\"...\",\"output_file\":\"...\"}",
    )
    p_score_thumb.add_argument(
        "--payload-file",
        help="Optional metadata JSON file path (same schema as --payload)",
    )
    p_score_thumb.add_argument("--format", choices=["json", "text"], default="text")

    # thumbnail template slot audit / patch
    p_audit_thumb_template = subparsers.add_parser(
        "audit-thumbnail-template",
        help="Audit YMM4 thumbnail template thumb.* Remark slots",
    )
    p_audit_thumb_template.add_argument("ymmp", help="Thumbnail template .ymmp path")
    p_audit_thumb_template.add_argument("--format", choices=["text", "json"], default="text")

    p_patch_thumb_template = subparsers.add_parser(
        "patch-thumbnail-template",
        help="Patch YMM4 thumbnail template thumb.* slots from JSON",
    )
    p_patch_thumb_template.add_argument("ymmp", help="Thumbnail template .ymmp path")
    p_patch_thumb_template.add_argument("--patch", required=True, help="Thumbnail patch JSON path")
    p_patch_thumb_template.add_argument("-o", "--output", help="Output .ymmp path")
    p_patch_thumb_template.add_argument("--dry-run", action="store_true", help="Preview changes without writing")
    p_patch_thumb_template.add_argument("--format", choices=["text", "json"], default="text")

    # emit-packaging-brief-template (H-01)
    p_emit_brief = subparsers.add_parser(
        "emit-packaging-brief-template",
        help="H-01: Write empty Packaging Orchestrator brief (Markdown or JSON skeleton)",
    )
    p_emit_brief.add_argument(
        "-o", "--output",
        help="Output file path (default: stdout)",
    )
    p_emit_brief.add_argument(
        "--format", choices=["markdown", "json"], default="markdown",
        help="markdown (default) or minimal JSON skeleton",
    )

    # init-episode-run (one-video production pack scaffold)
    p_episode_run = subparsers.add_parser(
        "init-episode-run",
        help="Create a one-video production pack under _tmp/episode_runs/<episode_id>",
    )
    p_episode_run.add_argument("--episode-id", required=True, help="Episode/run identifier")
    p_episode_run.add_argument(
        "--root",
        default="_tmp/episode_runs",
        help="Episode run root directory (default: _tmp/episode_runs)",
    )
    p_episode_run.add_argument(
        "--force",
        action="store_true",
        help="Overwrite starter files if they already exist",
    )
    p_episode_run.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_episode_handoff = subparsers.add_parser(
        "episode-run-handoff",
        help="Print a self-contained user handoff for one episode run pack",
    )
    p_episode_handoff.add_argument("--episode-id", required=True, help="Episode/run identifier")
    p_episode_handoff.add_argument(
        "--root",
        default="_tmp/episode_runs",
        help="Episode run root directory (default: _tmp/episode_runs)",
    )
    p_episode_handoff.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    # build-session-manifest (production handoff)
    p_session_manifest = subparsers.add_parser(
        "build-session-manifest",
        help="Build a production session manifest / operator handoff sheet",
    )
    p_session_manifest.add_argument("--video-id", required=True, help="Video/project identifier")
    p_session_manifest.add_argument("--source-script", help="Refined/source script path")
    p_session_manifest.add_argument("--csv", help="YMM4 CSV path")
    p_session_manifest.add_argument("--script-diagnostics", help="diagnose-script --format json result path")
    p_session_manifest.add_argument("--production-ymmp", help="Base production .ymmp path")
    p_session_manifest.add_argument("--ir-json", help="Production IR JSON path")
    p_session_manifest.add_argument("--face-map", help="face_map JSON path")
    p_session_manifest.add_argument("--bg-map", help="bg_map JSON path")
    p_session_manifest.add_argument("--overlay-map", help="overlay_map JSON path, if used")
    p_session_manifest.add_argument("--se-map", help="se_map JSON path, if used")
    p_session_manifest.add_argument("--motion-map", help="motion_map JSON path, if used")
    p_session_manifest.add_argument("--bg-anim-map", help="bg_anim_map JSON path, if used")
    p_session_manifest.add_argument("--skit-group-registry", help="skit_group registry JSON path")
    p_session_manifest.add_argument("--skit-group-template-source", help="skit_group template source .ymmp path")
    p_session_manifest.add_argument("--validate-result", help="validate-ir --format json result path")
    p_session_manifest.add_argument("--apply-result", help="apply-production --format json result path")
    p_session_manifest.add_argument("--patched-ymmp", help="Patched production .ymmp path")
    p_session_manifest.add_argument("--ymm4-acceptance", help="YMM4 acceptance note path")
    p_session_manifest.add_argument("--gaps", help="Episode gaps note path")
    p_session_manifest.add_argument("--thumbnail-design", help="thumbnail_design sibling artifact path")
    p_session_manifest.add_argument("--thumbnail-output", help="Exported thumbnail image path, if available")
    p_session_manifest.add_argument(
        "--format",
        choices=["markdown", "json"],
        default="markdown",
        help="Output format (default: markdown)",
    )
    p_session_manifest.add_argument("-o", "--output", help="Output path (default: stdout)")

    p_dashboard_ingest = subparsers.add_parser(
        "build-dashboard-readiness-ingest",
        help="Build a read-only dashboard readiness ingest from an offline episode package",
    )
    p_dashboard_ingest.add_argument("--package", required=True, help="Episode package directory")
    p_dashboard_ingest.add_argument("--output", help="Output directory (default: <package>/dashboard_readiness_ingest)")
    p_dashboard_ingest.add_argument(
        "--artifact-id",
        default="content_spine_002_dashboard_readiness_ingest_v1",
        help="Dashboard ingest artifact id",
    )
    p_dashboard_ingest.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_gui_dashboard_panel = subparsers.add_parser(
        "build-gui-dashboard-panel",
        help="Build a read-only static GUI panel from dashboard readiness ingest data",
    )
    p_gui_dashboard_panel.add_argument("--package", required=True, help="Episode package directory")
    p_gui_dashboard_panel.add_argument("--ingest-dir", help="Input dashboard readiness ingest directory")
    p_gui_dashboard_panel.add_argument("--output", help="Output directory (default: <package>/gui_dashboard_panel)")
    p_gui_dashboard_panel.add_argument(
        "--artifact-id",
        default="content_spine_002_gui_dashboard_panel_v1",
        help="GUI dashboard panel artifact id",
    )
    p_gui_dashboard_panel.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_yymm4_import_preview = subparsers.add_parser(
        "build-yymm4-import-preview-pack",
        help="Build a local/offline YMM4 import preview pack without launching YMM4",
    )
    p_yymm4_import_preview.add_argument("--package", required=True, help="Episode package directory")
    p_yymm4_import_preview.add_argument("--output", help="Output directory (default: <package>/ymm4_import_preview_pack)")
    p_yymm4_import_preview.add_argument(
        "--artifact-id",
        default="episode_002_yymm4_import_preview_pack_v1",
        help="YMM4 import preview pack artifact id",
    )
    p_yymm4_import_preview.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_thumbnail_visual_proof = subparsers.add_parser(
        "build-thumbnail-visual-proof-pack",
        help="Build a local/static thumbnail visual proof pack without external media or publication gates",
    )
    p_thumbnail_visual_proof.add_argument("--package", required=True, help="Episode package directory")
    p_thumbnail_visual_proof.add_argument(
        "--output",
        help="Output directory (default: <package>/thumbnail_visual_proof_pack)",
    )
    p_thumbnail_visual_proof.add_argument(
        "--artifact-id",
        default="episode_002_thumbnail_visual_proof_v1",
        help="Thumbnail visual proof pack artifact id",
    )
    p_thumbnail_visual_proof.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_surface_alignment = subparsers.add_parser(
        "build-surface-alignment-pack",
        help="Build a local/offline cross-surface alignment pack for GUI, import preview, and thumbnail proof",
    )
    p_surface_alignment.add_argument("--package", required=True, help="Episode package directory")
    p_surface_alignment.add_argument(
        "--output",
        help="Output directory (default: <package>/surface_alignment_pack)",
    )
    p_surface_alignment.add_argument(
        "--artifact-id",
        default="episode_002_surface_alignment_across_gui_import_thumbnail_v1",
        help="Surface alignment artifact id",
    )
    p_surface_alignment.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_surface_reviewer_packet = subparsers.add_parser(
        "build-surface-reviewer-packet",
        help="Build a repaired local reviewer packet from the surface alignment pack",
    )
    p_surface_reviewer_packet.add_argument("--package", required=True, help="Episode package directory")
    p_surface_reviewer_packet.add_argument(
        "--alignment-dir",
        help="Input surface alignment pack directory (default: <package>/surface_alignment_pack)",
    )
    p_surface_reviewer_packet.add_argument(
        "--output",
        help="Output directory (default: <package>/surface_alignment_review_packet)",
    )
    p_surface_reviewer_packet.add_argument(
        "--artifact-id",
        default="episode_002_surface_alignment_repair_and_reviewer_packet_v1",
        help="Surface alignment reviewer packet artifact id",
    )
    p_surface_reviewer_packet.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_focused_review_brief = subparsers.add_parser(
        "build-focused-review-brief",
        help="Build a focused dark-mode review brief from the surface reviewer packet",
    )
    p_focused_review_brief.add_argument("--package", required=True, help="Episode package directory")
    p_focused_review_brief.add_argument(
        "--reviewer-packet-dir",
        help="Input surface alignment review packet directory (default: <package>/surface_alignment_review_packet)",
    )
    p_focused_review_brief.add_argument(
        "--output",
        help="Output directory (default: <package>/focused_review_brief)",
    )
    p_focused_review_brief.add_argument(
        "--artifact-id",
        default="episode_002_focused_review_brief_dark_surface_v1",
        help="Focused review brief artifact id",
    )
    p_focused_review_brief.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_review_cockpit_compact = subparsers.add_parser(
        "build-review-cockpit-compact",
        help="Build a compact dark review cockpit from the focused brief and reviewer packet",
    )
    p_review_cockpit_compact.add_argument("--package", required=True, help="Episode package directory")
    p_review_cockpit_compact.add_argument(
        "--focused-brief-dir",
        help="Input focused review brief directory (default: <package>/focused_review_brief)",
    )
    p_review_cockpit_compact.add_argument(
        "--reviewer-packet-dir",
        help="Input surface alignment review packet directory (default: <package>/surface_alignment_review_packet)",
    )
    p_review_cockpit_compact.add_argument(
        "--output",
        help="Output directory (default: <package>/review_cockpit_compact)",
    )
    p_review_cockpit_compact.add_argument(
        "--artifact-id",
        default="episode_002_review_cockpit_compact_v1",
        help="Compact review cockpit artifact id",
    )
    p_review_cockpit_compact.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_review_layout_research = subparsers.add_parser(
        "build-review-layout-research",
        help="Build the episode 002 layout research and wireframe benchmark packet",
    )
    p_review_layout_research.add_argument("--package", required=True, help="Episode package directory")
    p_review_layout_research.add_argument(
        "--cockpit-dir",
        help="Input compact review cockpit directory (default: <package>/review_cockpit_compact)",
    )
    p_review_layout_research.add_argument(
        "--focused-brief-dir",
        help="Input focused review brief directory (default: <package>/focused_review_brief)",
    )
    p_review_layout_research.add_argument(
        "--reviewer-packet-dir",
        help="Input surface alignment review packet directory (default: <package>/surface_alignment_review_packet)",
    )
    p_review_layout_research.add_argument(
        "--output",
        help="Output directory (default: <package>/review_layout_research)",
    )
    p_review_layout_research.add_argument(
        "--artifact-id",
        default="episode_002_review_layout_research_and_pattern_benchmark_v1",
        help="Layout research artifact id",
    )
    p_review_layout_research.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_guided_decision_flow = subparsers.add_parser(
        "build-guided-decision-flow-prototype",
        help="Build the episode 002 guided start-to-decision flow prototype",
    )
    p_guided_decision_flow.add_argument("--package", required=True, help="Episode package directory")
    p_guided_decision_flow.add_argument(
        "--layout-research-dir",
        help="Input layout research directory (default: <package>/review_layout_research)",
    )
    p_guided_decision_flow.add_argument(
        "--cockpit-dir",
        help="Input compact review cockpit directory (default: <package>/review_cockpit_compact)",
    )
    p_guided_decision_flow.add_argument(
        "--reviewer-packet-dir",
        help="Input surface alignment review packet directory (default: <package>/surface_alignment_review_packet)",
    )
    p_guided_decision_flow.add_argument(
        "--output",
        help="Output directory (default: <package>/guided_decision_flow_prototype)",
    )
    p_guided_decision_flow.add_argument(
        "--artifact-id",
        default="episode_002_guided_decision_flow_prototype_v1",
        help="Guided decision flow prototype artifact id",
    )
    p_guided_decision_flow.add_argument(
        "--explicit-yymm4-observation",
        action="store_true",
        help="Select YMM4 import observation as the current explicit human choice without launching YMM4",
    )
    p_guided_decision_flow.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_review_layout_second_pass = subparsers.add_parser(
        "build-review-layout-second-pass",
        help="Build the episode 002 second-pass layout benchmark focused on split-view alternatives",
    )
    p_review_layout_second_pass.add_argument("--package", required=True, help="Episode package directory")
    p_review_layout_second_pass.add_argument(
        "--guided-flow-dir",
        help="Input guided decision flow directory (default: <package>/guided_decision_flow_prototype)",
    )
    p_review_layout_second_pass.add_argument(
        "--layout-research-dir",
        help="Input first-pass layout research directory (default: <package>/review_layout_research)",
    )
    p_review_layout_second_pass.add_argument(
        "--cockpit-dir",
        help="Input compact review cockpit directory (default: <package>/review_cockpit_compact)",
    )
    p_review_layout_second_pass.add_argument(
        "--reviewer-packet-dir",
        help="Input surface alignment review packet directory (default: <package>/surface_alignment_review_packet)",
    )
    p_review_layout_second_pass.add_argument(
        "--output",
        help="Output directory (default: <package>/review_layout_second_pass)",
    )
    p_review_layout_second_pass.add_argument(
        "--artifact-id",
        default="episode_002_layout_second_pass_split_view_benchmark_v1",
        help="Second-pass layout benchmark artifact id",
    )
    p_review_layout_second_pass.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_split_view_decision_evidence = subparsers.add_parser(
        "build-split-view-decision-evidence-prototype",
        help="Build the episode 002 split-view decision/evidence prototype",
    )
    p_split_view_decision_evidence.add_argument("--package", required=True, help="Episode package directory")
    p_split_view_decision_evidence.add_argument(
        "--second-pass-dir",
        help="Input second-pass layout benchmark directory (default: <package>/review_layout_second_pass)",
    )
    p_split_view_decision_evidence.add_argument(
        "--guided-flow-dir",
        help="Input guided decision flow directory (default: <package>/guided_decision_flow_prototype)",
    )
    p_split_view_decision_evidence.add_argument(
        "--cockpit-dir",
        help="Input compact review cockpit directory (default: <package>/review_cockpit_compact)",
    )
    p_split_view_decision_evidence.add_argument(
        "--reviewer-packet-dir",
        help="Input surface alignment review packet directory (default: <package>/surface_alignment_review_packet)",
    )
    p_split_view_decision_evidence.add_argument(
        "--output",
        help="Output directory (default: <package>/split_view_decision_evidence_prototype)",
    )
    p_split_view_decision_evidence.add_argument(
        "--artifact-id",
        default="episode_002_split_view_decision_evidence_prototype_v1",
        help="Split-view decision/evidence prototype artifact id",
    )
    p_split_view_decision_evidence.add_argument(
        "--explicit-yymm4-observation",
        action="store_true",
        help="Select YMM4 import observation as the current explicit human choice without launching YMM4",
    )
    p_split_view_decision_evidence.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_review_console_redesign = subparsers.add_parser(
        "build-review-console-redesign-prototype",
        help="Build the episode 002 review judgment console redesign prototype",
    )
    p_review_console_redesign.add_argument("--package", required=True, help="Episode package directory")
    p_review_console_redesign.add_argument(
        "--current-split-view-dir",
        help="Input current split-view prototype directory (default: <package>/split_view_decision_evidence_prototype)",
    )
    p_review_console_redesign.add_argument(
        "--second-pass-dir",
        help="Input second-pass layout benchmark directory (default: <package>/review_layout_second_pass)",
    )
    p_review_console_redesign.add_argument(
        "--guided-flow-dir",
        help="Input guided decision flow directory (default: <package>/guided_decision_flow_prototype)",
    )
    p_review_console_redesign.add_argument(
        "--cockpit-dir",
        help="Input compact review cockpit directory (default: <package>/review_cockpit_compact)",
    )
    p_review_console_redesign.add_argument(
        "--reviewer-packet-dir",
        help="Input surface alignment review packet directory (default: <package>/surface_alignment_review_packet)",
    )
    p_review_console_redesign.add_argument(
        "--output",
        help="Output directory (default: <package>/review_console_redesign_prototype)",
    )
    p_review_console_redesign.add_argument(
        "--artifact-id",
        default="episode_002_review_console_redesign_prototype_v1",
        help="Review console redesign prototype artifact id",
    )
    p_review_console_redesign.add_argument(
        "--explicit-yymm4-observation",
        action="store_true",
        help="Select YMM4 import observation as the current explicit human choice without launching YMM4",
    )
    p_review_console_redesign.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_primary_artifact_review_console = subparsers.add_parser(
        "build-primary-artifact-review-console",
        help="Build the episode 002 primary-artifact review console",
    )
    p_primary_artifact_review_console.add_argument("--package", required=True, help="Episode package directory")
    p_primary_artifact_review_console.add_argument(
        "--current-console-dir",
        help="Input current review console directory (default: <package>/review_console_redesign_prototype)",
    )
    p_primary_artifact_review_console.add_argument(
        "--second-pass-dir",
        help="Input second-pass layout benchmark directory (default: <package>/review_layout_second_pass)",
    )
    p_primary_artifact_review_console.add_argument(
        "--guided-flow-dir",
        help="Input guided decision flow directory (default: <package>/guided_decision_flow_prototype)",
    )
    p_primary_artifact_review_console.add_argument(
        "--cockpit-dir",
        help="Input compact review cockpit directory (default: <package>/review_cockpit_compact)",
    )
    p_primary_artifact_review_console.add_argument(
        "--reviewer-packet-dir",
        help="Input surface alignment review packet directory (default: <package>/surface_alignment_review_packet)",
    )
    p_primary_artifact_review_console.add_argument(
        "--output",
        help="Output directory (default: <package>/primary_artifact_review_console)",
    )
    p_primary_artifact_review_console.add_argument(
        "--artifact-id",
        default="episode_002_primary_artifact_review_console_v1",
        help="Primary artifact review console artifact id",
    )
    p_primary_artifact_review_console.add_argument(
        "--explicit-yymm4-observation",
        action="store_true",
        help="Select YMM4 import observation as the current explicit human choice without launching YMM4",
    )
    p_primary_artifact_review_console.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_japanese_graphic_review_console = subparsers.add_parser(
        "build-japanese-graphic-review-console",
        help="Build the episode 002 Japanese graphical review console",
    )
    p_japanese_graphic_review_console.add_argument("--package", required=True, help="Episode package directory")
    p_japanese_graphic_review_console.add_argument(
        "--current-console-dir",
        help="Input current primary artifact console directory (default: <package>/primary_artifact_review_console)",
    )
    p_japanese_graphic_review_console.add_argument(
        "--second-pass-dir",
        help="Input second-pass layout benchmark directory (default: <package>/review_layout_second_pass)",
    )
    p_japanese_graphic_review_console.add_argument(
        "--guided-flow-dir",
        help="Input guided decision flow directory (default: <package>/guided_decision_flow_prototype)",
    )
    p_japanese_graphic_review_console.add_argument(
        "--cockpit-dir",
        help="Input compact review cockpit directory (default: <package>/review_cockpit_compact)",
    )
    p_japanese_graphic_review_console.add_argument(
        "--reviewer-packet-dir",
        help="Input surface alignment review packet directory (default: <package>/surface_alignment_review_packet)",
    )
    p_japanese_graphic_review_console.add_argument(
        "--lane-map-path",
        help="Project lane map path (default: docs/PROJECT_LANES.md)",
    )
    p_japanese_graphic_review_console.add_argument(
        "--output",
        help="Output directory (default: <package>/japanese_graphic_review_console)",
    )
    p_japanese_graphic_review_console.add_argument(
        "--artifact-id",
        default="episode_002_japanese_graphic_review_console_v1",
        help="Japanese graphical review console artifact id",
    )
    p_japanese_graphic_review_console.add_argument(
        "--explicit-yymm4-observation",
        action="store_true",
        help="Select YMM4 import observation as the current explicit human choice without launching YMM4",
    )
    p_japanese_graphic_review_console.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_output_video_layer_proof = subparsers.add_parser(
        "build-output-video-layer-proof",
        help="Build the episode 002 output/video layer proof package",
    )
    p_output_video_layer_proof.add_argument("--package", required=True, help="Episode package directory")
    p_output_video_layer_proof.add_argument(
        "--output",
        help="Output directory (default: <package>/output_video_layer_proof)",
    )
    p_output_video_layer_proof.add_argument(
        "--artifact-id",
        default="episode_002_output_video_layer_proof_v1",
        help="Output/video layer proof artifact id",
    )
    p_output_video_layer_proof.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_output_template_readiness_pack = subparsers.add_parser(
        "build-output-template-readiness-pack",
        help="Build the episode 002 output template readiness package",
    )
    p_output_template_readiness_pack.add_argument("--package", required=True, help="Episode package directory")
    p_output_template_readiness_pack.add_argument(
        "--output",
        help="Output directory (default: <package>/output_template_readiness_pack)",
    )
    p_output_template_readiness_pack.add_argument(
        "--artifact-id",
        default="episode_002_output_template_readiness_pack_v1",
        help="Output template readiness artifact id",
    )
    p_output_template_readiness_pack.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_real_input_intake_readiness_pack = subparsers.add_parser(
        "build-real-input-intake-readiness-pack",
        help="Build the episode 002 real input intake readiness package",
    )
    p_real_input_intake_readiness_pack.add_argument("--package", required=True, help="Episode package directory")
    p_real_input_intake_readiness_pack.add_argument(
        "--output",
        help="Output directory (default: <package>/real_input_intake_readiness)",
    )
    p_real_input_intake_readiness_pack.add_argument(
        "--artifact-id",
        default="episode_002_real_input_intake_readiness_pack_v1",
        help="Real input intake readiness artifact id",
    )
    p_real_input_intake_readiness_pack.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_real_input_replacement_readiness_pack = subparsers.add_parser(
        "build-real-input-replacement-readiness-pack",
        help="Build the episode 002 real input replacement readiness package",
    )
    p_real_input_replacement_readiness_pack.add_argument("--package", required=True, help="Episode package directory")
    p_real_input_replacement_readiness_pack.add_argument(
        "--output",
        help="Output directory (default: <package>/real_input_replacement_readiness_pack)",
    )
    p_real_input_replacement_readiness_pack.add_argument(
        "--artifact-id",
        default="episode_002_verified_real_input_replacement_readiness_pack_v1",
        help="Real input replacement readiness artifact id",
    )
    p_real_input_replacement_readiness_pack.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_editing_operations_readiness_pack = subparsers.add_parser(
        "build-editing-operations-readiness-pack",
        help="Build the episode 002 editing operations readiness package",
    )
    p_editing_operations_readiness_pack.add_argument("--package", required=True, help="Episode package directory")
    p_editing_operations_readiness_pack.add_argument(
        "--output",
        help="Output directory (default: <package>/editing_operations_readiness_pack)",
    )
    p_editing_operations_readiness_pack.add_argument(
        "--artifact-id",
        default="episode_002_editing_operations_readiness_pack_v1",
        help="Editing operations readiness artifact id",
    )
    p_editing_operations_readiness_pack.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_local_edit_slice_execution_pack = subparsers.add_parser(
        "build-local-edit-slice-execution-pack",
        help="Build the episode 002 local edit-slice execution package",
    )
    p_local_edit_slice_execution_pack.add_argument("--package", required=True, help="Episode package directory")
    p_local_edit_slice_execution_pack.add_argument(
        "--output",
        help="Output directory (default: <package>/local_edit_slice_execution_pack)",
    )
    p_local_edit_slice_execution_pack.add_argument(
        "--artifact-id",
        default="episode_002_local_edit_slice_execution_pack_v1",
        help="Local edit-slice execution artifact id",
    )
    p_local_edit_slice_execution_pack.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_ymm4_import_ready_pack = subparsers.add_parser(
        "build-ymm4-import-ready-pack",
        help="Build the episode 002 YMM4 import-ready edit package",
    )
    p_ymm4_import_ready_pack.add_argument("--package", required=True, help="Episode package directory")
    p_ymm4_import_ready_pack.add_argument(
        "--output",
        help="Output directory (default: <package>/ymm4_import_ready_pack)",
    )
    p_ymm4_import_ready_pack.add_argument(
        "--artifact-id",
        default="nlm-e002-ymm4-import-ready-edit-package-v1-001",
        help="YMM4 import-ready package artifact id",
    )
    p_ymm4_import_ready_pack.add_argument(
        "--ymm4-character-profile",
        required=True,
        help="Explicit repo-tracked canonical-speaker to installed-YMM4-character profile",
    )
    p_ymm4_import_ready_pack.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_ymm4_observation_readback_pack = subparsers.add_parser(
        "build-ymm4-observation-readback-pack",
        help="Build the episode 002 YMM4 observation readback package",
    )
    p_ymm4_observation_readback_pack.add_argument("--package", required=True, help="Episode package directory")
    p_ymm4_observation_readback_pack.add_argument(
        "--output",
        help="Output directory (default: <package>/ymm4_observation_readback_pack)",
    )
    p_ymm4_observation_readback_pack.add_argument(
        "--artifact-id",
        default="episode_002_ymm4_observation_readback_pack_v1",
        help="YMM4 observation readback artifact id",
    )
    p_ymm4_observation_readback_pack.add_argument(
        "--observation-receipt",
        help="Optional tracked actual-GUI observation receipt JSON",
    )
    p_ymm4_observation_readback_pack.add_argument(
        "--observation-blocker",
        help="Optional tracked GUI blocker receipt JSON (mutually exclusive with --observation-receipt)",
    )
    p_ymm4_observation_readback_pack.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_ymm4_diagnostic_placeholder_proof = subparsers.add_parser(
        "build-ymm4-diagnostic-placeholder-proof",
        help="Build the Episode 002 diagnostic-only YMM4 placeholder proof",
    )
    p_ymm4_diagnostic_placeholder_proof.add_argument(
        "--package", required=True, help="Episode package directory"
    )
    p_ymm4_diagnostic_placeholder_proof.add_argument(
        "--source-ymmp",
        required=True,
        help="Local YMM4 project saved from the passed derived-CSV import",
    )
    p_ymm4_diagnostic_placeholder_proof.add_argument(
        "--csv-gate-receipt",
        required=True,
        help="Passed YMM4 CSV-gate GUI receipt v2",
    )
    p_ymm4_diagnostic_placeholder_proof.add_argument(
        "--output",
        help="Output directory (default: <package>/ymm4_diagnostic_placeholder_proof)",
    )
    p_ymm4_diagnostic_placeholder_proof.add_argument(
        "--artifact-id",
        default="episode_002_ymm4_diagnostic_placeholder_proof_v1",
        help="Diagnostic proof artifact id",
    )
    p_ymm4_diagnostic_placeholder_proof.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    p_verified_local_evidence_pilot = subparsers.add_parser(
        "build-verified-local-evidence-pilot",
        help="Build the Episode 002 verified-local-evidence headless pilot",
    )
    p_verified_local_evidence_pilot.add_argument(
        "--package", required=True, help="Episode package directory"
    )
    p_verified_local_evidence_pilot.add_argument(
        "--output",
        help="Output directory (default: <package>/verified_local_evidence_input_pilot)",
    )
    p_verified_local_evidence_pilot.add_argument(
        "--format", choices=["text", "json"], default="text"
    )

    p_validate_verified_local_evidence = subparsers.add_parser(
        "validate-verified-local-evidence-pilot",
        help="Validate the tracked Episode 002 verified-local-evidence pilot",
    )
    p_validate_verified_local_evidence.add_argument(
        "--pilot", required=True, help="Pilot directory"
    )
    p_validate_verified_local_evidence.add_argument(
        "--package", help="Optional Episode package directory"
    )
    p_validate_verified_local_evidence.add_argument(
        "--format", choices=["text", "json"], default="text"
    )
    p_validate_verified_local_evidence.add_argument(
        "--result-json",
        help="Write the complete command result as an explicit UTF-8 JSON file",
    )

    p_generate_verified_local_evidence = subparsers.add_parser(
        "generate-verified-local-evidence-project",
        help="Generate the ignored internal-review YMM4 project from an operator import base",
    )
    p_generate_verified_local_evidence.add_argument(
        "--pilot", required=True, help="Pilot directory"
    )
    p_generate_verified_local_evidence.add_argument(
        "--source-ymmp", required=True, help="Operator-saved clean import base"
    )
    p_generate_verified_local_evidence.add_argument(
        "--output-ymmp", help="Ignored local project target"
    )
    p_generate_verified_local_evidence.add_argument(
        "--format", choices=["text", "json"], default="text"
    )
    p_generate_verified_local_evidence.add_argument(
        "--result-json",
        help="Write the complete command result as an explicit UTF-8 JSON file",
    )

    p_collect_verified_local_evidence = subparsers.add_parser(
        "collect-verified-local-evidence-operator-result",
        help="Collect ignored local project/render evidence after the manual operator batch",
    )
    p_collect_verified_local_evidence.add_argument(
        "--pilot", required=True, help="Pilot directory"
    )
    p_collect_verified_local_evidence.add_argument(
        "--project", help="Generated ignored local project"
    )
    p_collect_verified_local_evidence.add_argument(
        "--render", help="Rendered MP4"
    )
    p_collect_verified_local_evidence.add_argument(
        "--output", help="operator_result.json output"
    )
    p_collect_verified_local_evidence.add_argument(
        "--not-before-utc",
        required=True,
        help="UTC timestamp captured before this one-shot batch started",
    )
    p_collect_verified_local_evidence.add_argument(
        "--operator-confirmed-clean",
        action="store_true",
        help="Operator confirmed no mapping, character, or parse error before collection",
    )
    p_collect_verified_local_evidence.add_argument(
        "--yymm4-product-version", required=True, help="Sanitized local YMM4 product version"
    )
    p_collect_verified_local_evidence.add_argument(
        "--profile-observation-version",
        required=True,
        help="YMM4 version recorded by the explicit character profile",
    )
    p_collect_verified_local_evidence.add_argument(
        "--operator-output-setting-note",
        default="",
        help="Optional operator-observed output-setting note; not a machine codec claim",
    )
    p_collect_verified_local_evidence.add_argument(
        "--preserve-existing-success",
        action="store_true",
        help="Revalidate but preserve an existing hash-consistent success result byte-for-byte",
    )
    p_collect_verified_local_evidence.add_argument(
        "--format", choices=["text", "json"], default="text"
    )

    p_build_yukkuri_benchmark_pack = subparsers.add_parser(
        "build-yukkuri-benchmark-pack",
        help="Build a static, silent six-channel reverse-engineering benchmark pack",
    )
    p_build_yukkuri_benchmark_pack.add_argument(
        "--registry",
        default="production_pilots/yukkuri_benchmark_six_v1/benchmark_registry.json",
        help="Six-channel benchmark registry",
    )
    p_build_yukkuri_benchmark_pack.add_argument(
        "--output",
        default="production_pilots/yukkuri_benchmark_six_v1/reproduction_pack",
        help="Static reproduction-pack output directory",
    )
    p_build_yukkuri_benchmark_pack.add_argument(
        "--artifact-id", help="Optional manifest artifact id override"
    )
    p_build_yukkuri_benchmark_pack.add_argument(
        "--format", choices=["text", "json"], default="text"
    )

    p_analyze_notebooklm_audio = subparsers.add_parser(
        "analyze-notebooklm-audio-transcript",
        help="Salvage an immutable unlabeled NotebookLM Audio Overview transcript",
    )
    p_analyze_notebooklm_audio.add_argument(
        "--raw", required=True, help="Immutable local raw transcript"
    )
    p_analyze_notebooklm_audio.add_argument(
        "--capture-manifest", required=True, help="Local capture manifest v2"
    )
    p_analyze_notebooklm_audio.add_argument(
        "--output", required=True, help="Tracked sanitized package directory"
    )
    p_analyze_notebooklm_audio.add_argument(
        "--local-output", help="Ignored full-text output directory"
    )
    p_analyze_notebooklm_audio.add_argument(
        "--raw-label", help="Sanitized repo-relative raw path for receipts"
    )
    p_analyze_notebooklm_audio.add_argument(
        "--format", choices=["text", "json"], default="text"
    )

    # diagnose-script (B-18)
    p_diag_script = subparsers.add_parser(
        "diagnose-script",
        help="B-18: Mechanical script quality diagnostics before yukkuri refinement",
    )
    p_diag_script.add_argument("input", help="Input file path (.txt or .csv)")
    _add_speaker_map_args(p_diag_script)
    _add_unlabeled_arg(p_diag_script)
    p_diag_script.add_argument(
        "--expected-explainer",
        default="まりさ",
        help="Expected mapped name for explainer/host-like role (default: まりさ)",
    )
    p_diag_script.add_argument(
        "--expected-listener",
        default="れいむ",
        help="Expected mapped name for listener/guest-like role (default: れいむ)",
    )
    p_diag_script.add_argument(
        "--long-run-threshold",
        type=int,
        default=6,
        metavar="N",
        help="Warn when same speaker has N+ consecutive utterances (default: 6)",
    )
    p_diag_script.add_argument(
        "--listener-avg-ratio",
        type=float,
        default=1.25,
        metavar="R",
        help="guest avg / host avg >= R triggers LISTENER_LONG_AVG_DOMINANCE (default: 1.25)",
    )
    p_diag_script.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        dest="diag_format",
        help="Output format (default: text)",
    )
    p_diag_script.add_argument(
        "--strict",
        action="store_true",
        help="Exit 1 if any ERROR diagnostic (e.g. unmapped speaker with incomplete map)",
    )

    p_doctor_runtime = subparsers.add_parser(
        "doctor-runtime",
        help="Read-only runtime and private-artifact consumer readiness doctor",
    )
    p_doctor_runtime.add_argument(
        "--profile",
        choices=["code", "review", "render", "regenerate", "all"],
        default="all",
        help="Readiness profile to report (default: all)",
    )
    p_doctor_runtime.add_argument(
        "--require-profile",
        choices=["code", "review", "render", "regenerate"],
        default=None,
        help="Return nonzero when this profile is unavailable",
    )
    p_doctor_runtime.add_argument(
        "--artifact-root",
        type=Path,
        default=None,
        help="Validate a staged private-artifact root without copying it",
    )
    p_doctor_runtime.add_argument(
        "--deep",
        action="store_true",
        help="Run the existing hidden/silent Electron compatibility smoke",
    )
    p_doctor_runtime.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        dest="doctor_format",
        help="Output format (default: text)",
    )

    args = parser.parse_args(argv)

    try:
        if args.command == "build-episode-video":
            return _cmd_build_episode_video(args)
        elif args.command == "validate-factory-package":
            return _cmd_validate_factory_package(args)
        elif args.command == "evaluate-factory-queue":
            return _cmd_evaluate_factory_queue(args)
        elif args.command == "execute-factory-queue":
            return _cmd_execute_factory_queue(args)
        elif args.command == "build-portable-review-bundle":
            return _cmd_build_portable_review_bundle(args)
        elif args.command == "validate-portable-review-bundle":
            return _cmd_validate_portable_review_bundle(args)
        elif args.command == "ingest-portable-review-bundle":
            return _cmd_ingest_portable_review_bundle(args)
        elif args.command == "advance-factory-package":
            return _cmd_advance_factory_package(args)
        elif args.command == "build-csv":
            return _cmd_build_csv(args)
        elif args.command == "validate":
            return _cmd_validate(args)
        elif args.command == "build-cue-packet":
            return _cmd_build_cue_packet(args)
        elif args.command == "build-diagram-packet":
            return _cmd_build_diagram_packet(args)
        elif args.command == "inspect":
            return _cmd_inspect(args)
        elif args.command == "generate-map":
            return _cmd_generate_map(args)
        elif args.command == "fetch-topics":
            return _cmd_fetch_topics(args)
        elif args.command == "list-feed-sources":
            return _cmd_list_feed_sources(args)
        elif args.command == "rss-smoke":
            return _cmd_rss_smoke(args)
        elif args.command == "extract-template":
            return _cmd_extract_template(args)
        elif args.command == "measure-timeline-routes":
            return _cmd_measure_timeline_routes(args)
        elif args.command == "probe-ymmp-variations":
            return _cmd_probe_ymmp_variations(args)
        elif args.command == "build-motion-recipes":
            return _cmd_build_motion_recipes(args)
        elif args.command == "patch-ymmp":
            return _cmd_patch_ymmp(args)
        elif args.command == "apply-production":
            return _cmd_apply_production(args)
        elif args.command == "annotate-row-range":
            return _cmd_annotate_row_range(args)
        elif args.command == "validate-ir":
            return _cmd_validate_ir(args)
        elif args.command == "validate-newsroom-handoff":
            return _cmd_validate_newsroom_handoff(args)
        elif args.command == "prove-newsroom-g28-slot-linkage":
            return _cmd_prove_newsroom_g28_slot_linkage(args)
        elif args.command == "plan-newsroom-transfer":
            return _cmd_plan_newsroom_transfer(args)
        elif args.command == "adapt-newsroom-export-fixture":
            return _cmd_adapt_newsroom_export_fixture(args)
        elif args.command == "validate-background-skit-blueprint":
            return _cmd_validate_background_skit_blueprint(args)
        elif args.command == "audit-skit-group":
            return _cmd_audit_skit_group(args)
        elif args.command == "score-evidence":
            return _cmd_score_evidence(args)
        elif args.command == "score-visual-density":
            return _cmd_score_visual_density(args)
        elif args.command == "score-thumbnail-s8":
            return _cmd_score_thumbnail_s8(args)
        elif args.command == "audit-thumbnail-template":
            return _cmd_audit_thumbnail_template(args)
        elif args.command == "patch-thumbnail-template":
            return _cmd_patch_thumbnail_template(args)
        elif args.command == "emit-packaging-brief-template":
            return _cmd_emit_packaging_brief_template(args)
        elif args.command == "init-episode-run":
            return _cmd_init_episode_run(args)
        elif args.command == "episode-run-handoff":
            return _cmd_episode_run_handoff(args)
        elif args.command == "build-session-manifest":
            return _cmd_build_session_manifest(args)
        elif args.command == "build-dashboard-readiness-ingest":
            return _cmd_build_dashboard_readiness_ingest(args)
        elif args.command == "build-gui-dashboard-panel":
            return _cmd_build_gui_dashboard_panel(args)
        elif args.command == "build-yymm4-import-preview-pack":
            return _cmd_build_yymm4_import_preview_pack(args)
        elif args.command == "build-thumbnail-visual-proof-pack":
            return _cmd_build_thumbnail_visual_proof_pack(args)
        elif args.command == "build-surface-alignment-pack":
            return _cmd_build_surface_alignment_pack(args)
        elif args.command == "build-surface-reviewer-packet":
            return _cmd_build_surface_reviewer_packet(args)
        elif args.command == "build-focused-review-brief":
            return _cmd_build_focused_review_brief(args)
        elif args.command == "build-review-cockpit-compact":
            return _cmd_build_review_cockpit_compact(args)
        elif args.command == "build-review-layout-research":
            return _cmd_build_review_layout_research(args)
        elif args.command == "build-guided-decision-flow-prototype":
            return _cmd_build_guided_decision_flow_prototype(args)
        elif args.command == "build-review-layout-second-pass":
            return _cmd_build_review_layout_second_pass(args)
        elif args.command == "build-split-view-decision-evidence-prototype":
            return _cmd_build_split_view_decision_evidence_prototype(args)
        elif args.command == "build-review-console-redesign-prototype":
            return _cmd_build_review_console_redesign_prototype(args)
        elif args.command == "build-primary-artifact-review-console":
            return _cmd_build_primary_artifact_review_console(args)
        elif args.command == "build-japanese-graphic-review-console":
            return _cmd_build_japanese_graphic_review_console(args)
        elif args.command == "build-output-video-layer-proof":
            return _cmd_build_output_video_layer_proof(args)
        elif args.command == "build-output-template-readiness-pack":
            return _cmd_build_output_template_readiness_pack(args)
        elif args.command == "build-real-input-intake-readiness-pack":
            return _cmd_build_real_input_intake_readiness_pack(args)
        elif args.command == "build-real-input-replacement-readiness-pack":
            return _cmd_build_real_input_replacement_readiness_pack(args)
        elif args.command == "build-editing-operations-readiness-pack":
            return _cmd_build_editing_operations_readiness_pack(args)
        elif args.command == "build-local-edit-slice-execution-pack":
            return _cmd_build_local_edit_slice_execution_pack(args)
        elif args.command == "build-ymm4-import-ready-pack":
            return _cmd_build_ymm4_import_ready_pack(args)
        elif args.command == "build-ymm4-observation-readback-pack":
            return _cmd_build_ymm4_observation_readback_pack(args)
        elif args.command == "build-ymm4-diagnostic-placeholder-proof":
            return _cmd_build_ymm4_diagnostic_placeholder_proof(args)
        elif args.command == "build-verified-local-evidence-pilot":
            return _cmd_build_verified_local_evidence_pilot(args)
        elif args.command == "validate-verified-local-evidence-pilot":
            return _cmd_validate_verified_local_evidence_pilot(args)
        elif args.command == "generate-verified-local-evidence-project":
            return _cmd_generate_verified_local_evidence_project(args)
        elif args.command == "collect-verified-local-evidence-operator-result":
            return _cmd_collect_verified_local_evidence_operator_result(args)
        elif args.command == "build-yukkuri-benchmark-pack":
            return _cmd_build_yukkuri_benchmark_pack(args)
        elif args.command == "analyze-notebooklm-audio-transcript":
            return _cmd_analyze_notebooklm_audio_transcript(args)
        elif args.command == "diagnose-script":
            return _cmd_diagnose_script(args)
        elif args.command == "doctor-runtime":
            return _cmd_doctor_runtime(args)
        else:
            parser.print_help()
            return 1
    except (ValueError, FileNotFoundError, json.JSONDecodeError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


def _cmd_extract_template(args: argparse.Namespace) -> int:
    from src.pipeline.ymmp_patch import load_ymmp
    from src.pipeline.ymmp_extract import (
        extract_template,
        extract_template_labeled,
        generate_face_map,
        generate_face_map_labeled,
        generate_bg_map,
        generate_bg_map_labeled,
    )

    ymmp_data = load_ymmp(args.ymmp)

    if args.labeled:
        return _cmd_extract_template_labeled(
            args, ymmp_data,
            extract_template_labeled,
            generate_face_map_labeled,
            generate_bg_map_labeled,
        )

    result = extract_template(ymmp_data)

    face_map = generate_face_map(result.face_patterns)
    bg_map = generate_bg_map(result.bg_paths)

    if args.format == "summary" and not args.output_dir:
        print(f"Characters: {result.characters}")
        print(f"VoiceItems: {result.voice_item_count}")
        print(f"BG items: {result.bg_item_count}")
        print(f"\n--- Face patterns ({len(face_map)} unique) ---")
        for label, parts in face_map.items():
            print(f"  {label}:")
            for k, v in parts.items():
                print(f"    {k}: {Path(v).name}")
        print(f"\n--- BG paths ({len(bg_map)} unique) ---")
        for label, path in bg_map.items():
            print(f"  {label}: {Path(path).name}")
        print("\nTo export JSON files, add -o <output_dir>")
        return 0

    out_dir = Path(args.output_dir) if args.output_dir else Path(".")
    out_dir.mkdir(parents=True, exist_ok=True)

    face_path = out_dir / "face_map.json"
    with open(face_path, "w", encoding="utf-8") as f:
        json.dump(face_map, f, ensure_ascii=False, indent=2)
    print(f"face_map: {face_path} ({len(face_map)} patterns)")

    bg_path = out_dir / "bg_map.json"
    with open(bg_path, "w", encoding="utf-8") as f:
        json.dump(bg_map, f, ensure_ascii=False, indent=2)
    print(f"bg_map: {bg_path} ({len(bg_map)} paths)")

    print(f"\nNext step: rename JSON keys to IR labels (serious, smile, studio_blue, etc.)")
    return 0


def _cmd_measure_timeline_routes(args: argparse.Namespace) -> int:
    """Read-only ymmp inspection for motion / transition / bg_anim routes."""
    from src.pipeline.ymmp_patch import load_ymmp
    from src.pipeline.ymmp_measure import (
        measure_timeline_routes,
        render_timeline_measurement_text,
        validate_timeline_route_contract,
    )

    ymmp_data = load_ymmp(args.ymmp)
    measurement = measure_timeline_routes(ymmp_data)
    validation = None
    if getattr(args, "expect", None):
        with open(args.expect, "r", encoding="utf-8") as f:
            contract = json.load(f)
        validation = validate_timeline_route_contract(
            measurement,
            contract,
            profile=getattr(args, "profile", None),
        )

    if args.format == "json":
        payload = measurement.to_dict()
        if validation is not None:
            payload["validation"] = {
                "errors": validation.errors,
                "warnings": validation.warnings,
                "missing_routes": validation.missing_routes,
            }
        text = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    else:
        text = render_timeline_measurement_text(measurement)
        if validation is not None:
            lines = [text.rstrip(), "", "--- Contract Check ---"]
            for msg in validation.errors:
                lines.append(f"  ERROR: {msg}")
            for msg in validation.warnings:
                lines.append(f"  WARNING: {msg}")
            text = "\n".join(lines) + "\n"

    if getattr(args, "output", None):
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text, encoding="utf-8")
        print(f"Written: {out_path}")
    else:
        sys.stdout.write(text)

    if validation is not None and validation.has_errors:
        return 1
    return 0


def _cmd_probe_ymmp_variations(args: argparse.Namespace) -> int:
    """Probe manual YMM4 clips for conservative property-based variations."""
    from src.pipeline.ymmp_openability import is_ymmp_project_canvas, save_openable_ymmp
    from src.pipeline.ymmp_patch import load_ymmp
    from src.pipeline.ymmp_variation import (
        probe_ymmp_variations,
        render_variation_probe_text,
    )

    data = load_ymmp(args.ymmp)
    review_data = None
    if getattr(args, "review_seed", None):
        if not args.output:
            raise ValueError("--review-seed requires -o/--output")
        review_data = load_ymmp(args.review_seed)
    elif args.output and not is_ymmp_project_canvas(data):
        raise ValueError(
            "YMM4_REVIEW_SEED_REQUIRED: -o review output requires a YMM4-saved "
            "full project canvas. Pass --review-seed when the probe source is a "
            "template/stub ymmp."
        )
    result = probe_ymmp_variations(
        data,
        create_review=bool(args.output),
        review_data=review_data,
        review_spacing=args.review_spacing,
    )
    if args.output and result["success"]:
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        output_data = review_data if review_data is not None else data
        result["openability"] = save_openable_ymmp(output_data, out_path)
        if review_data is not None:
            result["review_seed"] = str(args.review_seed)
        result["output"] = str(out_path)

    if args.format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        sys.stdout.write(render_variation_probe_text(result))
        if args.output and result["success"]:
            print(f"Written: {result['output']}")
    return 0 if result["success"] else 1


def _cmd_build_motion_recipes(args: argparse.Namespace) -> int:
    """Build purpose-driven G-26 YMM4 motion recipe review artifacts."""
    from src.pipeline.motion_recipe import (
        MotionRecipeBuildPaths,
        build_motion_recipe_review,
    )

    corpus_path = Path(args.corpus_ymmp) if getattr(args, "corpus_ymmp", None) else None
    effect_samples_path = (
        Path(args.effect_samples)
        if getattr(args, "effect_samples", None)
        else None
    )
    out_ymmp, out_readback, out_manifest = _motion_recipe_output_paths(args)
    result = build_motion_recipe_review(
        MotionRecipeBuildPaths(
            brief=Path(args.brief),
            seed=Path(args.seed),
            template_source=Path(args.template_source),
            effect_catalog=Path(args.effect_catalog),
            effect_samples=effect_samples_path,
            motion_library=Path(args.motion_library),
            corpus_ymmp=corpus_path,
            out_ymmp=out_ymmp,
            out_readback=out_readback,
            out_manifest=out_manifest,
            recipe_id=args.recipe_id,
        )
    )

    if args.format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Motion recipe review: {result['outputs']['ymmp']}")
        print(f"Readback: {result['outputs']['readback']}")
        print(f"Manifest: {result['outputs']['manifest']}")
        print(
            "Recipes: "
            f"{result['recipe_count']} "
            f"(GroupItems: {result['recipe_group_count']}, "
            f"ImageItems: {result['recipe_image_count']})"
        )
        if result["warnings"]:
            print("Warnings:")
            for warning in result["warnings"]:
                print(f"  - {warning}")
    return 0 if result["success"] else 1


def _motion_recipe_output_paths(args: argparse.Namespace) -> tuple[Path, Path, Path]:
    recipe_id = getattr(args, "recipe_id", None)
    if recipe_id:
        default_dir = Path("_tmp/g26/recipe_pipeline/v2")
        default_ymmp = default_dir / f"{recipe_id}_review.ymmp"
        default_readback = default_dir / f"{recipe_id}_review_readback.json"
        default_manifest = default_dir / f"{recipe_id}_review_manifest.md"
    else:
        default_ymmp = Path("_tmp/g26/recipe_pipeline/g26_motion_recipe_review_v1.ymmp")
        default_readback = Path("_tmp/g26/recipe_pipeline/g26_motion_recipe_review_v1_readback.json")
        default_manifest = Path("_tmp/g26/recipe_pipeline/g26_motion_recipe_review_v1_manifest.md")
    return (
        Path(args.out_ymmp) if getattr(args, "out_ymmp", None) else default_ymmp,
        Path(args.out_readback) if getattr(args, "out_readback", None) else default_readback,
        Path(args.out_manifest) if getattr(args, "out_manifest", None) else default_manifest,
    )


def _cmd_extract_template_labeled(
    args: argparse.Namespace,
    ymmp_data: dict,
    extract_fn,
    gen_face_fn,
    gen_bg_fn,
) -> int:
    """--labeled モードの extract-template."""
    result = extract_fn(ymmp_data)

    # Conflict (同キャラ・同ラベル・異パーツ) はエラー
    errors = [c for c in result.conflicts if c.startswith("Conflict:")]
    warnings = [c for c in result.conflicts if c.startswith("Warning:")]

    for w in warnings:
        print(f"  {w}", file=sys.stderr)

    if errors:
        for e in errors:
            print(f"  ERROR: {e}", file=sys.stderr)
        return 1

    face_map = gen_face_fn(result)
    bg_map = gen_bg_fn(result)

    total_faces = sum(len(labels) for labels in face_map.values())

    if args.format == "summary" and not args.output_dir:
        print(f"Characters: {result.characters}")
        print(f"\n--- Face patterns (character-scoped, {total_faces} total) ---")
        for char, labels in face_map.items():
            print(f"  {char}:")
            for label, parts in labels.items():
                parts_str = ", ".join(
                    f"{k}={Path(v).name}" for k, v in parts.items()
                )
                print(f"    {label}: {parts_str}")
        print(f"\n--- BG labels ({len(bg_map)}) ---")
        for label, path in bg_map.items():
            print(f"  {label}: {Path(path).name}")
        if total_faces == 0 and len(bg_map) == 0:
            print("\n0 patterns extracted. Set Remark on VoiceItem/ImageItem in YMM4.")
        return 0

    out_dir = Path(args.output_dir) if args.output_dir else Path(".")
    out_dir.mkdir(parents=True, exist_ok=True)

    face_path = out_dir / "face_map.json"
    with open(face_path, "w", encoding="utf-8") as f:
        json.dump(face_map, f, ensure_ascii=False, indent=2)
    print(f"face_map: {face_path} (character-scoped, {total_faces} patterns)")

    bg_path = out_dir / "bg_map.json"
    with open(bg_path, "w", encoding="utf-8") as f:
        json.dump(bg_map, f, ensure_ascii=False, indent=2)
    print(f"bg_map: {bg_path} ({len(bg_map)} labels)")

    return 0


def _cmd_patch_ymmp(args: argparse.Namespace) -> int:
    from src.pipeline.ymmp_patch import load_ymmp, load_ir, patch_ymmp

    skit_group_only = bool(getattr(args, "skit_group_only", False))
    if skit_group_only and (
        not getattr(args, "skit_group_registry", None)
        or not getattr(args, "skit_group_template_source", None)
    ):
        print(
            "Error: --skit-group-only requires --skit-group-registry "
            "and --skit-group-template-source",
            file=sys.stderr,
        )
        return 1

    ymmp_data = load_ymmp(args.ymmp)
    ir_data = load_ir(args.ir_json)

    skit_audit_result = None
    skit_group_registry_data = None
    skit_group_template_source_data = None
    if getattr(args, "skit_group_template_source", None):
        if not getattr(args, "skit_group_registry", None):
            print(
                "Error: --skit-group-template-source requires --skit-group-registry",
                file=sys.stderr,
            )
            return 1
        skit_group_registry_data, skit_labels = _load_skit_group_registry_contract(
            args.skit_group_registry,
        )
        skit_group_template_source_data = load_ymmp(args.skit_group_template_source)
        print(
            f"skit_group_template_source: {args.skit_group_template_source} "
            f"({len(skit_labels)} registry labels)"
        )
    elif getattr(args, "skit_group_registry", None):
        skit_audit_result = _run_skit_group_audit(
            ymmp_data,
            ir_data,
            args.skit_group_registry,
        )
        _print_skit_group_audit(skit_audit_result)
        if skit_audit_result.status == "error":
            print("\nSkit group preflight FAILED. Patch aborted.", file=sys.stderr)
            return 1

    face_map: dict[str, dict[str, str]] = {}
    face_map_bundle: dict[str, dict] | None = None
    char_default_bodies: dict[str, str] | None = None
    if getattr(args, "face_map_bundle", None):
        if args.face_map:
            print("Error: --face-map and --face-map-bundle are mutually exclusive",
                  file=sys.stderr)
            return 1
        face_map_bundle, char_default_bodies = _load_face_map_bundle(args.face_map_bundle)
        print(f"face_map_bundle: {args.face_map_bundle} ({len(face_map_bundle)} bodies)")
    elif args.face_map:
        with open(args.face_map, "r", encoding="utf-8") as f:
            face_map = json.load(f)

    bg_map: dict[str, str] = {}
    if args.bg_map:
        with open(args.bg_map, "r", encoding="utf-8") as f:
            bg_map = json.load(f)

    slot_map: dict[str, dict | None] = {}
    char_default_slots: dict[str, str] = {}
    if args.slot_map:
        slot_map, char_default_slots = _load_slot_contract(args.slot_map)
        print(f"slot_map: {args.slot_map} ({len(slot_map)} labels)")

    overlay_map: dict[str, dict] = {}
    if args.overlay_map:
        overlay_map = _load_labeled_asset_map(args.overlay_map, "overlays")
        print(f"overlay_map: {args.overlay_map} ({len(overlay_map)} labels)")

    se_map: dict[str, dict] = {}
    if args.se_map:
        se_map = _load_labeled_asset_map(args.se_map, "se")
        print(f"se_map: {args.se_map} ({len(se_map)} labels)")

    motion_map: dict[str, dict] = {}
    if getattr(args, "motion_map", None):
        motion_map = _load_adapter_motion_map(args.motion_map)
        print(f"motion_map (G-17): {args.motion_map} ({len(motion_map)} labels)")
    tachie_motion_effects_map = None
    if getattr(args, "tachie_motion_map", None):
        tachie_motion_effects_map = _load_tachie_motion_effects_map(
            args.tachie_motion_map,
        )
        print(
            f"tachie_motion_map: {args.tachie_motion_map} "
            f"({len(tachie_motion_effects_map)} labels)",
        )
    transition_map: dict[str, dict] = {}
    if getattr(args, "transition_map", None):
        with open(args.transition_map, "r", encoding="utf-8") as f:
            transition_map = json.load(f)
        print(f"transition_map: {args.transition_map} ({len(transition_map)} labels)")
    bg_anim_map: dict[str, dict] = {}
    if getattr(args, "bg_anim_map", None):
        with open(args.bg_anim_map, "r", encoding="utf-8") as f:
            bg_anim_map = json.load(f)
        print(f"bg_anim_map: {args.bg_anim_map} ({len(bg_anim_map)} labels)")
    group_motion_map: dict[str, dict] = {}
    if getattr(args, "group_motion_map", None):
        group_motion_map = _load_group_motion_map(args.group_motion_map)
        print(
            f"group_motion_map: {args.group_motion_map} "
            f"({len(group_motion_map)} labels)"
        )

    result = patch_ymmp(
        ymmp_data,
        ir_data,
        face_map,
        bg_map,
        slot_map=slot_map,
        char_default_slots=char_default_slots,
        overlay_map=overlay_map,
        se_map=se_map,
        timeline_profile=getattr(args, "timeline_profile", None),
        motion_map=motion_map or None,
        transition_map=transition_map or None,
        bg_anim_map=bg_anim_map or None,
        group_motion_map=group_motion_map or None,
        timeline_contract_path=getattr(args, "timeline_contract", None),
        tachie_motion_effects_map=tachie_motion_effects_map,
        face_map_bundle=face_map_bundle,
        char_default_bodies=char_default_bodies,
        skit_group_registry=skit_group_registry_data,
        skit_group_template_source=skit_group_template_source_data,
        skit_group_only=skit_group_only,
        skit_group_compact_review=getattr(args, "skit_group_compact_review", False),
        skit_group_review_spacing=getattr(args, "skit_group_review_spacing", 240),
    )

    print(f"Face changes: {result.face_changes}")
    print(f"Slot changes: {result.slot_changes}")
    print(f"Overlay changes: {result.overlay_changes}")
    print(f"SE insertions: {result.se_plans}")
    if result.motion_changes or result.transition_changes or result.bg_anim_changes:
        print(
            f"Timeline adapter: motion={result.motion_changes}, "
            f"transition={result.transition_changes}, bg_anim={result.bg_anim_changes}"
        )
    print(f"BG removed: {result.bg_changes}, BG added: {result.bg_additions}")
    print(f"BG anim writes: {result.bg_anim_changes}")
    print(f"Transition VoiceItem writes: {result.transition_changes}")
    print(f"VideoEffects writes (motion): {result.motion_changes}")
    print(f"GroupItem geometry writes: {result.group_motion_changes}")
    print(
        "Skit group placements: "
        f"{result.skit_group_placements} "
        f"(GroupItems inserted: {result.skit_group_item_insertions})"
    )
    if result.warnings:
        for w in result.warnings:
            print(f"  Warning: {w}", file=sys.stderr)

    fatal_warnings = _fatal_face_patch_warnings(result.warnings or [])
    if fatal_warnings:
        print(
            f"\nPatch FAILED ({len(fatal_warnings)} blocking issues)."
            " Partial output was not accepted.",
            file=sys.stderr,
        )
        return 1

    if args.dry_run:
        print("(dry-run: no file written)")
        return 0

    out_path = args.output
    if not out_path:
        stem = Path(args.ymmp).stem
        out_path = str(Path(args.ymmp).parent / f"{stem}_patched.ymmp")
    from src.pipeline.ymmp_openability import save_openable_ymmp

    save_openable_ymmp(ymmp_data, out_path)
    print(f"Written: {out_path}")
    return 0


def _get_known_face_labels(face_map: dict) -> set[str]:
    """face_map から既知の face ラベルを抽出する."""
    labels: set[str] = set()
    for key, value in face_map.items():
        if isinstance(value, dict):
            if all(isinstance(v, str) for v in value.values()):
                labels.add(key)  # flat map
            else:
                labels.update(value.keys())  # char-scoped map
    return labels


def _get_char_face_map(face_map: dict) -> dict[str, set[str]] | None:
    """face_map からキャラ別の face ラベル集合を抽出する.

    character-scoped map の場合のみ有効。flat map の場合は None を返す。
    """
    char_map: dict[str, set[str]] = {}
    for key, value in face_map.items():
        if isinstance(value, dict):
            if all(isinstance(v, str) for v in value.values()):
                return None  # flat map -- キャラ別チェック不可
            else:
                char_map[key] = set(value.keys())
    return char_map if char_map else None


def _load_slot_contract(
    path: str | Path,
) -> tuple[dict[str, dict | None], dict[str, str]]:
    """slot_map または registry 互換 JSON から slot 契約を読む."""
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)

    if not isinstance(raw, dict):
        raise ValueError("slot_map JSON must be an object")

    slot_map_raw = raw.get("slots") if isinstance(raw.get("slots"), dict) else raw
    if not isinstance(slot_map_raw, dict):
        raise ValueError("slot_map JSON must define a top-level object or 'slots'")

    slot_map: dict[str, dict | None] = {}
    for label, value in slot_map_raw.items():
        if value is None or isinstance(value, dict):
            slot_map[str(label)] = value
        else:
            raise ValueError(
                f"slot_map entry '{label}' must be an object or null"
            )

    char_default_slots: dict[str, str] = {}
    characters = raw.get("characters")
    if isinstance(characters, dict):
        for char, spec in characters.items():
            if not isinstance(spec, dict):
                continue
            default_slot = spec.get("default_slot")
            if isinstance(default_slot, str) and default_slot:
                char_default_slots[str(char)] = default_slot

    return slot_map, char_default_slots


def _load_face_map_bundle(
    bundle_path: str | Path,
) -> tuple[dict[str, dict], dict[str, str]]:
    """face_map バンドルレジストリ JSON を読み、body_id → face_map を返す (G-19).

    Returns
    -------
    (body_face_maps, char_default_bodies)
        body_face_maps: { body_id: { char_name: { label: { parts } } } }
        char_default_bodies: { char_name: default_body_id }
    """
    bundle_path = Path(bundle_path)
    with open(bundle_path, "r", encoding="utf-8") as f:
        raw = json.load(f)

    bodies_section = raw.get("bodies")
    if not isinstance(bodies_section, dict):
        raise ValueError("face_map_bundle must have a 'bodies' object")

    body_face_maps: dict[str, dict] = {}
    base_dir = bundle_path.parent
    for body_id, spec in bodies_section.items():
        if not isinstance(spec, dict):
            raise ValueError(f"bodies['{body_id}'] must be an object")
        face_map_rel = spec.get("face_map")
        if not isinstance(face_map_rel, str):
            raise ValueError(f"bodies['{body_id}'].face_map must be a string path")
        face_map_path = base_dir / face_map_rel
        if not face_map_path.exists():
            raise FileNotFoundError(
                f"Face map file not found: {face_map_path} "
                f"(referenced by bodies['{body_id}'])"
            )
        with open(face_map_path, "r", encoding="utf-8") as fm:
            body_face_maps[body_id] = json.load(fm)

    char_default_bodies: dict[str, str] = {}
    characters = raw.get("characters")
    if isinstance(characters, dict):
        for char, spec in characters.items():
            if not isinstance(spec, dict):
                continue
            default_body = spec.get("default_body")
            if isinstance(default_body, str) and default_body:
                char_default_bodies[str(char)] = default_body

    return body_face_maps, char_default_bodies


def _load_labeled_asset_map(
    path: str | Path,
    section_name: str,
) -> dict[str, dict]:
    """Load overlay/se registry entries from either sectioned or flat JSON."""
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)

    if not isinstance(raw, dict):
        raise ValueError(f"{section_name} JSON must be an object")

    asset_raw = raw.get(section_name) if isinstance(raw.get(section_name), dict) else raw
    if not isinstance(asset_raw, dict):
        raise ValueError(
            f"{section_name} JSON must define a top-level object or '{section_name}'"
        )

    asset_map: dict[str, dict] = {}
    for label, value in asset_raw.items():
        if isinstance(value, str):
            asset_map[str(label)] = {"path": value}
            continue
        if isinstance(value, dict):
            asset_map[str(label)] = dict(value)
            continue
        raise ValueError(
            f"{section_name} entry '{label}' must be a string path or object"
        )
    return asset_map


def _load_tachie_motion_effects_map(path: str | Path) -> dict[str, list[dict]]:
    """Phase2: motion ラベル → TachieItem.VideoEffects 配列を読む."""
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)

    if not isinstance(raw, dict):
        raise ValueError("motion_map JSON must be an object")

    motions_raw = raw.get("motions") if isinstance(raw.get("motions"), dict) else raw
    if not isinstance(motions_raw, dict):
        raise ValueError(
            "motion_map JSON must define a top-level object or 'motions'"
        )

    motion_map: dict[str, object] = {}
    for label, value in motions_raw.items():
        if isinstance(value, dict) and value.get("schema") == "base_prop_oneshot":
            # v3 one-shot schema: { "schema": "base_prop_oneshot",
            #   "delta_keyframes": { "X": {"Values":[...], "AnimationType":...}, ... } }
            deltas = value.get("delta_keyframes")
            if not isinstance(deltas, dict) or not deltas:
                raise ValueError(
                    f"motion_map entry '{label}' (base_prop_oneshot) "
                    "must have non-empty 'delta_keyframes' dict"
                )
            for prop_name, prop_def in deltas.items():
                if not isinstance(prop_def, dict):
                    raise ValueError(
                        f"motion_map '{label}'.delta_keyframes['{prop_name}'] "
                        "must be an object"
                    )
                if not isinstance(prop_def.get("Values"), list):
                    raise ValueError(
                        f"motion_map '{label}'.delta_keyframes['{prop_name}']"
                        ".Values must be a list"
                    )
            motion_map[str(label)] = dict(value)
            continue
        if not isinstance(value, list):
            raise ValueError(
                f"motion_map entry '{label}' must be a list of effect objects"
                " or a base_prop_oneshot dict"
            )
        parsed: list[dict] = []
        for i, item in enumerate(value):
            if not isinstance(item, dict):
                raise ValueError(
                    f"motion_map entry '{label}'[{i}] must be an object"
                )
            parsed.append(dict(item))
        motion_map[str(label)] = parsed
    return motion_map


def _load_adapter_motion_map(path: str | Path) -> dict[str, dict]:
    """G-17: motion ラベル → { video_effect: {...} } を読む."""
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)
    if not isinstance(raw, dict):
        raise ValueError("motion_map JSON must be an object")
    out: dict[str, dict] = {}
    for k, v in raw.items():
        if not isinstance(v, dict):
            raise ValueError(f"motion_map entry '{k}' must be an object")
        out[str(k)] = dict(v)
    return out


def _load_group_motion_map(path: str | Path) -> dict[str, dict]:
    """A案: group_motion ラベル → GroupItem.X/Y/Zoom の辞書を読む."""
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)
    if not isinstance(raw, dict):
        raise ValueError("group_motion_map JSON must be an object")

    motions_raw = raw.get("group_motions") if isinstance(raw.get("group_motions"), dict) else raw
    if not isinstance(motions_raw, dict):
        raise ValueError(
            "group_motion_map JSON must define a top-level object or 'group_motions'"
        )

    _VALID_MODES = {"absolute", "relative"}
    out: dict[str, dict] = {}
    for label, spec in motions_raw.items():
        if not isinstance(spec, dict):
            raise ValueError(f"group_motion_map entry '{label}' must be an object")
        mode = spec.get("mode", "absolute")
        if mode not in _VALID_MODES:
            raise ValueError(
                f"group_motion_map entry '{label}' has invalid mode '{mode}'"
                f" (must be one of {sorted(_VALID_MODES)})"
            )
        out[str(label)] = dict(spec)
    return out


def _default_prompt_doc_path() -> Path:
    """repo-local の既定 prompt doc パスを返す."""
    return Path(__file__).resolve().parents[2] / "docs" / "S6-production-memo-prompt.md"


def _load_prompt_face_contract(prompt_doc: str | None) -> tuple[set[str] | None, Path | None]:
    """prompt doc から face 契約ラベルを読み込む."""
    from src.pipeline.ir_validate import load_prompt_face_labels

    path = Path(prompt_doc) if prompt_doc else _default_prompt_doc_path()
    if not path.exists():
        return None, None

    labels = load_prompt_face_labels(path)
    if not labels:
        return None, path
    return labels, path


def _fatal_face_patch_warnings(warnings: list[str]) -> list[str]:
    """partial patch を許容しない face failure class を抽出する."""
    fatal_prefixes = (
        "FACE_MAP_MISS:",
        "IDLE_FACE_MAP_MISS:",
        "VOICE_NO_TACHIE_FACE:",
        "ROW_RANGE_MISSING:",
        "ROW_RANGE_INVALID:",
        "OVERLAY_MAP_MISS:",
        "OVERLAY_NO_TIMING_ANCHOR:",
        "OVERLAY_SPEC_INVALID:",
        "SE_MAP_MISS:",
        "SE_NO_TIMING_ANCHOR:",
        "SE_SPEC_INVALID:",
        "SLOT_CHARACTER_DRIFT:",
        "SLOT_DEFAULT_DRIFT:",
        "SLOT_REGISTRY_MISS:",
        "SLOT_NO_TACHIE_ITEM:",
        "SLOT_VALUE_INVALID:",
        "MOTION_MAP_MISS:",
        "MOTION_NO_TACHIE_ITEM:",
        "GROUP_MOTION_NO_GROUP_ITEM:",
        "GROUP_MOTION_TARGET_MISS:",
        "GROUP_MOTION_TARGET_AMBIGUOUS:",
        "SKIT_TEMPLATE_SOURCE_MISSING:",
        "SKIT_TEMPLATE_SOURCE_FORBIDDEN_ITEM:",
        "SKIT_TEMPLATE_SOURCE_ASSET_MISSING:",
        "SKIT_PLACEMENT_NO_VOICE_TIMING:",
        "SKIT_PLACEMENT_GROUP_AMBIGUOUS:",
        "SKIT_PLACEMENT_REGISTRY_INVALID:",
        "SKIT_TEMPLATE_ANALYSIS_INSUFFICIENT:",
    )
    return [
        warning
        for warning in warnings
        if warning.startswith(fatal_prefixes)
    ]


def _print_validation(vr) -> None:
    """IRValidationResult を表示する."""
    from src.pipeline.ir_validate import IRValidationResult
    # face distribution
    if vr.face_distribution:
        total = sum(vr.face_distribution.values())
        print(f"\n--- Face Distribution ({total} utterances) ---")
        for label, count in sorted(
            vr.face_distribution.items(), key=lambda x: -x[1]
        ):
            pct = count * 100 // total
            bar = "#" * (pct // 5)
            print(f"  {label:12s} {count:3d} ({pct:2d}%) {bar}")

    if vr.prompt_face_labels or vr.palette_face_labels:
        print("\n--- Face Contract ---")
        if vr.prompt_face_labels:
            print(f"  prompt : {', '.join(vr.prompt_face_labels)}")
        if vr.palette_face_labels:
            print(f"  palette: {', '.join(vr.palette_face_labels)}")
        if vr.used_face_labels:
            print(f"  used   : {', '.join(vr.used_face_labels)}")
        if vr.used_idle_face_labels:
            print(f"  idle   : {', '.join(vr.used_idle_face_labels)}")

    if vr.slot_distribution:
        total_slots = sum(vr.slot_distribution.values())
        print(f"\n--- Slot Distribution ({total_slots} utterances) ---")
        for label, count in sorted(
            vr.slot_distribution.items(), key=lambda x: (-x[1], x[0])
        ):
            print(f"  {label:12s} {count:3d}")
        for char, labels in sorted(vr.character_slot_usage.items()):
            print(f"  {char}: {', '.join(labels)}")

    if vr.overlay_distribution:
        total_overlay = sum(vr.overlay_distribution.values())
        print(f"\n--- Overlay Distribution ({total_overlay} utterances) ---")
        for label, count in sorted(
            vr.overlay_distribution.items(), key=lambda x: (-x[1], x[0])
        ):
            print(f"  {label:12s} {count:3d}")

    if vr.se_distribution:
        total_se = sum(vr.se_distribution.values())
        print(f"\n--- SE Distribution ({total_se} utterances) ---")
        for label, count in sorted(
            vr.se_distribution.items(), key=lambda x: (-x[1], x[0])
        ):
            print(f"  {label:12s} {count:3d}")

    if vr.active_face_gaps or vr.latent_face_gaps:
        print("\n--- Palette Gap Report ---")
        for char, labels in sorted(vr.active_face_gaps.items()):
            print(f"  active {char}: {', '.join(labels)}")
        for char, labels in sorted(vr.latent_face_gaps.items()):
            print(f"  latent {char}: {', '.join(labels)}")

    for msg in vr.errors:
        print(f"  ERROR: {msg}", file=sys.stderr)
    for msg in vr.warnings:
        print(f"  WARNING: {msg}", file=sys.stderr)
    for msg in vr.info:
        print(f"  INFO: {msg}")


def _ir_validate_json_summary(vr, ir_data: dict) -> dict:
    """validate-ir --format json 用の機械可読サマリ（詳細は従来どおり text モード）。"""
    face_top = sorted(vr.face_distribution.items(), key=lambda x: -x[1])[:5]
    return {
        "command": "validate-ir",
        "success": not vr.has_errors,
        "error_count": len(vr.errors),
        "warning_count": len(vr.warnings),
        "info_count": len(vr.info),
        "utterance_count": len(ir_data.get("utterances", [])),
        "preview_errors": vr.errors[:8],
        "preview_warnings": vr.warnings[:8],
        "face_distribution_top": [{"label": k, "count": v} for k, v in face_top],
        "used_skit_group_motion_labels": vr.used_skit_group_motion_labels,
    }


def _apply_production_summary(result) -> dict:
    """apply-production JSON に付与する変更件数・警告プレビュー。"""
    fatal = _fatal_face_patch_warnings(result.warnings)
    return {
        "warning_count": len(result.warnings),
        "fatal_warning_count": len(fatal),
        "preview_warnings": result.warnings[:8],
        "face_changes": result.face_changes,
        "slot_changes": result.slot_changes,
        "overlay_changes": result.overlay_changes,
        "se_plans": result.se_plans,
        "tachie_syncs": result.tachie_syncs,
        "bg_removed": result.bg_changes,
        "bg_added": result.bg_additions,
        "bg_anim_changes": result.bg_anim_changes,
        "transition_changes": result.transition_changes,
        "motion_changes": result.motion_changes,
        "group_motion_changes": result.group_motion_changes,
        "skit_group_placements": result.skit_group_placements,
        "skit_group_item_insertions": result.skit_group_item_insertions,
    }


def _skit_audit_json_summary(audit_result) -> dict:
    return audit_result.to_dict()


def _print_skit_group_audit(audit_result, *, file=sys.stdout) -> None:
    from src.pipeline.skit_group_audit import render_skit_group_audit_text

    print(render_skit_group_audit_text(audit_result), file=file)


def _run_skit_group_audit(ymmp_data: dict, ir_data: dict, registry_path: str):
    from src.pipeline.skit_group_audit import audit_skit_group, load_skit_group_registry

    registry_data = load_skit_group_registry(registry_path)
    return audit_skit_group(ymmp_data, ir_data, registry_data)


def _load_skit_group_registry_contract(registry_path: str) -> tuple[dict, set[str]]:
    from src.pipeline.skit_group_audit import load_skit_group_registry

    registry_data = load_skit_group_registry(registry_path)
    templates = registry_data.get("templates", {})
    if not isinstance(templates, dict):
        return registry_data, set()
    labels = {
        raw.get("intent")
        for raw in templates.values()
        if isinstance(raw, dict) and isinstance(raw.get("intent"), str)
    }
    fallbacks = registry_data.get("intent_fallbacks", {})
    if isinstance(fallbacks, dict):
        labels.update(key for key in fallbacks if isinstance(key, str))
    labels.discard(None)
    return registry_data, {str(label) for label in labels}


def _cmd_audit_skit_group(args: argparse.Namespace) -> int:
    from src.pipeline.ymmp_patch import load_ir, load_ymmp

    ymmp_data = load_ymmp(args.ymmp)
    ir_data = load_ir(args.ir_json)
    audit_result = _run_skit_group_audit(
        ymmp_data,
        ir_data,
        args.skit_group_registry,
    )

    if args.format == "json":
        print(json.dumps(_skit_audit_json_summary(audit_result), ensure_ascii=False))
    else:
        _print_skit_group_audit(audit_result)

    return 1 if audit_result.status == "error" else 0


def _cmd_validate_ir(args: argparse.Namespace) -> int:
    """IR 品質 gate."""
    from src.pipeline.ymmp_patch import load_ir, load_ymmp
    from src.pipeline.ir_validate import validate_ir

    ir_data = load_ir(args.ir_json)

    known_labels = None
    char_face = None
    known_slots = None
    known_overlays = None
    known_se = None
    known_motion_labels = None
    known_group_motion_labels = None
    known_skit_group_motion_labels = None
    char_default_slots = None
    prompt_face_labels, prompt_doc_path = _load_prompt_face_contract(
        getattr(args, "prompt_doc", None)
    )
    if args.face_map:
        with open(args.face_map, "r", encoding="utf-8") as f:
            face_map = json.load(f)
        known_labels = _get_known_face_labels(face_map)
        char_face = _get_char_face_map(face_map)
    elif args.palette:
        from src.pipeline.ymmp_extract import (
            extract_template_labeled,
            generate_face_map_labeled,
        )
        palette_data = load_ymmp(args.palette)
        result = extract_template_labeled(palette_data)
        face_map = generate_face_map_labeled(result)
        known_labels = _get_known_face_labels(face_map)
        char_face = _get_char_face_map(face_map)
    if args.slot_map:
        slot_map, char_default_slots = _load_slot_contract(args.slot_map)
        known_slots = set(slot_map)
    if args.overlay_map:
        overlay_map = _load_labeled_asset_map(args.overlay_map, "overlays")
        known_overlays = set(overlay_map)
    if args.se_map:
        se_map = _load_labeled_asset_map(args.se_map, "se")
        known_se = set(se_map)
    known_motion_keys: set[str] = set()
    if getattr(args, "motion_map", None):
        known_motion_keys.update(
            _load_adapter_motion_map(args.motion_map).keys(),
        )
    if getattr(args, "tachie_motion_map", None):
        known_motion_keys.update(
            _load_tachie_motion_effects_map(args.tachie_motion_map).keys(),
        )
    if known_motion_keys:
        known_motion_labels = known_motion_keys
    if getattr(args, "group_motion_map", None):
        known_group_motion_labels = set(
            _load_group_motion_map(args.group_motion_map).keys()
        )
    if getattr(args, "skit_group_registry", None):
        _, known_skit_group_motion_labels = _load_skit_group_registry_contract(
            args.skit_group_registry
        )
    elif getattr(args, "strict_skit_group_intents", False):
        print(
            "Error: --strict-skit-group-intents requires --skit-group-registry",
            file=sys.stderr,
        )
        return 1

    # G-19: face_map_bundle → known_body_ids
    known_body_ids: set[str] | None = None
    if getattr(args, "face_map_bundle", None):
        bundle_maps, _ = _load_face_map_bundle(args.face_map_bundle)
        known_body_ids = set(bundle_maps.keys())

    fmt = getattr(args, "format", "text")
    meta_stream = sys.stderr if fmt == "json" else sys.stdout

    if prompt_doc_path and prompt_face_labels:
        print(
            f"prompt face contract: {prompt_doc_path}"
            f" ({len(prompt_face_labels)} labels)",
            file=meta_stream,
        )
    if known_slots is not None:
        print(f"slot contract: {len(known_slots)} labels", file=meta_stream)
    if known_overlays is not None:
        print(f"overlay contract: {len(known_overlays)} labels", file=meta_stream)
    if known_se is not None:
        print(f"se contract: {len(known_se)} labels", file=meta_stream)
    if known_motion_labels is not None:
        print(
            f"motion contract: {len(known_motion_labels)} labels",
            file=meta_stream,
        )
    if known_group_motion_labels is not None:
        print(
            f"group motion contract: {len(known_group_motion_labels)} labels",
            file=meta_stream,
        )
    if known_skit_group_motion_labels is not None:
        print(
            f"skit_group intent contract: {len(known_skit_group_motion_labels)} labels",
            file=meta_stream,
        )
    if known_body_ids is not None:
        print(
            f"body_id contract: {len(known_body_ids)} bodies",
            file=meta_stream,
        )

    vr = validate_ir(
        ir_data,
        known_labels,
        char_face_map=char_face,
        known_slot_labels=known_slots,
        known_overlay_labels=known_overlays,
        known_se_labels=known_se,
        known_motion_labels=known_motion_labels,
        known_group_motion_labels=known_group_motion_labels,
        known_skit_group_motion_labels=known_skit_group_motion_labels,
        strict_skit_group_intents=getattr(args, "strict_skit_group_intents", False),
        char_default_slots=char_default_slots,
        prompt_face_labels=prompt_face_labels,
        known_body_ids=known_body_ids,
    )

    if fmt == "json":
        print(json.dumps(_ir_validate_json_summary(vr, ir_data), ensure_ascii=False))
        return 1 if vr.has_errors else 0

    _print_validation(vr)

    if vr.has_errors:
        print(f"\nValidation FAILED ({len(vr.errors)} errors)")
        return 1
    elif vr.warnings:
        print(f"\nValidation PASSED with {len(vr.warnings)} warnings")
        return 0
    else:
        print("\nValidation PASSED")
        return 0


def _cmd_validate_background_skit_blueprint(args: argparse.Namespace) -> int:
    """Background skit blueprint gate."""
    from src.pipeline.background_skit_blueprint import (
        load_background_skit_blueprint,
        render_background_skit_blueprint_text,
        validate_background_skit_blueprint,
    )

    blueprint = load_background_skit_blueprint(args.blueprint_json)
    result = validate_background_skit_blueprint(
        blueprint,
        script_path=args.script,
        ymmp_path=getattr(args, "ymmp", None),
        fps=args.fps,
    )
    if args.format == "json":
        print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
    else:
        sys.stdout.write(render_background_skit_blueprint_text(result))
    if result.status == "passed":
        return 0
    if result.status == "blocked":
        return 2
    return 1


def _cmd_validate_newsroom_handoff(args: argparse.Namespace) -> int:
    """Validate a newsroom -> NLMYTGen packet boundary."""
    from src.pipeline.newsroom_handoff_validator import (
        load_newsroom_handoff_packet,
        render_newsroom_handoff_validation_text,
        validate_newsroom_handoff_packet,
    )

    packet = load_newsroom_handoff_packet(args.packet_json)
    result = validate_newsroom_handoff_packet(
        packet,
        packet_path=args.packet_json,
    )
    if args.format == "json":
        print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
    else:
        sys.stdout.write(render_newsroom_handoff_validation_text(result))
    return 1 if result.has_errors else 0


def _cmd_prove_newsroom_g28_slot_linkage(args: argparse.Namespace) -> int:
    """Build a G-28 slot-linkage proof from a newsroom handoff packet."""
    from src.pipeline.newsroom_handoff_validator import (
        build_g28_slot_linkage_proof,
        load_newsroom_handoff_packet,
        render_g28_slot_linkage_proof_markdown,
    )

    packet = load_newsroom_handoff_packet(args.packet_json)
    proof = build_g28_slot_linkage_proof(
        packet,
        packet_path=args.packet_json,
    )
    if args.format == "json":
        text = json.dumps(proof.to_dict(), ensure_ascii=False, indent=2) + "\n"
    else:
        text = render_g28_slot_linkage_proof_markdown(proof)

    output = getattr(args, "output", None)
    if output:
        out_path = Path(output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text, encoding="utf-8")
        print(f"Written: {out_path}")
    else:
        sys.stdout.write(text)
    return 1 if proof.has_errors else 0


def _cmd_plan_newsroom_transfer(args: argparse.Namespace) -> int:
    """Build a non-YMM4 transfer-planning proof from newsroom readbacks."""
    from src.pipeline.newsroom_handoff_validator import (
        build_newsroom_transfer_planning_proof,
        load_newsroom_handoff_packet,
        load_newsroom_slot_linkage_readback,
        render_newsroom_transfer_planning_markdown,
    )

    packet = load_newsroom_handoff_packet(args.packet_json)
    slot_linkage = load_newsroom_slot_linkage_readback(args.slot_linkage)
    proof = build_newsroom_transfer_planning_proof(
        packet,
        slot_linkage,
        packet_path=args.packet_json,
        slot_linkage_path=args.slot_linkage,
        review_console_doc_path=args.review_console_doc,
    )
    if args.format == "json":
        text = json.dumps(proof.to_dict(), ensure_ascii=False, indent=2) + "\n"
    else:
        text = render_newsroom_transfer_planning_markdown(proof)

    output = getattr(args, "output", None)
    if output:
        out_path = Path(output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text, encoding="utf-8")
        print(f"Written: {out_path}")
    else:
        sys.stdout.write(text)
    return 1 if proof.has_errors else 0


def _cmd_adapt_newsroom_export_fixture(args: argparse.Namespace) -> int:
    """Adapt a fake newsroom export fixture and emit a fail-closed status summary."""
    from src.pipeline.newsroom_export_adapter import (
        adapt_newsroom_export_fixture,
        build_newsroom_export_adapter_readback,
        load_newsroom_export_fixture,
    )

    fixture_path = args.newsroom_fixture_path
    packet_path = getattr(args, "out_packet", None)
    readback_path = getattr(args, "out_readback", None)

    fixture = load_newsroom_export_fixture(fixture_path)
    packet = adapt_newsroom_export_fixture(
        fixture,
        source_path=fixture_path,
    )
    readback = build_newsroom_export_adapter_readback(
        fixture,
        packet,
        fixture_path=fixture_path,
        packet_path=packet_path,
    )

    if packet_path:
        out_packet = Path(packet_path)
        out_packet.parent.mkdir(parents=True, exist_ok=True)
        out_packet.write_text(
            json.dumps(packet, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
            newline="\n",
        )

    if readback_path:
        out_readback = Path(readback_path)
        out_readback.parent.mkdir(parents=True, exist_ok=True)
        out_readback.write_text(
            json.dumps(readback, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
            newline="\n",
        )

    validation = readback["validation_result"]
    summary = {
        "status": readback["status"],
        "adapter_version": readback["adapter_version"],
        "source_fixture_path": fixture_path,
        "out_packet": packet_path,
        "out_readback": readback_path,
        "adapter_packet_validator_status": validation["adapter_packet_validator_status"],
        "adapter_packet_transfer_status": validation["adapter_packet_transfer_status"],
        "adapter_packet_errors": validation["adapter_packet_errors"],
        "slot_linkage_status": validation["slot_linkage_status"],
        "transfer_planning_status": validation["transfer_planning_status"],
        "transfer_planning_transfer_status": validation["transfer_planning_transfer_status"],
        "transfer_planning_blocker_count": validation["transfer_planning_blocker_count"],
        "real_packet_accepted": readback["real_packet_accepted"],
        "rights_approval": readback["rights_approval"],
        "media_approval": readback["media_approval"],
        "review_approval": readback["review_approval"],
        "production_approval": readback["production_approval"],
        "ymm4_transfer_ready": readback["ymm4_transfer_ready"],
        "diagnostic_only": readback["diagnostic_only"],
    }

    if args.format == "json":
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    else:
        lines = [
            f"status: {summary['status']}",
            f"adapter_packet_validator_status: {summary['adapter_packet_validator_status']}",
            f"adapter_packet_transfer_status: {summary['adapter_packet_transfer_status']}",
            f"slot_linkage_status: {summary['slot_linkage_status']}",
            f"transfer_planning_status: {summary['transfer_planning_status']}",
            f"transfer_planning_transfer_status: {summary['transfer_planning_transfer_status']}",
            f"real_packet_accepted: {str(summary['real_packet_accepted']).lower()}",
            f"rights_approval: {str(summary['rights_approval']).lower()}",
            f"production_approval: {str(summary['production_approval']).lower()}",
            f"ymm4_transfer_ready: {str(summary['ymm4_transfer_ready']).lower()}",
        ]
        if packet_path:
            lines.append(f"written_packet: {packet_path}")
        if readback_path:
            lines.append(f"written_readback: {readback_path}")
        sys.stdout.write("\n".join(lines) + "\n")

    expected_fail_closed = (
        validation["adapter_packet_validator_status"] == "passed"
        and validation["adapter_packet_transfer_status"] == "blocked"
        and validation["adapter_packet_errors"] == 0
        and validation["transfer_planning_transfer_status"] == "blocked"
        and readback["real_packet_accepted"] is False
        and readback["rights_approval"] is False
        and readback["production_approval"] is False
        and readback["ymm4_transfer_ready"] is False
    )
    return 0 if expected_fail_closed else 1


def _load_csv_rows(csv_path: str) -> list[list[str]]:
    """CSV を読み込んで [speaker, text] のリストを返す."""
    import csv as csv_mod
    with open(csv_path, "r", encoding="utf-8-sig") as f:
        return list(csv_mod.reader(f))


def _cmd_annotate_row_range(args: argparse.Namespace) -> int:
    """IR に row_start/row_end を自動付与する."""
    from src.pipeline.ymmp_patch import load_ir
    from src.pipeline.row_range import annotate_row_range

    ir_data = load_ir(args.ir_json)
    csv_rows = _load_csv_rows(args.csv)

    result = annotate_row_range(
        ir_data, csv_rows,
        force=args.force,
        keep_existing=args.keep_existing,
    )

    utts = ir_data.get("utterances", [])
    print(f"Matched: {result.matched}/{len(utts)}")
    if result.unmatched_utterances:
        print(f"Unmatched: {result.unmatched_utterances}")
    if result.uncovered_rows:
        print(f"Uncovered rows: {len(result.uncovered_rows)}")
    if result.warnings:
        for w in result.warnings:
            print(f"  Warning: {w}", file=sys.stderr)

    # 既存 range error の場合は書き込まず終了
    if not result.matched and result.warnings:
        has_existing_error = any("existing row_start" in w for w in result.warnings)
        if has_existing_error:
            return 1

    if args.dry_run:
        # dry-run: 各 utterance の range を表示
        for u in utts:
            rs = u.get("row_start", "-")
            re_ = u.get("row_end", "-")
            print(f"  IR[{u.get('index', '?'):2}] rows {rs}-{re_}")
        print("(dry-run: no file written)")
        return 0

    out_path = args.output
    if not out_path:
        stem = Path(args.ir_json).stem
        out_path = str(Path(args.ir_json).parent / f"{stem}_annotated.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(ir_data, f, ensure_ascii=False, indent=2)
    print(f"Written: {out_path}")
    return 0



def _cmd_apply_production(args: argparse.Namespace) -> int:
    """S-6 ワンコマンド: extract-template → patch-ymmp をまとめて実行."""
    from src.pipeline.ymmp_openability import save_openable_ymmp
    from src.pipeline.ymmp_patch import load_ymmp, load_ir, patch_ymmp
    from src.pipeline.ymmp_extract import (
        extract_template_labeled,
        generate_face_map_labeled,
        generate_bg_map_labeled,
    )

    skit_group_only = bool(getattr(args, "skit_group_only", False))
    if getattr(args, "strict_skit_group_intents", False) and not getattr(args, "skit_group_registry", None):
        print(
            "Error: --strict-skit-group-intents requires --skit-group-registry",
            file=sys.stderr,
        )
        return 1
    if skit_group_only:
        if (
            not getattr(args, "skit_group_registry", None)
            or not getattr(args, "skit_group_template_source", None)
        ):
            print(
                "Error: --skit-group-only requires --skit-group-registry "
                "and --skit-group-template-source",
                file=sys.stderr,
            )
            return 1
        if getattr(args, "csv", None):
            print(
                "Error: --skit-group-only uses existing IR index anchors; "
                "do not pass --csv",
                file=sys.stderr,
            )
            return 1

        skit_group_registry_data, skit_labels = _load_skit_group_registry_contract(
            args.skit_group_registry,
        )
        skit_group_template_source_data = load_ymmp(args.skit_group_template_source)
        ir_data = load_ir(args.ir_json)
        fmt = getattr(args, "format", "text")
        if getattr(args, "strict_skit_group_intents", False):
            from src.pipeline.ir_validate import validate_ir
            vr = validate_ir(
                ir_data,
                known_skit_group_motion_labels=skit_labels,
                strict_skit_group_intents=True,
            )
            if vr.has_errors:
                if fmt == "json":
                    print(json.dumps({
                        "success": False,
                        "error": "validation_failed",
                        "validation": _ir_validate_json_summary(vr, ir_data),
                    }, ensure_ascii=False))
                else:
                    _print_validation(vr)
                    print(
                        f"\nValidation FAILED ({len(vr.errors)} errors). Patch aborted.",
                        file=sys.stderr,
                )
                return 1
        ymmp_data = load_ymmp(args.production_ymmp)
        if fmt != "json":
            print(
                f"skit_group_registry: {args.skit_group_registry} "
                f"({len(skit_labels)} labels)"
            )
            print(f"skit_group_template_source: {args.skit_group_template_source}")

        result = patch_ymmp(
            ymmp_data,
            ir_data,
            {},
            {},
            skit_group_registry=skit_group_registry_data,
            skit_group_template_source=skit_group_template_source_data,
            skit_group_only=True,
            skit_group_compact_review=getattr(args, "skit_group_compact_review", False),
            skit_group_review_spacing=getattr(args, "skit_group_review_spacing", 240),
        )

        if fmt != "json":
            print(
                "Skit group placements: "
                f"{result.skit_group_placements} "
                f"(GroupItems inserted: {result.skit_group_item_insertions})"
            )
        for warning in result.warnings:
            print(f"  WARNING: {warning}", file=sys.stderr)

        fatal_warnings = _fatal_face_patch_warnings(result.warnings)
        if fatal_warnings:
            if fmt != "json":
                print(
                    f"\nPatch FAILED ({len(fatal_warnings)} blocking issues)."
                    " Partial output was not accepted.",
                    file=sys.stderr,
                )
            else:
                print(json.dumps({
                    "success": False,
                    "error": "fatal_warnings",
                    "fatal_warnings": fatal_warnings,
                    "skit_group_placements": result.skit_group_placements,
                    "skit_group_item_insertions": result.skit_group_item_insertions,
                    "warnings": result.warnings,
                    "summary": _apply_production_summary(result),
                }, ensure_ascii=False))
            return 1

        if args.dry_run:
            if fmt == "json":
                print(json.dumps({
                    "success": True,
                    "dry_run": True,
                    "skit_group_placements": result.skit_group_placements,
                    "skit_group_item_insertions": result.skit_group_item_insertions,
                    "warnings": result.warnings,
                    "summary": _apply_production_summary(result),
                }, ensure_ascii=False))
            else:
                print("(dry-run: no file written)")
            return 0

        out_path = args.output
        if not out_path:
            stem = Path(args.production_ymmp).stem
            out_path = str(Path(args.production_ymmp).parent / f"{stem}_patched.ymmp")
        openability = save_openable_ymmp(ymmp_data, out_path)
        if fmt == "json":
            print(json.dumps({
                "success": True,
                "output": out_path,
                "openability": openability,
                "skit_group_placements": result.skit_group_placements,
                "skit_group_item_insertions": result.skit_group_item_insertions,
                "warnings": result.warnings,
                "summary": _apply_production_summary(result),
            }, ensure_ascii=False))
        else:
            print(f"Written: {out_path}")
        return 0

    # --- G-19: face_map_bundle の解決 ---
    face_map_bundle: dict[str, dict] | None = None
    char_default_bodies: dict[str, str] | None = None
    if getattr(args, "face_map_bundle", None):
        if args.face_map:
            print("Error: --face-map and --face-map-bundle are mutually exclusive",
                  file=sys.stderr)
            return 1
        face_map_bundle, char_default_bodies = _load_face_map_bundle(args.face_map_bundle)
        print(f"face_map_bundle: {args.face_map_bundle} ({len(face_map_bundle)} bodies)")

    # --- face_map の解決 ---
    face_map: dict = {}
    if args.face_map and not args.refresh_maps:
        # 既存 face_map を使用
        with open(args.face_map, "r", encoding="utf-8") as f:
            face_map = json.load(f)
        print(f"face_map: {args.face_map} (loaded)")
    elif args.palette:
        # palette から抽出
        palette_data = load_ymmp(args.palette)
        extract_result = extract_template_labeled(palette_data)

        errors = [c for c in extract_result.conflicts if c.startswith("Conflict:")]
        warnings = [c for c in extract_result.conflicts if c.startswith("Warning:")]
        for w in warnings:
            print(f"  {w}", file=sys.stderr)
        if errors:
            for e in errors:
                print(f"  ERROR: {e}", file=sys.stderr)
            return 1

        face_map = generate_face_map_labeled(extract_result)
        total_faces = sum(len(v) for v in face_map.values())
        print(f"face_map: extracted from {args.palette} ({total_faces} patterns)")

        # face_map.json を palette と同じディレクトリに保存
        face_map_path = Path(args.palette).parent / "face_map.json"
        with open(face_map_path, "w", encoding="utf-8") as f:
            json.dump(face_map, f, ensure_ascii=False, indent=2)
        print(f"  saved: {face_map_path}")

        # bg_map も抽出して保存 (ラベル付き bg があれば)
        bg_map_labeled = generate_bg_map_labeled(extract_result)
        if bg_map_labeled:
            bg_map_path = Path(args.palette).parent / "bg_map.json"
            with open(bg_map_path, "w", encoding="utf-8") as f:
                json.dump(bg_map_labeled, f, ensure_ascii=False, indent=2)
            print(f"  bg_map: {bg_map_path} ({len(bg_map_labeled)} labels)")
    else:
        print("Warning: no --palette or --face-map specified. "
              "Face changes will be skipped.", file=sys.stderr)

    # --- bg_map の解決 ---
    bg_map: dict[str, str] = {}
    if args.bg_map:
        with open(args.bg_map, "r", encoding="utf-8") as f:
            bg_map = json.load(f)

    slot_map: dict[str, dict | None] = {}
    char_default_slots: dict[str, str] = {}
    if args.slot_map:
        slot_map, char_default_slots = _load_slot_contract(args.slot_map)
        print(f"slot_map: {args.slot_map} ({len(slot_map)} labels)")

    overlay_map: dict[str, dict] = {}
    if args.overlay_map:
        overlay_map = _load_labeled_asset_map(args.overlay_map, "overlays")
        print(f"overlay_map: {args.overlay_map} ({len(overlay_map)} labels)")

    se_map: dict[str, dict] = {}
    if args.se_map:
        se_map = _load_labeled_asset_map(args.se_map, "se")
        print(f"se_map: {args.se_map} ({len(se_map)} labels)")

    motion_map: dict[str, dict] = {}
    if getattr(args, "motion_map", None):
        motion_map = _load_adapter_motion_map(args.motion_map)
        print(f"motion_map (G-17): {args.motion_map} ({len(motion_map)} labels)")
    tachie_motion_effects_map = None
    if getattr(args, "tachie_motion_map", None):
        tachie_motion_effects_map = _load_tachie_motion_effects_map(
            args.tachie_motion_map,
        )
        print(
            f"tachie_motion_map: {args.tachie_motion_map} "
            f"({len(tachie_motion_effects_map)} labels)",
        )
    transition_map: dict[str, dict] = {}
    if getattr(args, "transition_map", None):
        with open(args.transition_map, "r", encoding="utf-8") as f:
            transition_map = json.load(f)
        print(f"transition_map: {args.transition_map} ({len(transition_map)} labels)")
    bg_anim_map: dict[str, dict] = {}
    if getattr(args, "bg_anim_map", None):
        with open(args.bg_anim_map, "r", encoding="utf-8") as f:
            bg_anim_map = json.load(f)
        print(f"bg_anim_map: {args.bg_anim_map} ({len(bg_anim_map)} labels)")
    group_motion_map: dict[str, dict] = {}
    if getattr(args, "group_motion_map", None):
        group_motion_map = _load_group_motion_map(args.group_motion_map)
        print(
            f"group_motion_map: {args.group_motion_map} "
            f"({len(group_motion_map)} labels)"
        )
    skit_group_registry_data = None
    skit_group_template_source_data = None
    known_skit_group_motion_labels = None
    if getattr(args, "skit_group_registry", None):
        skit_group_registry_data, known_skit_group_motion_labels = (
            _load_skit_group_registry_contract(args.skit_group_registry)
        )
        print(
            f"skit_group_registry: {args.skit_group_registry} "
            f"({len(known_skit_group_motion_labels)} labels)"
        )
    if getattr(args, "skit_group_template_source", None):
        if skit_group_registry_data is None:
            print(
                "Error: --skit-group-template-source requires --skit-group-registry",
                file=sys.stderr,
            )
            return 1
        skit_group_template_source_data = load_ymmp(args.skit_group_template_source)
        print(f"skit_group_template_source: {args.skit_group_template_source}")

    # --- row-range annotation (--csv) ---
    ir_data = load_ir(args.ir_json)

    if getattr(args, "csv", None):
        from src.pipeline.row_range import annotate_row_range
        csv_rows = _load_csv_rows(args.csv)
        annot = annotate_row_range(ir_data, csv_rows, force=True)
        print(f"row-range: {annot.matched}/{len(ir_data.get('utterances', []))} matched")
        if annot.unmatched_utterances:
            for idx in annot.unmatched_utterances:
                print(f"  Warning: utterance {idx} unmatched", file=sys.stderr)
        if annot.uncovered_rows:
            print(f"  Warning: {len(annot.uncovered_rows)} CSV rows uncovered",
                  file=sys.stderr)
        if annot.unmatched_utterances or annot.uncovered_rows:
            print("\nRow-range annotation FAILED", file=sys.stderr)
            return 1

    # --- quality gate (pre-patch) ---
    from src.pipeline.ir_validate import validate_ir
    known_labels = _get_known_face_labels(face_map) if face_map else None
    char_face = _get_char_face_map(face_map) if face_map else None
    known_slots = set(slot_map) if slot_map else None
    known_overlays = set(overlay_map) if overlay_map else None
    known_se = set(se_map) if se_map else None
    known_motion_keys: set[str] = set()
    if motion_map:
        known_motion_keys.update(motion_map.keys())
    if tachie_motion_effects_map:
        known_motion_keys.update(tachie_motion_effects_map.keys())
    known_motion_labels = known_motion_keys or None
    known_group_motion_labels = set(group_motion_map) if group_motion_map else None
    prompt_face_labels, prompt_doc_path = _load_prompt_face_contract(
        getattr(args, "prompt_doc", None)
    )
    if prompt_doc_path and prompt_face_labels:
        print(
            f"prompt face contract: {prompt_doc_path}"
            f" ({len(prompt_face_labels)} labels)"
        )

    vr = validate_ir(
        ir_data,
        known_labels,
        char_face_map=char_face,
        known_slot_labels=known_slots,
        known_overlay_labels=known_overlays,
        known_se_labels=known_se,
        known_motion_labels=known_motion_labels,
        known_group_motion_labels=known_group_motion_labels,
        known_skit_group_motion_labels=known_skit_group_motion_labels,
        strict_skit_group_intents=getattr(args, "strict_skit_group_intents", False),
        char_default_slots=char_default_slots or None,
        prompt_face_labels=prompt_face_labels,
    )
    _print_validation(vr)
    if vr.has_errors:
        print(f"\nValidation FAILED ({len(vr.errors)} errors). Patch aborted.",
              file=sys.stderr)
        return 1

    # --- patch ---
    ymmp_data = load_ymmp(args.production_ymmp)
    fmt = getattr(args, "format", "text")

    skit_audit_result = None
    if getattr(args, "skit_group_registry", None) and skit_group_template_source_data is None:
        skit_audit_result = _run_skit_group_audit(
            ymmp_data,
            ir_data,
            args.skit_group_registry,
        )
        if fmt == "json":
            if skit_audit_result.status == "error":
                print(json.dumps({
                    "success": False,
                    "error": "skit_group_preflight_failed",
                    "skit_audit": _skit_audit_json_summary(skit_audit_result),
                }, ensure_ascii=False))
                return 1
        else:
            _print_skit_group_audit(skit_audit_result)
            if skit_audit_result.status == "error":
                print("\nSkit group preflight FAILED. Patch aborted.", file=sys.stderr)
                return 1

    result = patch_ymmp(
        ymmp_data,
        ir_data,
        face_map,
        bg_map,
        slot_map=slot_map,
        char_default_slots=char_default_slots or None,
        overlay_map=overlay_map,
        se_map=se_map,
        timeline_profile=getattr(args, "timeline_profile", None),
        motion_map=motion_map or None,
        transition_map=transition_map or None,
        bg_anim_map=bg_anim_map or None,
        group_motion_map=group_motion_map or None,
        timeline_contract_path=getattr(args, "timeline_contract", None),
        tachie_motion_effects_map=tachie_motion_effects_map,
        face_map_bundle=face_map_bundle,
        char_default_bodies=char_default_bodies,
        skit_group_registry=skit_group_registry_data,
        skit_group_template_source=skit_group_template_source_data,
        skit_group_compact_review=getattr(args, "skit_group_compact_review", False),
        skit_group_review_spacing=getattr(args, "skit_group_review_spacing", 240),
    )

    if fmt != "json":
        print(f"\nFace changes: {result.face_changes}")
        print(f"Slot changes: {result.slot_changes}")
        print(f"Overlay changes: {result.overlay_changes}")
        print(f"SE insertions: {result.se_plans}")
        if result.motion_changes or result.transition_changes or result.bg_anim_changes:
            print(
                f"Timeline adapter: motion={result.motion_changes}, "
                f"transition={result.transition_changes}, bg_anim={result.bg_anim_changes}"
            )
        if result.group_motion_changes:
            print(f"Group motion writes: {result.group_motion_changes}")
        if result.tachie_syncs:
            print(f"Idle face inserts: {result.tachie_syncs}")
        print(f"BG removed: {result.bg_changes}, BG added: {result.bg_additions}")
        print(f"BG anim writes: {result.bg_anim_changes}")
        print(f"Transition VoiceItem writes: {result.transition_changes}")
        print(f"VideoEffects writes (motion): {result.motion_changes}")
        print(f"GroupItem geometry writes: {result.group_motion_changes}")
        print(
            "Skit group placements: "
            f"{result.skit_group_placements} "
            f"(GroupItems inserted: {result.skit_group_item_insertions})"
        )
    for warning in result.warnings:
        print(f"  WARNING: {warning}", file=sys.stderr)

    fatal_warnings = _fatal_face_patch_warnings(result.warnings)
    if fatal_warnings:
        if fmt != "json":
            print(
                f"\nPatch FAILED ({len(fatal_warnings)} blocking issues)."
                " Partial output was not accepted.",
                file=sys.stderr,
            )
        if fmt == "json":
            print(json.dumps({
                "success": False,
                "error": "fatal_warnings",
                "fatal_warnings": fatal_warnings,
                "face_changes": result.face_changes,
                "slot_changes": result.slot_changes,
                "skit_group_placements": result.skit_group_placements,
                "skit_group_item_insertions": result.skit_group_item_insertions,
                "warnings": result.warnings,
                "summary": _apply_production_summary(result),
            }, ensure_ascii=False))
        return 1

    if args.dry_run:
        if fmt == "json":
            payload = {
                "success": True, "dry_run": True,
                "face_changes": result.face_changes,
                "slot_changes": result.slot_changes,
                "overlay_changes": result.overlay_changes,
                "se_plans": result.se_plans,
                "tachie_syncs": result.tachie_syncs,
                "bg_changes": result.bg_changes,
                "bg_additions": result.bg_additions,
                "bg_anim_changes": result.bg_anim_changes,
                "transition_changes": result.transition_changes,
                "motion_changes": result.motion_changes,
                "group_motion_changes": result.group_motion_changes,
                "skit_group_placements": result.skit_group_placements,
                "skit_group_item_insertions": result.skit_group_item_insertions,
                "warnings": result.warnings,
                "summary": _apply_production_summary(result),
            }
            if skit_audit_result is not None:
                payload["skit_audit"] = _skit_audit_json_summary(skit_audit_result)
            print(json.dumps(payload, ensure_ascii=False))
        else:
            print("(dry-run: no file written)")
        return 0

    out_path = args.output
    if not out_path:
        stem = Path(args.production_ymmp).stem
        out_path = str(
            Path(args.production_ymmp).parent / f"{stem}_patched.ymmp"
        )
    openability = save_openable_ymmp(ymmp_data, out_path)
    if fmt == "json":
        payload = {
            "success": True,
            "output": out_path,
            "openability": openability,
            "face_changes": result.face_changes,
            "slot_changes": result.slot_changes,
            "overlay_changes": result.overlay_changes,
            "se_plans": result.se_plans,
            "tachie_syncs": result.tachie_syncs,
            "bg_changes": result.bg_changes,
            "bg_additions": result.bg_additions,
            "bg_anim_changes": result.bg_anim_changes,
            "transition_changes": result.transition_changes,
            "motion_changes": result.motion_changes,
            "group_motion_changes": result.group_motion_changes,
            "skit_group_placements": result.skit_group_placements,
            "skit_group_item_insertions": result.skit_group_item_insertions,
            "warnings": result.warnings,
            "summary": _apply_production_summary(result),
        }
        if skit_audit_result is not None:
            payload["skit_audit"] = _skit_audit_json_summary(skit_audit_result)
        print(json.dumps(payload, ensure_ascii=False))
    else:
        print(f"Written: {out_path}")
    return 0


def _cmd_emit_packaging_brief_template(args: argparse.Namespace) -> int:
    """H-01 空テンプレを stdout または -o に書き出す。"""
    from src.pipeline.packaging_brief_template import emit_json_text, emit_markdown

    fmt = getattr(args, "format", "markdown")
    if fmt not in {"markdown", "json"}:
        raise ValueError(f"unsupported H-01 template format: {fmt}")

    # Guard: schema drift やテンプレ欠落はここで失敗させる。
    text = emit_json_text() if fmt == "json" else emit_markdown()
    out = getattr(args, "output", None)
    if out:
        Path(out).parent.mkdir(parents=True, exist_ok=True)
        Path(out).write_text(text, encoding="utf-8")
        print(f"Written: {out}")
    else:
        sys.stdout.write(text)
    return 0


def _cmd_build_session_manifest(args: argparse.Namespace) -> int:
    """Production session manifest を stdout または -o に書き出す。"""
    from src.pipeline.session_manifest import (
        PATH_KEYS,
        build_session_manifest,
        emit_session_manifest_text,
    )

    paths = {
        key: getattr(args, key, None)
        for key in PATH_KEYS
    }
    manifest = build_session_manifest(video_id=args.video_id, paths=paths)
    text = emit_session_manifest_text(manifest, getattr(args, "format", "markdown"))

    output = getattr(args, "output", None)
    if output:
        out_path = Path(output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text, encoding="utf-8")
        print(f"Written: {out_path}")
    else:
        sys.stdout.write(text)
    return 0


def _cmd_build_dashboard_readiness_ingest(args: argparse.Namespace) -> int:
    """Build a read-only dashboard readiness ingest package."""
    from src.pipeline.dashboard_readiness_ingest import build_dashboard_readiness_ingest_package

    readback = build_dashboard_readiness_ingest_package(
        package_dir=getattr(args, "package"),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"selected_candidate_id: {readback.get('selected_candidate_id')}")
        print(f"transcript_status: {readback.get('transcript_status')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"primary_human_review: {readback.get('primary_human_review')}")
        print(f"next_action: {readback.get('next_action')}")
    return 0


def _cmd_build_yukkuri_benchmark_pack(args: argparse.Namespace) -> int:
    """Build the static, silent six-channel reverse benchmark pack."""
    from src.pipeline.yukkuri_benchmark_reproduction import (
        build_yukkuri_benchmark_pack,
        render_benchmark_pack_text,
    )

    result = build_yukkuri_benchmark_pack(
        registry_path=getattr(args, "registry"),
        output_dir=getattr(args, "output"),
        artifact_id=getattr(args, "artifact_id", None),
    )
    if getattr(args, "format", "text") == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(render_benchmark_pack_text(result), end="")
    return 0 if result.get("status") == "passed" else 1


def _cmd_build_gui_dashboard_panel(args: argparse.Namespace) -> int:
    """Build a read-only static GUI dashboard panel package."""
    from src.pipeline.gui_dashboard_panel import build_gui_dashboard_panel_package

    readback = build_gui_dashboard_panel_package(
        package_dir=getattr(args, "package"),
        ingest_dir=getattr(args, "ingest_dir", None),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"selected_candidate_id: {readback.get('selected_candidate_id')}")
        print(f"transcript_status: {readback.get('transcript_status')}")
        print(f"validation_noise_status: {readback.get('validation_noise_status')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"primary_human_review: {readback.get('primary_human_review')}")
        print(f"source_artifact_index: {readback.get('source_artifact_index')}")
        print(f"next_action: {readback.get('next_action')}")
    return 0


def _cmd_build_yymm4_import_preview_pack(args: argparse.Namespace) -> int:
    """Build a local/offline YMM4 import preview pack."""
    from src.pipeline.yymm4_import_preview_pack import build_yymm4_import_preview_pack

    readback = build_yymm4_import_preview_pack(
        package_dir=getattr(args, "package"),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"selected_candidate_id: {readback.get('selected_candidate_id')}")
        print(f"csv_row_count: {readback.get('csv_row_count')}")
        print(f"csv_header_mode: {readback.get('csv_header_mode')}")
        print(f"transcript_status: {readback.get('transcript_status')}")
        print(f"yymm4_import_status: {readback.get('yymm4_import_status')}")
        print(f"validation_noise_status: {readback.get('validation_noise_status')}")
        print(f"thumbnail_context_status: {readback.get('thumbnail_context_status')}")
        print(f"thumbnail_recommended_variant_id: {readback.get('thumbnail_recommended_variant_id')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"primary_human_review: {readback.get('primary_human_review')}")
        print(f"preview_csv: {readback.get('preview_csv')}")
        print(f"next_action: {readback.get('next_action')}")
    return 0


def _cmd_build_thumbnail_visual_proof_pack(args: argparse.Namespace) -> int:
    """Build a local/static thumbnail visual proof pack."""
    from src.pipeline.thumbnail_visual_proof_pack import build_thumbnail_visual_proof_pack

    readback = build_thumbnail_visual_proof_pack(
        package_dir=getattr(args, "package"),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"selected_candidate_id: {readback.get('selected_candidate_id')}")
        print(f"variant_count: {readback.get('variant_count')}")
        print(f"recommended_variant_id: {readback.get('recommended_variant_id')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"primary_human_review: {readback.get('primary_human_review')}")
        print(f"contact_sheet: {readback.get('contact_sheet')}")
        print(f"next_action: {readback.get('next_action')}")
    return 0


def _cmd_build_surface_alignment_pack(args: argparse.Namespace) -> int:
    """Build a local/offline surface alignment pack."""
    from src.pipeline.surface_alignment_pack import build_surface_alignment_pack

    readback = build_surface_alignment_pack(
        package_dir=getattr(args, "package"),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"selected_candidate_id: {readback.get('selected_candidate_id')}")
        print(f"gui_panel_status: {readback.get('gui_panel_status')}")
        print(f"import_preview_status: {readback.get('import_preview_status')}")
        print(f"thumbnail_proof_status: {readback.get('thumbnail_proof_status')}")
        print(f"source_crosswalk_status: {readback.get('source_crosswalk_status')}")
        print(f"boundary_consistency_status: {readback.get('boundary_consistency_status')}")
        print(f"next_action_consistency_status: {readback.get('next_action_consistency_status')}")
        print(f"mismatches_found: {readback.get('mismatches_found')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"primary_human_review: {readback.get('primary_human_review')}")
        print(f"next_action: {readback.get('next_action')}")
    return 0


def _cmd_build_surface_reviewer_packet(args: argparse.Namespace) -> int:
    """Build a repaired local reviewer packet from surface alignment outputs."""
    from src.pipeline.surface_alignment_reviewer_packet import build_surface_alignment_reviewer_packet

    readback = build_surface_alignment_reviewer_packet(
        package_dir=getattr(args, "package"),
        alignment_dir=getattr(args, "alignment_dir", None),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"selected_candidate_id: {readback.get('selected_candidate_id')}")
        print(f"reviewer_packet_status: {readback.get('reviewer_packet_status')}")
        print(f"gui_panel_status: {readback.get('gui_panel_status')}")
        print(f"import_preview_status: {readback.get('import_preview_status')}")
        print(f"thumbnail_proof_status: {readback.get('thumbnail_proof_status')}")
        print(f"boundary_consistency_status: {readback.get('boundary_consistency_status')}")
        print(f"next_action_consistency_status: {readback.get('next_action_consistency_status')}")
        print(f"source_crosswalk_status: {readback.get('source_crosswalk_status')}")
        print(f"prior_mismatch_count: {readback.get('prior_mismatch_count')}")
        print(f"resolved_mismatch_count: {readback.get('resolved_mismatch_count')}")
        print(f"accepted_nonblocking_mismatch_count: {readback.get('accepted_nonblocking_mismatch_count')}")
        print(f"still_open_mismatch_count: {readback.get('still_open_mismatch_count')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"primary_human_review: {readback.get('primary_human_review')}")
        print(f"next_action: {readback.get('next_action')}")
    return 0


def _cmd_build_focused_review_brief(args: argparse.Namespace) -> int:
    """Build a focused dark-mode review brief from the surface reviewer packet."""
    from src.pipeline.focused_review_brief import build_focused_review_brief

    readback = build_focused_review_brief(
        package_dir=getattr(args, "package"),
        reviewer_packet_dir=getattr(args, "reviewer_packet_dir", None),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"primary_question: {readback.get('primary_question')}")
        print(f"top_summary_length: {readback.get('top_summary_length')}")
        print(f"decision_cards: {readback.get('decision_cards')}")
        print(f"evidence_cards: {readback.get('evidence_cards')}")
        print(f"external_dependency_status: {readback.get('external_dependency_status')}")
        print(f"white_background_status: {readback.get('white_background_status')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"primary_human_review: {readback.get('primary_human_review')}")
        print(f"markdown_fallback: {readback.get('markdown_fallback')}")
        print(f"next_action: {readback.get('next_action')}")
    return 0


def _cmd_build_review_cockpit_compact(args: argparse.Namespace) -> int:
    """Build a compact dark review cockpit from focused and source review records."""
    from src.pipeline.review_cockpit_compact import build_review_cockpit_compact

    readback = build_review_cockpit_compact(
        package_dir=getattr(args, "package"),
        focused_brief_dir=getattr(args, "focused_brief_dir", None),
        reviewer_packet_dir=getattr(args, "reviewer_packet_dir", None),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"primary_decision: {readback.get('primary_decision')}")
        print(f"decision_options: {readback.get('decision_options')}")
        print(f"surface_status_count: {readback.get('surface_status_count')}")
        print(f"primary_section_count: {readback.get('primary_section_count')}")
        print(f"visible_card_count: {readback.get('visible_card_count')}")
        print(f"layout_bloat_status: {readback.get('layout_bloat_status')}")
        print(f"source_record_policy: {readback.get('source_record_policy')}")
        print(f"external_dependency_status: {readback.get('external_dependency_status')}")
        print(f"white_background_status: {readback.get('white_background_status')}")
        print(f"temporary_review_copy_status: {readback.get('temporary_review_copy_status')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"primary_human_review: {readback.get('primary_human_review')}")
        print(f"markdown_fallback: {readback.get('markdown_fallback')}")
        print(f"launcher_command: {readback.get('launcher_command')}")
        print(f"next_action: {readback.get('next_action')}")
    return 0


def _cmd_build_review_layout_research(args: argparse.Namespace) -> int:
    """Build the episode 002 layout research and wireframe benchmark packet."""
    from src.pipeline.review_layout_research import build_review_layout_research

    readback = build_review_layout_research(
        package_dir=getattr(args, "package"),
        cockpit_dir=getattr(args, "cockpit_dir", None),
        focused_brief_dir=getattr(args, "focused_brief_dir", None),
        reviewer_packet_dir=getattr(args, "reviewer_packet_dir", None),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"selected_candidate: {readback.get('selected_candidate')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"primary_human_review: {readback.get('primary_human_review')}")
        print(f"candidate_wireframes: {readback.get('candidate_wireframes')}")
        print(f"final_recommendation: {readback.get('final_recommendation')}")
        print(f"launcher_command: {readback.get('launcher_command')}")
        print(f"next_action: {readback.get('next_action')}")
    return 0


def _cmd_build_guided_decision_flow_prototype(args: argparse.Namespace) -> int:
    """Build the episode 002 guided start-to-decision flow prototype."""
    from src.pipeline.guided_decision_flow_prototype import build_guided_decision_flow_prototype

    readback = build_guided_decision_flow_prototype(
        package_dir=getattr(args, "package"),
        layout_research_dir=getattr(args, "layout_research_dir", None),
        cockpit_dir=getattr(args, "cockpit_dir", None),
        reviewer_packet_dir=getattr(args, "reviewer_packet_dir", None),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
        explicit_yymm4_observation=bool(getattr(args, "explicit_yymm4_observation", False)),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"primary_user_question: {readback.get('primary_user_question')}")
        print(f"default_recommendation: {readback.get('default_recommendation')}")
        print(f"exactly_one_recommendation: {readback.get('exactly_one_recommendation')}")
        print(f"source_records_secondary: {readback.get('source_records_secondary')}")
        print(f"gate_integrity_status: {readback.get('gate_integrity_status')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"primary_human_review: {readback.get('primary_human_review')}")
        print(f"recommendation_engine_readback: {readback.get('recommendation_engine_readback')}")
        print(f"markdown_fallback: {readback.get('markdown_fallback')}")
        print(f"launcher_command: {readback.get('launcher_command')}")
        print(f"next_action: {readback.get('next_action')}")
    return 0


def _cmd_build_review_layout_second_pass(args: argparse.Namespace) -> int:
    """Build the episode 002 second-pass layout benchmark."""
    from src.pipeline.review_layout_second_pass import build_review_layout_second_pass

    readback = build_review_layout_second_pass(
        package_dir=getattr(args, "package"),
        guided_flow_dir=getattr(args, "guided_flow_dir", None),
        layout_research_dir=getattr(args, "layout_research_dir", None),
        cockpit_dir=getattr(args, "cockpit_dir", None),
        reviewer_packet_dir=getattr(args, "reviewer_packet_dir", None),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"selected_candidate: {readback.get('selected_candidate')}")
        print(f"candidate_count: {readback.get('checks', {}).get('candidate_count')}")
        print(f"split_view_panes_present: {readback.get('checks', {}).get('split_view_panes_present')}")
        print(f"evidence_not_generic_drawer: {readback.get('checks', {}).get('evidence_not_generic_drawer')}")
        print(f"card_bloat_risk_classified: {readback.get('checks', {}).get('card_bloat_risk_classified')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"primary_human_review: {readback.get('primary_human_review')}")
        print(f"candidate_wireframes: {readback.get('candidate_wireframes')}")
        print(f"final_recommendation: {readback.get('final_recommendation')}")
        print(f"launcher_command: {readback.get('launcher_command')}")
        print(f"next_action: {readback.get('next_action')}")
    return 0


def _cmd_build_split_view_decision_evidence_prototype(args: argparse.Namespace) -> int:
    """Build the episode 002 split-view decision/evidence prototype."""
    from src.pipeline.split_view_decision_evidence_prototype import (
        build_split_view_decision_evidence_prototype,
    )

    readback = build_split_view_decision_evidence_prototype(
        package_dir=getattr(args, "package"),
        second_pass_dir=getattr(args, "second_pass_dir", None),
        guided_flow_dir=getattr(args, "guided_flow_dir", None),
        cockpit_dir=getattr(args, "cockpit_dir", None),
        reviewer_packet_dir=getattr(args, "reviewer_packet_dir", None),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
        explicit_yymm4_observation=bool(getattr(args, "explicit_yymm4_observation", False)),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"selected_candidate: {readback.get('selected_candidate')}")
        print(f"primary_recommendation: {readback.get('primary_recommendation')}")
        print(f"fallback_hold_status: {readback.get('fallback_hold_status')}")
        print(f"evidence_visible_without_drawer: {readback.get('evidence_visible_without_drawer')}")
        print(f"right_pane_summary: {readback.get('right_pane_summary')}")
        print(f"source_records_secondary: {readback.get('source_records_secondary')}")
        print(f"gate_text_bounded: {readback.get('gate_text_bounded')}")
        print(f"internal_artifact_ids_in_left_primary_copy: {readback.get('internal_artifact_ids_in_left_primary_copy')}")
        print(f"card_grid_as_primary_structure: {readback.get('card_grid_as_primary_structure')}")
        print(f"split_view_structure_status: {readback.get('split_view_structure_status')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"primary_human_review: {readback.get('primary_human_review')}")
        print(f"recommendation_readback: {readback.get('recommendation_readback')}")
        print(f"evidence_pane_readback: {readback.get('evidence_pane_readback')}")
        print(f"markdown_fallback: {readback.get('markdown_fallback')}")
        print(f"launcher_command: {readback.get('launcher_command')}")
        print(f"next_action: {readback.get('next_action')}")
    return 0


def _cmd_build_review_console_redesign_prototype(args: argparse.Namespace) -> int:
    """Build the episode 002 review judgment console redesign prototype."""
    from src.pipeline.review_console_redesign_prototype import (
        build_review_console_redesign_prototype,
    )

    readback = build_review_console_redesign_prototype(
        package_dir=getattr(args, "package"),
        current_split_view_dir=getattr(args, "current_split_view_dir", None),
        second_pass_dir=getattr(args, "second_pass_dir", None),
        guided_flow_dir=getattr(args, "guided_flow_dir", None),
        cockpit_dir=getattr(args, "cockpit_dir", None),
        reviewer_packet_dir=getattr(args, "reviewer_packet_dir", None),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
        explicit_yymm4_observation=bool(getattr(args, "explicit_yymm4_observation", False)),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"primary_decision: {readback.get('primary_decision')}")
        print(f"primary_artifact: {readback.get('primary_artifact')}")
        print(f"critical_issue: {readback.get('critical_issue')}")
        print(f"primary_recommendation: {readback.get('primary_recommendation')}")
        print(f"initial_visible_text_reduction: {readback.get('initial_visible_text_reduction')}")
        print(f"same_shape_card_grid_primary: {readback.get('same_shape_card_grid_primary')}")
        print(f"evidence_visible_outside_drawer: {readback.get('evidence_visible_outside_drawer')}")
        print(f"detail_drawer_role: {readback.get('detail_drawer_role')}")
        print(f"gate_text_bounded: {readback.get('gate_text_bounded')}")
        print(f"source_records_secondary: {readback.get('source_records_secondary')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"primary_human_review: {readback.get('primary_human_review')}")
        print(f"screen_audit: {readback.get('screen_audit')}")
        print(f"layout_metrics: {readback.get('layout_metrics')}")
        print(f"launcher_or_open_command: {readback.get('launcher_or_open_command')}")
        print(f"next_action: {readback.get('next_action')}")
    return 0


def _cmd_build_primary_artifact_review_console(args: argparse.Namespace) -> int:
    """Build the episode 002 primary-artifact review console."""
    from src.pipeline.primary_artifact_review_console import (
        build_primary_artifact_review_console,
    )

    readback = build_primary_artifact_review_console(
        package_dir=getattr(args, "package"),
        current_console_dir=getattr(args, "current_console_dir", None),
        second_pass_dir=getattr(args, "second_pass_dir", None),
        guided_flow_dir=getattr(args, "guided_flow_dir", None),
        cockpit_dir=getattr(args, "cockpit_dir", None),
        reviewer_packet_dir=getattr(args, "reviewer_packet_dir", None),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
        explicit_yymm4_observation=bool(getattr(args, "explicit_yymm4_observation", False)),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"primary_decision: {readback.get('primary_decision')}")
        print(f"primary_artifact: {readback.get('primary_artifact')}")
        print(f"critical_issue: {readback.get('critical_issue')}")
        print(f"primary_recommendation: {readback.get('primary_recommendation')}")
        print(f"main_surface_type: {readback.get('main_surface_type')}")
        print(f"before_after_representation: {readback.get('before_after_representation')}")
        print(f"metric_as_primary_focus: {readback.get('metric_as_primary_focus')}")
        print(f"same_shape_card_grid_primary: {readback.get('same_shape_card_grid_primary')}")
        print(f"explanatory_cards_in_main_surface: {readback.get('explanatory_cards_in_main_surface')}")
        print(f"evidence_front_stage_card_row: {readback.get('evidence_front_stage_card_row')}")
        print(f"evidence_visible_outside_drawer: {readback.get('evidence_visible_outside_drawer')}")
        print(f"detail_drawer_role: {readback.get('detail_drawer_role')}")
        print(f"gate_text_bounded: {readback.get('gate_text_bounded')}")
        print(f"source_records_secondary: {readback.get('source_records_secondary')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"primary_human_review: {readback.get('primary_human_review')}")
        print(f"primary_artifact_readback: {readback.get('primary_artifact_readback')}")
        print(f"visual_comparison_readback: {readback.get('visual_comparison_readback')}")
        print(f"launcher_or_open_command: {readback.get('launcher_or_open_command')}")
        print(f"next_action: {readback.get('next_action')}")
    return 0


def _cmd_build_japanese_graphic_review_console(args: argparse.Namespace) -> int:
    """Build the episode 002 Japanese graphical review console."""
    from src.pipeline.japanese_graphic_review_console import (
        build_japanese_graphic_review_console,
    )

    readback = build_japanese_graphic_review_console(
        package_dir=getattr(args, "package"),
        current_console_dir=getattr(args, "current_console_dir", None),
        second_pass_dir=getattr(args, "second_pass_dir", None),
        guided_flow_dir=getattr(args, "guided_flow_dir", None),
        cockpit_dir=getattr(args, "cockpit_dir", None),
        reviewer_packet_dir=getattr(args, "reviewer_packet_dir", None),
        lane_map_path=getattr(args, "lane_map_path", None),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
        explicit_yymm4_observation=bool(getattr(args, "explicit_yymm4_observation", False)),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"primary_decision: {readback.get('primary_decision')}")
        print(f"primary_artifact: {readback.get('primary_artifact')}")
        print(f"critical_issue: {readback.get('critical_issue')}")
        print(f"primary_recommendation: {readback.get('primary_recommendation')}")
        print(f"operational_controls: {readback.get('operational_controls')}")
        print(f"main_surface_type: {readback.get('main_surface_type')}")
        print(f"graphical_elements: {readback.get('graphical_elements')}")
        print(f"primary_ui_language: {readback.get('primary_ui_language')}")
        print(f"english_primary_headings: {readback.get('english_primary_headings')}")
        print(f"free_text_role: {readback.get('free_text_role')}")
        print(f"same_shape_card_grid_primary: {readback.get('same_shape_card_grid_primary')}")
        print(f"explanatory_cards_in_main_surface: {readback.get('explanatory_cards_in_main_surface')}")
        print(f"evidence_front_stage_card_row: {readback.get('evidence_front_stage_card_row')}")
        print(f"evidence_visible_outside_drawer: {readback.get('evidence_visible_outside_drawer')}")
        print(f"detail_drawer_role: {readback.get('detail_drawer_role')}")
        print(f"gate_text_bounded: {readback.get('gate_text_bounded')}")
        print(f"project_lanes_recorded: {readback.get('project_lanes_recorded')}")
        print(f"stop_rule_recorded: {readback.get('stop_rule_recorded')}")
        print(f"source_records_secondary: {readback.get('source_records_secondary')}")
        print(f"internal_artifact_ids_in_primary_copy: {readback.get('internal_artifact_ids_in_primary_copy')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"primary_human_review: {readback.get('primary_human_review')}")
        print(f"graphic_surface_readback: {readback.get('graphic_surface_readback')}")
        print(f"japanese_copy_readback: {readback.get('japanese_copy_readback')}")
        print(f"layout_metrics: {readback.get('layout_metrics')}")
        print(f"launcher_or_open_command: {readback.get('launcher_or_open_command')}")
        print(f"next_action: {readback.get('next_action')}")
    return 0


def _cmd_build_output_video_layer_proof(args: argparse.Namespace) -> int:
    """Build the episode 002 output/video layer proof package."""
    from src.pipeline.output_video_layer_proof import (
        build_output_video_layer_proof,
    )

    readback = build_output_video_layer_proof(
        package_dir=getattr(args, "package"),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"primary_review_file: {readback.get('primary_review_file')}")
        print(f"scene_count: {readback.get('scene_count')}")
        print(f"timeline_source: {readback.get('timeline_source')}")
        print(f"draft_csv_used: {readback.get('draft_csv_used')}")
        print(f"real_transcript_status: {readback.get('real_transcript_status')}")
        print(f"yymm4_status: {readback.get('yymm4_status')}")
        print(f"missing_feature_count: {readback.get('missing_feature_count')}")
        print(f"buildable_local_count: {readback.get('buildable_local_count')}")
        print(f"blocked_by_real_input_count: {readback.get('blocked_by_real_input_count')}")
        print(f"blocked_by_yymm4_gate_count: {readback.get('blocked_by_yymm4_gate_count')}")
        print(f"blocked_by_public_rights_count: {readback.get('blocked_by_public_rights_count')}")
        print(f"gui_lane_files_touched: {readback.get('gui_lane_files_touched')}")
        print(f"shared_docs_touched: {readback.get('shared_docs_touched')}")
        print(f"full_pytest_run: {readback.get('full_pytest_run')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"launcher_or_open_command: {readback.get('launcher_or_open_command')}")
        print(f"next_action: {readback.get('next_action')}")
    return 0


def _cmd_build_output_template_readiness_pack(args: argparse.Namespace) -> int:
    """Build the episode 002 output template readiness package."""
    from src.pipeline.output_template_readiness_pack import (
        build_output_template_readiness_pack,
    )

    readback = build_output_template_readiness_pack(
        package_dir=getattr(args, "package"),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"primary_review_file: {readback.get('primary_review_file')}")
        print(f"scene_count: {readback.get('scene_count')}")
        print(f"timing_map_status: {readback.get('timing_map_status')}")
        print(f"voice_mapping_status: {readback.get('voice_mapping_status')}")
        print(f"visual_template_count: {readback.get('visual_template_count')}")
        print(f"citation_overlay_status: {readback.get('citation_overlay_status')}")
        print(f"thumbnail_transfer_status: {readback.get('thumbnail_transfer_status')}")
        print(f"previous_buildable_gap_count: {readback.get('previous_buildable_gap_count')}")
        print(f"buildable_gap_closed_count: {readback.get('buildable_gap_closed_count')}")
        print(f"buildable_gap_partial_count: {readback.get('buildable_gap_partial_count')}")
        print(f"blocked_by_real_input_count: {readback.get('blocked_by_real_input_count')}")
        print(f"blocked_by_yymm4_gate_count: {readback.get('blocked_by_yymm4_gate_count')}")
        print(f"blocked_by_public_rights_count: {readback.get('blocked_by_public_rights_count')}")
        print(f"gui_lane_files_touched: {readback.get('gui_lane_files_touched')}")
        print(f"shared_docs_touched: {readback.get('shared_docs_touched')}")
        print(f"full_pytest_run: {readback.get('full_pytest_run')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"launcher_or_open_command: {readback.get('launcher_or_open_command')}")
        print(f"next_action: {readback.get('next_action')}")
    return 0


def _cmd_build_real_input_intake_readiness_pack(args: argparse.Namespace) -> int:
    """Build the episode 002 real input intake readiness package."""
    from src.pipeline.real_input_intake_readiness_pack import (
        build_real_input_intake_readiness_pack,
    )

    readback = build_real_input_intake_readiness_pack(
        package_dir=getattr(args, "package"),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"primary_review_file: {readback.get('primary_review_file')}")
        print(f"input_contract_status: {readback.get('input_contract_status')}")
        print(f"transcript_template_status: {readback.get('transcript_template_status')}")
        print(f"provenance_template_status: {readback.get('provenance_template_status')}")
        print(f"dropzone_status: {readback.get('dropzone_status')}")
        print(f"replacement_plan_status: {readback.get('replacement_plan_status')}")
        print(f"invented_real_content: {readback.get('invented_real_content')}")
        print(f"rights_acceptance_claimed: {readback.get('rights_acceptance_claimed')}")
        print(f"gui_lane_files_touched: {readback.get('gui_lane_files_touched')}")
        print(f"output_template_files_touched: {readback.get('output_template_files_touched')}")
        print(f"thread_registry_updated: {readback.get('thread_registry_updated')}")
        print(f"shared_docs_touched: {readback.get('shared_docs_touched')}")
        print(f"full_pytest_run: {readback.get('full_pytest_run')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"launcher_or_open_command: {readback.get('launcher_or_open_command')}")
        print(f"next_action: {readback.get('next_action')}")
    return 0


def _cmd_build_real_input_replacement_readiness_pack(args: argparse.Namespace) -> int:
    """Build the episode 002 real input replacement readiness package."""
    from src.pipeline.real_input_replacement_readiness_pack import (
        build_real_input_replacement_readiness_pack,
    )

    readback = build_real_input_replacement_readiness_pack(
        package_dir=getattr(args, "package"),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"primary_review_file: {readback.get('primary_review_file')}")
        print(f"episode_id: {readback.get('episode_id')}")
        print(f"package_type: {readback.get('package_type')}")
        print(f"source_episode_pack_reference: {readback.get('source_episode_pack_reference')}")
        print(f"placeholder_state: {readback.get('placeholder_state')}")
        print(f"required_local_input_count: {readback.get('required_local_input_count')}")
        print(f"candidate_input_count: {readback.get('candidate_input_count')}")
        print(f"actual_real_input_replaced: {readback.get('actual_real_input_replaced')}")
        print(f"live_fetch_performed: {readback.get('live_fetch_performed')}")
        print(f"external_media_downloaded: {readback.get('external_media_downloaded')}")
        print(f"actual_ymm4_imported: {readback.get('actual_ymm4_imported')}")
        print(f"rendered_video_created: {readback.get('rendered_video_created')}")
        print(f"ymmp_file_created: {readback.get('ymmp_file_created')}")
        print(f"rights_approved: {readback.get('rights_approved')}")
        print(f"public_ready: {readback.get('public_ready')}")
        print(f"next_gate: {readback.get('next_gate')}")
        print(f"full_pytest_run: {readback.get('full_pytest_run')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"launcher_or_open_command: {readback.get('launcher_or_open_command')}")
    return 0


def _cmd_build_editing_operations_readiness_pack(args: argparse.Namespace) -> int:
    """Build the episode 002 editing operations readiness package."""
    from src.pipeline.editing_operations_readiness_pack import (
        build_editing_operations_readiness_pack,
    )

    readback = build_editing_operations_readiness_pack(
        package_dir=getattr(args, "package"),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"primary_review_file: {readback.get('primary_review_file')}")
        print(f"operation_count: {readback.get('operation_count')}")
        print(f"scene_count: {readback.get('scene_count')}")
        print(f"timing_model_status: {readback.get('timing_model_status')}")
        print(f"voice_subtitle_operation_status: {readback.get('voice_subtitle_operation_status')}")
        print(f"visual_slot_map_status: {readback.get('visual_slot_map_status')}")
        print(f"yymm4_protocol_status: {readback.get('yymm4_protocol_status')}")
        print(f"yymm4_readback_schema_status: {readback.get('yymm4_readback_schema_status')}")
        print(f"invented_real_content: {readback.get('invented_real_content')}")
        print(f"actual_yymm4_import: {readback.get('actual_yymm4_import')}")
        print(f"gui_lane_files_touched: {readback.get('gui_lane_files_touched')}")
        print(f"output_template_files_touched: {readback.get('output_template_files_touched')}")
        print(f"input_intake_files_touched: {readback.get('input_intake_files_touched')}")
        print(f"thread_registry_updated: {readback.get('thread_registry_updated')}")
        print(f"shared_docs_touched: {readback.get('shared_docs_touched')}")
        print(f"full_pytest_run: {readback.get('full_pytest_run')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"launcher_or_open_command: {readback.get('launcher_or_open_command')}")
        print(f"next_action: {readback.get('next_action')}")
    return 0


def _cmd_build_local_edit_slice_execution_pack(args: argparse.Namespace) -> int:
    """Build the episode 002 local edit-slice execution package."""
    from src.pipeline.local_edit_slice_execution_pack import (
        build_local_edit_slice_execution_pack,
    )

    readback = build_local_edit_slice_execution_pack(
        package_dir=getattr(args, "package"),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"primary_review_file: {readback.get('primary_review_file')}")
        print(f"queue_operation_count: {readback.get('queue_operation_count')}")
        print(f"scene_count: {readback.get('scene_count')}")
        print(f"blocked_operation_count: {readback.get('blocked_operation_count')}")
        print(f"gates_closed: {readback.get('gates_closed')}")
        print(f"actual_yymm4_import: {readback.get('actual_yymm4_import')}")
        print(f"real_input_replacement_executed: {readback.get('real_input_replacement_executed')}")
        print(f"public_ready: {readback.get('public_ready')}")
        print(f"thread_registry_updated: {readback.get('thread_registry_updated')}")
        print(f"shared_docs_touched: {readback.get('shared_docs_touched')}")
        print(f"full_pytest_run: {readback.get('full_pytest_run')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"launcher_or_open_command: {readback.get('launcher_or_open_command')}")
        print(f"next_action: {readback.get('next_action')}")
    return 0


def _cmd_build_ymm4_import_ready_pack(args: argparse.Namespace) -> int:
    """Build the episode 002 YMM4 import-ready edit package."""
    from src.pipeline.ymm4_import_ready_pack import (
        build_ymm4_import_ready_pack,
    )

    readback = build_ymm4_import_ready_pack(
        package_dir=getattr(args, "package"),
        yymm4_character_profile=getattr(args, "ymm4_character_profile"),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"primary_review_file: {readback.get('primary_review_file')}")
        print(f"queue_count: {readback.get('queue_count')}")
        print(f"scene_count: {readback.get('scene_count')}")
        print(f"cue_count: {readback.get('cue_count')}")
        print(f"ymm4_import_state: {readback.get('ymm4_import_state')}")
        print(f"canonical_source_csv: {readback.get('canonical_source_csv')}")
        print(f"primary_import_csv: {readback.get('primary_import_csv')}")
        print(f"selected_yymm4_character_profile: {readback.get('selected_yymm4_character_profile')}")
        print(f"actual_ymm4_imported: {readback.get('actual_ymm4_imported')}")
        print(f"rendered_video_created: {readback.get('rendered_video_created')}")
        print(f"real_input_replaced: {readback.get('real_input_replaced')}")
        print(f"rights_approved: {readback.get('rights_approved')}")
        print(f"public_ready: {readback.get('public_ready')}")
        print(f"gates_closed: {readback.get('gates_closed')}")
        print(f"full_pytest_run: {readback.get('full_pytest_run')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"launcher_or_open_command: {readback.get('launcher_or_open_command')}")
        print(f"next_action: {readback.get('next_action')}")
    return 0


def _cmd_build_ymm4_observation_readback_pack(args: argparse.Namespace) -> int:
    """Build the episode 002 YMM4 observation readback package."""
    from src.pipeline.ymm4_observation_readback_pack import (
        build_ymm4_observation_readback_pack,
    )

    readback = build_ymm4_observation_readback_pack(
        package_dir=getattr(args, "package"),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
        observation_receipt=getattr(args, "observation_receipt", None),
        observation_blocker=getattr(args, "observation_blocker", None),
    )
    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(readback, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {readback.get('output_dir')}")
        print(f"status: {readback.get('status')}")
        print(f"validation_status: {readback.get('validation_status')}")
        print(f"primary_review_file: {readback.get('primary_review_file')}")
        print(f"observation_mode: {readback.get('observation_mode')}")
        print(f"actual_ymm4_import_attempted: {readback.get('actual_ymm4_import_attempted')}")
        print(f"actual_ymm4_imported: {readback.get('actual_ymm4_imported')}")
        print(f"cue_count_expected: {readback.get('cue_count_expected')}")
        print(f"cue_count_observed: {readback.get('cue_count_observed')}")
        print(f"voice_item_observed: {readback.get('voice_item_observed')}")
        print(f"subtitle_item_observed: {readback.get('subtitle_item_observed')}")
        print(f"timing_order_observed: {readback.get('timing_order_observed')}")
        print(
            "responsibility_boundary_observed: "
            f"{readback.get('responsibility_boundary_observed')}"
        )
        print(f"rendered_video_created: {readback.get('rendered_video_created')}")
        print(f"ymmp_file_created: {readback.get('ymmp_file_created')}")
        print(f"production_ymmp_written: {readback.get('production_ymmp_written')}")
        print(f"real_input_replaced: {readback.get('real_input_replaced')}")
        print(f"rights_approved: {readback.get('rights_approved')}")
        print(f"public_ready: {readback.get('public_ready')}")
        print(f"next_gate: {readback.get('next_gate')}")
        print(f"primary_machine_readable: {readback.get('primary_machine_readable')}")
        print(f"launcher_or_open_command: {readback.get('launcher_or_open_command')}")
    return 0


def _cmd_build_ymm4_diagnostic_placeholder_proof(args: argparse.Namespace) -> int:
    """Build the Episode 002 diagnostic-only YMM4 placeholder proof."""
    from src.pipeline.ymm4_diagnostic_placeholder_proof import (
        build_ymm4_diagnostic_placeholder_proof,
    )

    result = build_ymm4_diagnostic_placeholder_proof(
        package_dir=getattr(args, "package"),
        source_ymmp=getattr(args, "source_ymmp"),
        csv_gate_receipt=getattr(args, "csv_gate_receipt"),
        output_dir=getattr(args, "output", None),
        artifact_id=getattr(args, "artifact_id"),
    )
    if getattr(args, "format", "text") == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {result.get('output_dir')}")
        print(f"status: {result.get('status')}")
        print(f"project_path: {result.get('project_path')}")
        print(f"project_commit_disposition: {result.get('project_commit_disposition')}")
        print(f"readback_status: {result.get('readback', {}).get('status')}")
    return 0


def _cmd_build_verified_local_evidence_pilot(args: argparse.Namespace) -> int:
    """Build the Episode 002 verified-local-evidence headless pilot."""
    from src.pipeline.verified_local_evidence_input_pilot import (
        build_verified_local_evidence_input_pilot,
    )

    result = build_verified_local_evidence_input_pilot(
        package_dir=getattr(args, "package"),
        output_dir=getattr(args, "output", None),
    )
    if getattr(args, "format", "text") == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Written: {result.get('output_dir')}")
        print(f"status: {result.get('status')}")
        print(f"cue_count: {result.get('cue_count')}")
        print(f"manual_action_count: {result.get('manual_action_count')}")
        print(f"local_project_target: {result.get('local_project_target')}")
        print(f"render_target: {result.get('render_target')}")
    return 0


def _write_cli_result_json(args: argparse.Namespace, result: dict) -> None:
    """Write Python-owned machine JSON without native-stdout transcoding."""
    raw_path = getattr(args, "result_json", None)
    if not raw_path:
        return
    path = Path(raw_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def _cmd_validate_verified_local_evidence_pilot(args: argparse.Namespace) -> int:
    """Validate the tracked Episode 002 verified-local-evidence pilot."""
    from src.pipeline.verified_local_evidence_input_pilot import (
        validate_verified_local_evidence_input_pilot,
    )

    result = validate_verified_local_evidence_input_pilot(
        pilot_dir=getattr(args, "pilot"),
        package_dir=getattr(args, "package", None),
    )
    _write_cli_result_json(args, result)
    if getattr(args, "format", "text") == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"status: {result.get('status')}")
        print(f"cue_count: {result.get('cue_count')}")
        print(f"failed_checks: {', '.join(result.get('failed_checks', []))}")
    return 0 if result.get("status") == "passed" else 1


def _cmd_generate_verified_local_evidence_project(args: argparse.Namespace) -> int:
    """Generate the ignored local internal-review project."""
    from src.pipeline.verified_local_evidence_input_pilot import (
        generate_verified_local_evidence_project,
    )

    result = generate_verified_local_evidence_project(
        pilot_dir=getattr(args, "pilot"),
        source_ymmp=getattr(args, "source_ymmp"),
        output_ymmp=getattr(args, "output_ymmp", None),
    )
    _write_cli_result_json(args, result)
    if getattr(args, "format", "text") == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"status: {result.get('status')}")
        print(f"project_path: {result.get('project_path')}")
        print(f"readback_path: {result.get('readback_path')}")
    return 0


def _cmd_collect_verified_local_evidence_operator_result(
    args: argparse.Namespace,
) -> int:
    """Collect the local operator project and render result."""
    from src.pipeline.verified_local_evidence_input_pilot import (
        collect_verified_local_evidence_operator_result,
    )

    result = collect_verified_local_evidence_operator_result(
        pilot_dir=getattr(args, "pilot"),
        project_path=getattr(args, "project", None),
        render_path=getattr(args, "render", None),
        output_path=getattr(args, "output", None),
        not_before_utc=getattr(args, "not_before_utc"),
        operator_confirmed_clean=bool(getattr(args, "operator_confirmed_clean")),
        yymm4_product_version=getattr(args, "yymm4_product_version"),
        profile_observation_version=getattr(args, "profile_observation_version"),
        operator_output_setting_note=getattr(
            args, "operator_output_setting_note", ""
        ),
        preserve_existing_success=bool(
            getattr(args, "preserve_existing_success", False)
        ),
    )
    if getattr(args, "format", "text") == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"status: {result.get('status')}")
        print(f"operator_result_path: {result.get('operator_result_path')}")
        if result.get("failed_checks"):
            print(f"failed_checks: {', '.join(result['failed_checks'])}")
    return 0 if result.get("status") == "success" else 1


def _cmd_analyze_notebooklm_audio_transcript(args: argparse.Namespace) -> int:
    """Build tracked and ignored NotebookLM transcript salvage layers."""
    from src.pipeline.notebooklm_audio_transcript import (
        analyze_notebooklm_audio_transcript,
    )

    result = analyze_notebooklm_audio_transcript(
        raw_path=getattr(args, "raw"),
        capture_manifest_path=getattr(args, "capture_manifest"),
        tracked_output_dir=getattr(args, "output"),
        local_output_dir=getattr(args, "local_output", None),
        raw_label=getattr(args, "raw_label", None),
    )
    if getattr(args, "format", "text") == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"status: {result.get('status')}")
        print(f"raw_logical_lines: {result.get('raw_logical_lines')}")
        print(f"mapped_lines: {result.get('mapped_lines')}")
        print(f"duplicate_clusters: {result.get('duplicate_clusters')}")
        print(f"style_findings: {result.get('style_findings')}")
        print(f"asr_candidates: {result.get('asr_candidates')}")
        print(f"anonymous_turns: {result.get('anonymous_turns')}")
        print(f"claim_candidates: {result.get('claim_candidates')}")
        print(f"verified_claims: {result.get('verified_claims')}")
    return 0


def _cmd_init_episode_run(args: argparse.Namespace) -> int:
    """Create the one-video production pack scaffold."""
    from src.pipeline.episode_run_pack import (
        emit_episode_run_pack_text,
        init_episode_run_pack,
    )

    result = init_episode_run_pack(
        episode_id=args.episode_id,
        root=args.root,
        force=bool(getattr(args, "force", False)),
    )
    sys.stdout.write(emit_episode_run_pack_text(result, getattr(args, "format", "text")))
    return 0


def _cmd_episode_run_handoff(args: argparse.Namespace) -> int:
    """Print a self-contained user-facing handoff for an episode run pack."""
    from src.pipeline.episode_run_pack import (
        build_episode_run_handoff,
        emit_episode_run_handoff_text,
    )

    result = build_episode_run_handoff(
        episode_id=args.episode_id,
        root=args.root,
    )
    sys.stdout.write(emit_episode_run_handoff_text(result, getattr(args, "format", "text")))
    return 0


def _cmd_audit_thumbnail_template(args: argparse.Namespace) -> int:
    """YMM4 サムネテンプレの thumb.* slot を read-only 監査する。"""
    from src.pipeline.thumbnail_template import (
        audit_thumbnail_template,
        render_thumbnail_template_audit_text,
    )
    from src.pipeline.ymmp_patch import load_ymmp

    result = audit_thumbnail_template(load_ymmp(args.ymmp))
    if args.format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        sys.stdout.write(render_thumbnail_template_audit_text(result))
    return 0 if result["success"] else 1


def _cmd_patch_thumbnail_template(args: argparse.Namespace) -> int:
    """YMM4 サムネテンプレの thumb.* slot だけを限定 patch する。"""
    from src.pipeline.thumbnail_template import (
        load_thumbnail_patch,
        patch_thumbnail_template,
        render_thumbnail_patch_text,
        verify_thumbnail_patch_readback,
    )
    from src.pipeline.ymmp_openability import save_openable_ymmp
    from src.pipeline.ymmp_patch import load_ymmp

    data = load_ymmp(args.ymmp)
    patch_payload = load_thumbnail_patch(args.patch)
    result = patch_thumbnail_template(data, patch_payload)
    if result["success"] and not args.dry_run:
        if not args.output:
            raise ValueError("patch-thumbnail-template requires -o/--output unless --dry-run is set")
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        result["openability"] = save_openable_ymmp(data, out_path)
        result["output"] = str(out_path)
        file_readback = verify_thumbnail_patch_readback(load_ymmp(out_path), patch_payload)
        result["file_readback"] = file_readback
        if not file_readback["success"]:
            result["success"] = False
            result["status"] = "error"
            result["errors"].extend(file_readback["errors"])
    result["dry_run"] = bool(args.dry_run)

    if args.format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        sys.stdout.write(render_thumbnail_patch_text(result))
        if result["success"] and not args.dry_run:
            print(f"Written: {result['output']}")
    return 0 if result["success"] else 1


def _cmd_score_evidence(args: argparse.Namespace) -> int:
    """H-04: Evidence richness score."""
    from src.pipeline.evidence_score import score_evidence, load_brief

    brief = load_brief(args.brief)
    cat_scores = json.loads(args.scores)
    result = score_evidence(brief, cat_scores)

    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
    else:
        print(f"Evidence Richness Score: {result.total_score}/100 ({result.band})")
        print(f"\nCategory scores:")
        for cat, score in result.category_scores.items():
            print(f"  {cat}: {score}/3")
        if result.warnings:
            print(f"\nWarnings:")
            for w in result.warnings:
                print(f"  {w}")
        if result.recommended_repairs:
            print(f"\nRecommended repairs:")
            for r in result.recommended_repairs:
                print(f"  - {r}")
        if result.best_supports:
            print(f"\nBest supports: {', '.join(result.best_supports)}")
    return 0


def _cmd_score_visual_density(args: argparse.Namespace) -> int:
    """H-03: Visual density score."""
    from src.pipeline.visual_density_score import score_visual_density
    from src.pipeline.evidence_score import load_brief

    brief = load_brief(args.brief)
    cat_scores = json.loads(args.scores)
    result = score_visual_density(brief, cat_scores)

    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
    else:
        print(f"Visual Density Score: {result.total_score}/100 ({result.band})")
        print(f"\nCategory scores:")
        for cat, score in result.category_scores.items():
            print(f"  {cat}: {score}/3")
        if result.warnings:
            print(f"\nWarnings:")
            for w in result.warnings:
                print(f"  {w}")
        if result.recommended_repairs:
            print(f"\nRecommended repairs:")
            for r in result.recommended_repairs:
                print(f"  - {r}")
    return 0


def _cmd_score_thumbnail_s8(args: argparse.Namespace) -> int:
    """Lane E: S-8 thumbnail quality score."""
    payload: dict = {}
    if getattr(args, "payload", None):
        payload = json.loads(args.payload)
    if getattr(args, "payload_file", None):
        payload = json.loads(Path(args.payload_file).read_text(encoding="utf-8"))

    category_scores = json.loads(args.scores)
    result = score_thumbnail_s8(payload, category_scores)

    fmt = getattr(args, "format", "text")
    if fmt == "json":
        print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
    else:
        print(f"Thumbnail S-8 Score: {result.total_score}/100 ({result.band})")
        print("\nCategory scores:")
        for key, score in result.category_scores.items():
            print(f"  {key}: {score}/3")
        if result.warnings:
            print("\nWarnings:")
            for warning in result.warnings:
                print(f"  {warning}")
        if result.recommended_repairs:
            print("\nRecommended repairs:")
            for repair in result.recommended_repairs:
                print(f"  - {repair}")

    # PASS 条件: pass band かつ warning なし
    return 0 if (result.band == "pass" and not result.warnings) else 1


def _cmd_build_episode_video(args: argparse.Namespace) -> int:
    from src.pipeline.episode_video import EpisodeVideoError, run_episode_video

    factory_validation: dict[str, Any] | None = None
    manifest_path: Path
    if args.factory_package:
        from src.pipeline.factory_contract_v2_1 import (
            FactoryContractError,
            build_pre_render_stage_plan,
            validate_factory_package_lifecycle,
        )

        if (
            not args.dry_run
            or args.render
            or args.resume
            or args.force
            or args.run_id is not None
        ):
            print(
                json.dumps(
                    {
                        "status": "failed",
                        "error_code": "factory_package_dry_run_only",
                        "message": (
                            "--factory-package currently permits only --dry-run "
                            "without render, resume, force, or run-id override"
                        ),
                    },
                    ensure_ascii=False,
                    indent=2,
                ),
                file=sys.stderr,
            )
            return 1
        try:
            factory_validation = validate_factory_package_lifecycle(
                repo_root=Path.cwd(),
                descriptor_path=Path(args.factory_package),
                check_live=True,
            )
        except FactoryContractError as exc:
            print(
                json.dumps(
                    exc.as_payload(),
                    ensure_ascii=False,
                    indent=2,
                    sort_keys=True,
                ),
                file=sys.stderr,
            )
            return 1
        lifecycle_state = factory_validation["normalized_lifecycle"]["state"]
        if lifecycle_state in {"package_prepared", "source_project_ready"}:
            try:
                plan = build_pre_render_stage_plan(
                    repo_root=Path.cwd(),
                    descriptor_path=Path(args.factory_package),
                    validation_result=factory_validation,
                )
            except FactoryContractError as exc:
                print(
                    json.dumps(
                        exc.as_payload(),
                        ensure_ascii=False,
                        indent=2,
                        sort_keys=True,
                    ),
                    file=sys.stderr,
                )
                return 1
            print(json.dumps(plan, ensure_ascii=False, indent=2))
            return 0
        manifest_path = Path(
            factory_validation["normalized"]["episode_manifest_path"]
        )
    else:
        manifest_path = Path(args.episode)

    try:
        result = run_episode_video(
            repo_root=Path.cwd(),
            manifest_path=manifest_path,
            render=bool(args.render),
            dry_run=bool(args.dry_run),
            resume=bool(args.resume),
            force=bool(args.force),
            run_id_override=args.run_id,
        )
    except EpisodeVideoError as exc:
        print(
            json.dumps(
                {"status": "failed", "error_code": exc.code, "message": str(exc)},
                ensure_ascii=False,
                indent=2,
            ),
            file=sys.stderr,
        )
        return 1
    if factory_validation is not None:
        expected_identity = factory_validation["normalized"][
            "content_identity_sha256"
        ]
        if result.get("content_identity_sha256") != expected_identity:
            print(
                json.dumps(
                    {
                        "status": "failed",
                        "error_code": "factory_content_identity_mismatch",
                        "message": (
                            "Factory Package v2 content identity differs from "
                            "the existing episode pipeline dry-run"
                        ),
                    },
                    ensure_ascii=False,
                    indent=2,
                ),
                file=sys.stderr,
            )
            return 1
        result["factory_package_validation"] = {
            "schema": factory_validation["schema"],
            "status": factory_validation["status"],
            "package_id": factory_validation["package_id"],
            "descriptor": factory_validation["descriptor"],
            "availability": factory_validation["availability"],
            "source_artifacts_mutated": False,
        }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


def _cmd_validate_factory_package(args: argparse.Namespace) -> int:
    from src.pipeline.factory_contract_v2_1 import (
        FactoryContractError,
        validate_factory_package_lifecycle,
    )

    try:
        result = validate_factory_package_lifecycle(
            repo_root=Path.cwd(),
            descriptor_path=args.package,
            check_live=bool(args.check_live),
            require_lifecycle=args.require_lifecycle,
        )
    except FactoryContractError as exc:
        payload = exc.as_payload()
        if args.factory_format == "json":
            print(
                json.dumps(
                    payload,
                    ensure_ascii=False,
                    indent=2,
                    sort_keys=True,
                ),
                file=sys.stderr,
            )
        else:
            print(
                f"{payload['status']}: {payload['error_code']} "
                f"[{payload['section']} {payload['field_path']}] "
                f"{payload['message']} "
                f"(effect: {payload['consumer_effect']})",
                file=sys.stderr,
            )
        return (
            2
            if exc.code in {"authority_unreadable", "descriptor_path_escape"}
            else 1
        )
    if args.factory_format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        availability = ", ".join(
            f"{row['artifact_class']}={row['status']}"
            for row in result["availability"]
        )
        print(
            f"{result['status']}: {result['package_id']} "
            f"lifecycle={result['normalized_lifecycle']['state']} "
            f"cues={result['normalized']['cue_count']} "
            f"scenes={result['normalized']['scene_count']} "
            f"availability[{availability}]"
        )
    return 0


def _cmd_evaluate_factory_queue(args: argparse.Namespace) -> int:
    from src.pipeline.factory_queue import (
        FactoryQueueError,
        evaluate_factory_queue,
        execute_safe_queue_stages,
    )

    try:
        result = evaluate_factory_queue(
            repo_root=Path.cwd(),
            queue_path=args.queue,
            check_live=bool(args.check_live),
        )
        if args.execute_safe_stages:
            result["safe_stage_execution"] = execute_safe_queue_stages(
                repo_root=Path.cwd(),
                evaluation=result,
            )
    except FactoryQueueError as exc:
        print(
            json.dumps(
                exc.as_payload(),
                ensure_ascii=False,
                indent=2,
                sort_keys=True,
            ),
            file=sys.stderr,
        )
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if result["status"] == "passed" else 1


def _cmd_execute_factory_queue(args: argparse.Namespace) -> int:
    from src.pipeline.factory_queue_executor import (
        FactoryQueueExecutorError,
        execute_factory_queue,
    )

    try:
        result = execute_factory_queue(
            repo_root=Path.cwd(),
            queue_path=args.queue,
            change_set_path=args.change_set,
            authority_path=args.authority_file,
            execute=bool(args.execute),
            resume_journal_path=args.resume_journal,
        )
    except FactoryQueueExecutorError as exc:
        print(
            json.dumps(
                exc.as_payload(),
                ensure_ascii=False,
                indent=2,
                sort_keys=True,
            ),
            file=sys.stderr,
        )
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if result["status"] in {"planned", "succeeded"} else 1


def _cmd_build_portable_review_bundle(args: argparse.Namespace) -> int:
    from src.pipeline.portable_review_bundle import (
        PortableReviewBundleError,
        build_portable_review_bundle,
    )

    try:
        result = build_portable_review_bundle(
            repo_root=Path.cwd(),
            packet_path=args.packet,
            output_path=args.output,
            archive_path=args.archive,
            descriptor_path=args.descriptor,
        )
    except PortableReviewBundleError as exc:
        print(
            json.dumps(
                exc.as_payload(),
                ensure_ascii=False,
                indent=2,
                sort_keys=True,
            ),
            file=sys.stderr,
        )
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


def _cmd_validate_portable_review_bundle(args: argparse.Namespace) -> int:
    from src.pipeline.portable_review_bundle import (
        PortableReviewBundleError,
        validate_portable_review_bundle,
    )

    try:
        result = validate_portable_review_bundle(
            bundle_path=args.bundle,
            check_machine_open=bool(args.check_machine_open),
        )
    except PortableReviewBundleError as exc:
        print(
            json.dumps(
                exc.as_payload(),
                ensure_ascii=False,
                indent=2,
                sort_keys=True,
            ),
            file=sys.stderr,
        )
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


def _cmd_ingest_portable_review_bundle(args: argparse.Namespace) -> int:
    from src.pipeline.portable_review_bundle import (
        PortableReviewBundleError,
        ingest_portable_review_bundle,
    )

    try:
        authority = json.loads(args.authority.read_text(encoding="utf-8"))
        result = ingest_portable_review_bundle(
            archive_path=args.archive,
            registry_path=args.registry,
            destination_root=args.destination,
            authority=authority,
            expected_recipient_id=args.recipient_id,
            available_named_terminal_id=args.available_named_terminal_id,
            resume_existing_transport=bool(args.resume_existing_transport),
        )
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        print(
            json.dumps(
                {
                    "schema": "nlmytgen.review_bundle_ingest_result.v1",
                    "schema_version": "1.0",
                    "status": "failed",
                    "error_code": "review_bundle_ingest_authority_invalid",
                    "field_path": "$.authority",
                    "message": "review bundle ingest authority cannot be read",
                    "consumer_effect": "unknown transport authority is rejected",
                },
                ensure_ascii=False,
                indent=2,
                sort_keys=True,
            ),
            file=sys.stderr,
        )
        return 1
    except PortableReviewBundleError as exc:
        print(
            json.dumps(
                exc.as_payload(),
                ensure_ascii=False,
                indent=2,
                sort_keys=True,
            ),
            file=sys.stderr,
        )
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


def _cmd_advance_factory_package(args: argparse.Namespace) -> int:
    from src.pipeline.factory_source_project_promotion import (
        FactorySourceProjectPromotionError,
        advance_factory_package,
    )

    try:
        result = advance_factory_package(
            repo_root=Path.cwd(),
            queue_path=args.queue,
            package_id=args.package_id,
            to_lifecycle=args.to_lifecycle,
            authority_id=args.authority_id,
            execute=bool(args.execute),
            render_authority_id=args.render_authority_id,
        )
    except FactorySourceProjectPromotionError as exc:
        print(
            json.dumps(
                exc.as_payload(),
                ensure_ascii=False,
                indent=2,
                sort_keys=True,
            ),
            file=sys.stderr,
        )
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


def _cmd_doctor_runtime(args: argparse.Namespace) -> int:
    from src.pipeline.runtime_doctor import RuntimeDoctorError, render_text, run_doctor

    try:
        result, exit_code = run_doctor(
            repo_root=Path.cwd(),
            profile=args.profile,
            require_profile=args.require_profile,
            artifact_root=args.artifact_root,
            deep=bool(args.deep),
        )
    except (RuntimeDoctorError, OSError) as exc:
        error = {
            "schema": "nlmytgen.runtime_doctor_result.v1",
            "schema_version": "1.0",
            "command": "doctor-runtime",
            "status": "capability_fail",
            "error_class": type(exc).__name__,
            "message": str(exc),
            "boundaries": {
                "private_bytes_copied": False,
                "private_artifacts_mutated": False,
                "yymm4_launched": False,
                "render_performed": False,
                "media_playback": False,
            },
            "exit_code": 2,
        }
        if args.doctor_format == "json":
            print(json.dumps(error, ensure_ascii=False, indent=2, sort_keys=True))
        else:
            print(f"Runtime doctor failed: {exc}", file=sys.stderr)
        return 2
    if args.doctor_format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        print(render_text(result))
    return exit_code


def cli_entry() -> None:
    """pyproject.toml scripts エントリポイント."""
    sys.exit(main())


if __name__ == "__main__":
    sys.exit(main())
