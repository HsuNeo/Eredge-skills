"""Prepare one local publishing task; never contacts or controls a website."""
import argparse
from datetime import datetime
from fractions import Fraction
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

PLATFORMS = {"douyin": ("抖音", 5), "kuaishou": ("快手", 4),
             "xiaohongshu": ("小红书", 5), "channels": ("视频号", 5)}


def media_size(path):
    """Display dimensions, including pixel aspect ratio and phone rotation metadata."""
    binary = shutil.which("ffprobe") or str(Path.home() / ".local/bin/ffprobe")
    cmd = [binary, "-v", "error", "-protocol_whitelist", "file", "-select_streams", "V:0",
           "-show_entries", "stream=width,height,sample_aspect_ratio:stream_tags=rotate:stream_side_data=rotation",
           "-of", "json", str(path)]
    try:
        result = subprocess.run(cmd, capture_output=True, check=True, timeout=30)
        stream = json.loads(result.stdout)["streams"][0]
        width, height = int(stream["width"]), int(stream["height"])
        aspect = stream.get("sample_aspect_ratio", "1:1")
        if aspect not in ("N/A", "0:1", "0:0", None):
            width = round(width * Fraction(aspect.replace(":", "/")))
        angle = next((a["rotation"] for a in stream.get("side_data_list", []) if "rotation" in a),
                     stream.get("tags", {}).get("rotate", 0))
        if round(float(angle)) % 180 == 90:
            width, height = height, width
        if min(width, height) <= 0:
            raise ValueError("Invalid media dimensions")
    except FileNotFoundError as exc:
        raise ValueError("需要本机 ffprobe 核对素材尺寸") from exc
    except (subprocess.SubprocessError, ValueError, IndexError, KeyError, ZeroDivisionError) as exc:
        raise ValueError(f"无法读取素材尺寸，请检查本地文件和 ffprobe：{path}") from exc
    return width, height


def validate_schedule(value):
    if value is None:
        return None
    if not isinstance(value, str) or not re.fullmatch(
            r"\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}(?::\d{2}(?:\.\d{1,6})?)?(?:Z|[+-]\d{2}:[0-5]\d)", value):
        raise ValueError("schedule_at 需要带时区的日期时间，例如 2026-12-18T18:30:00+08:00")
    try:
        datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("schedule_at 日期、时间或时区无效") from exc
    return value


def prepare(data, base):
    if not isinstance(data, dict):
        raise ValueError("Task must be a JSON object")
    title, description = data.get("title"), data.get("description")
    if not isinstance(title, str) or not title.strip():
        raise ValueError("title is required")
    if not isinstance(description, str) or not description.strip():
        raise ValueError("description is required")
    platforms = data.get("platforms")
    if (not isinstance(platforms, list) or not platforms
            or any(not isinstance(p, str) or p not in PLATFORMS for p in platforms)
            or len(set(platforms)) != len(platforms)):
        raise ValueError("Specify unique platforms explicitly")
    dual = data.get("dual_cover_platforms", [])
    if (not isinstance(dual, list) or any(p not in platforms for p in dual)
            or len(set(dual)) != len(dual)):
        raise ValueError("dual_cover_platforms must list unique selected platforms")
    schedule_at = validate_schedule(data.get("schedule_at"))
    topics = data.get("topics", [])
    if not isinstance(topics, list) or any(not isinstance(t, str) for t in topics):
        raise ValueError("topics must be a list of words")
    topics = [t.strip().removeprefix("#") for t in topics]
    if any(not t or "#" in t or any(c.isspace() for c in t) for t in topics):
        raise ValueError("Each topic must be one word without whitespace or embedded #")
    if len(set(topics)) != len(topics):
        raise ValueError("Duplicate topics; resolve explicitly")
    if re.search(r"(?:^|\s)#[^\s#]+", description) or any("#" + t in description for t in topics):
        raise ValueError("Separate hashtags from description into topics to avoid duplicates")
    collections = data.get("collections", {})
    if (not isinstance(collections, dict)
            or any(p not in platforms for p in collections)
            or any(v is not None and not isinstance(v, str)
                   for v in [data.get("collection"), *collections.values()])):
        raise ValueError("collections must map selected platforms to a name or null")

    def asset(key, extensions):
        value = data.get(key)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{key} is required")
        path = (base / value).resolve()
        if not path.is_file() or path.stat().st_size == 0:
            raise ValueError(f"Missing or empty {key}: {path}")
        if path.suffix.lower() not in extensions:
            raise ValueError(f"Unsupported {key} extension: {path.suffix}")
        return str(path)

    video = asset("video", {".mp4", ".mov"})
    vertical = asset("vertical_cover", {".png", ".jpg", ".jpeg"})
    horizontal = asset("horizontal_cover", {".png", ".jpg", ".jpeg"})
    width, height = media_size(video)
    orientation = "horizontal" if width > height else "vertical" if width < height else "square"
    for path, w, h in [(vertical, 3, 4), (horizontal, 4, 3)]:
        cw, ch = media_size(path)
        if abs(cw * h - ch * w) > max(w, h):
            raise ValueError(f"封面比例应为 {w}:{h}，实际 {cw}×{ch}：{path}")
    text = description + ("\n" + " ".join("#" + t for t in topics) if topics else "")
    prepared = {}
    for platform in platforms:
        name, limit = PLATFORMS[platform]
        if len(topics) > limit:
            raise ValueError(f"{name}: exceeds user's {limit}-topic preference")
        prepared[platform] = {
            "platform_name": name, "title": title,
            "description_with_topics": text,
            "text_for_editor": title + "\n" + text if platform == "kuaishou" else text,
            "topics": topics, "collection": collections.get(platform, data.get("collection")),
            "schedule_at": schedule_at,
        }
        both = platform == "douyin" or (platform != "kuaishou" and platform in dual)
        if platform == "kuaishou" or both or orientation != "horizontal":
            prepared[platform]["vertical_cover"] = vertical
        if both or (platform != "kuaishou" and orientation == "horizontal"):
            prepared[platform]["horizontal_cover"] = horizontal
    return {"purpose": "Local preparation only; not proof of authorization or publication",
            "video": video, "video_bytes": Path(video).stat().st_size,
            "video_orientation": orientation, "video_size": [width, height],
            "covers": {"3:4": vertical, "4:3": horizontal},
            "schedule_at": schedule_at, "platforms": prepared}


def write_output(path, result):
    with path.open("x", encoding="utf-8") as stream:
        json.dump(result, stream, ensure_ascii=False, indent=2)
        stream.write("\n")


def self_test():
    from unittest.mock import patch

    def dimensions(path):
        return {"视频 文件.mp4": (1080, 1920), "横片.mov": (1920, 1080),
                "竖封面.png": (1800, 2400), "横封面.png": (2400, 1800)}[Path(path).name]

    with tempfile.TemporaryDirectory() as folder, patch(__name__ + ".media_size", dimensions):
        base = Path(folder)
        for name in ("视频 文件.mp4", "横片.mov", "竖封面.png", "横封面.png"):
            (base / name).write_bytes(b"path-check-only")
        task = {"video": "视频 文件.mp4", "vertical_cover": "竖封面.png",
                "horizontal_cover": "横封面.png", "title": "标题", "description": "简介",
                "topics": ["#工程造价", "水利造价"], "platforms": list(PLATFORMS),
                "collection": "水利造价", "collections": {"kuaishou": None}}
        result = prepare(task, base)
        assert result["platforms"]["kuaishou"]["collection"] is None
        assert result["platforms"]["kuaishou"]["text_for_editor"].startswith("标题\n")
        assert result["platforms"]["douyin"]["topics"] == ["工程造价", "水利造价"]
        assert "horizontal_cover" in result["platforms"]["douyin"]
        assert result["schedule_at"] is None and result["video_orientation"] == "vertical"
        assert all("horizontal_cover" not in result["platforms"][p]
                   for p in ("channels", "xiaohongshu", "kuaishou"))
        scheduled = "2026-12-18T18:30:00+08:00"
        landscape = prepare(task | {"video": "横片.mov", "schedule_at": scheduled,
                                    "dual_cover_platforms": ["kuaishou", "channels"]}, base)
        assert landscape["video_orientation"] == "horizontal"
        for key, spec in landscape["platforms"].items():
            assert spec["schedule_at"] == scheduled
            assert ("horizontal_cover" in spec) == (key != "kuaishou")
            assert ("vertical_cover" in spec) == (key != "xiaohongshu")
        single = task | {"platforms": ["channels"], "collections": {}, "topics": list("abcde")}
        assert len(prepare(single, base)["platforms"]["channels"]["topics"]) == 5
        assert len(prepare(task | {"platforms": ["kuaishou"]}, base)["covers"]) == 2
        assert validate_schedule("2027-01-01T00:00Z") == "2027-01-01T00:00Z"
        for change in ({"video": "missing.mp4"}, {"platforms": []},
                       {"platforms": ["kuaishou"], "horizontal_cover": None},
                       {"horizontal_cover": "竖封面.png"}, {"vertical_cover": "横封面.png"},
                       {"dual_cover_platforms": "channels"}, {"dual_cover_platforms": ["unknown"]},
                       {"platforms": ["kuaishou"], "dual_cover_platforms": ["channels"]},
                       single | {"topics": list("abcdef")}, {"schedule_at": "2026-12-18T12:00"},
                       {"schedule_at": "2026-02-30T17:30+08:00"}, {"schedule_at": 12},
                       {"platforms": ["unknown"]}, {"topics": ["重复", "重复"]},
                       {"description": "简介 #工程造价"}, {"description": "简介 #额外话题"},
                       {"topics": ["a", "b", "c", "d", "e"]}):
            try:
                prepare(task | change, base)
            except ValueError:
                pass
            else:
                raise AssertionError(change)
        output = base / "result.json"
        write_output(output, result)
        try:
            write_output(output, result)
        except FileExistsError:
            pass
        else:
            raise AssertionError("Output was overwritten")
        assert json.loads(output.read_text(encoding="utf-8")) == result
    print("Local publishing preparation checks passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", nargs="?", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return
    if args.task is None:
        parser.error("task JSON is required")
    try:
        result = prepare(json.loads(args.task.read_text(encoding="utf-8-sig")), args.task.resolve().parent)
        if args.output:
            write_output(args.output, result)
        else:
            print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
