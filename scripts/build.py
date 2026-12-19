import json
import pathlib
import re
import zipfile

NAME = "nfx-startup-playbook"
ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / NAME
REFS = SKILL / "references"
NOTES_URL = "https://github.com/benjang032/" + NAME + "/blob/main/skills/" + NAME + "/references/"
TOPICS = ["idea", "demand", "positioning", "pricing", "speed", "growth", "retention", "metrics", "defensibility", "fundraising", "team", "judgement", "ai"]
KEEP = ["How to answer", "Source limits", "How the codes work"]
SERIES = {"S": "Speed Masterclass", "N": "Network Effects Masterclass", "W": "Workshops", "C": "Talks and interviews", "F": "Fundraising clips", "P": "Pitch deck clips"}
ESSAYS = {"C34", "F6", "F11", "P14", "P15"}
VIDEO = re.compile(r"https://youtu\.be/([\w-]{11})(?:\?t=(\d+))?")
LINK = re.compile(r"\[([^\[\]]*)\]\(([^)]+)\)")
LONG = 100


def sections(text):
    found = {}
    name = None
    for line in text.split("\n"):
        heading = re.match(r"## (.*)", line)
        if heading:
            name = heading.group(1)
            found[name] = []
        elif name:
            found[name].append(line)
    return {key: "\n".join(lines).strip() for key, lines in found.items()}


def without_contents(text):
    return re.sub(r"## Contents\n.*?\n(?=## )", "", text, count=1, flags=re.S)


def with_contents(text):
    text = without_contents(text)
    first = re.search(r"(?m)^## ", text)
    if not first or text.count("\n") <= LONG:
        return text
    entries = []
    for level, title in re.findall(r"(?m)^(##|###) (.*)$", text):
        entries.append(("- " if level == "##" else "  - ") + title)
    return text[: first.start()] + "## Contents\n\n" + "\n".join(entries) + "\n\n" + text[first.start():]


def contents_lists():
    for path in sorted(REFS.rglob("*.md")):
        text = path.read_text(encoding="utf8")
        updated = with_contents(text)
        if updated != text:
            path.write_text(updated, encoding="utf8")


def versions_agree():
    found = {json.loads((ROOT / name).read_text(encoding="utf8"))["version"] for name in ["plugin.json", ".claude-plugin/plugin.json"]}
    if len(found) != 1:
        raise SystemExit("plugin.json and .claude-plugin/plugin.json give different versions: " + ", ".join(sorted(found)))


def seconds(stamp):
    parts = stamp.split(":")
    if len(parts) not in (2, 3) or not parts[0].isdecimal() or not all(re.fullmatch(r"[0-5]\d", part) for part in parts[1:]):
        raise ValueError(f"Invalid time {stamp}")
    total = 0
    for part in parts:
        total = total * 60 + int(part)
    return total


def note_videos(path, fields, body):
    code = fields["code"]
    if "episode" in fields:
        number = int(fields["episode"])
        if path.name.split("-")[0] != f"{code[0]}{number:02}" or code != f"{code[0]}{number}":
            raise ValueError(f"Code mismatch in {path}")
        video = VIDEO.fullmatch(fields["video"])[1]
        yield video, (code, seconds(fields["length"].strip('"')))
        return
    clips = re.split(r"(?m)^### (\d+)\. ", body)
    if code != path.name.split("-")[0] or clips[1::2] != [str(i + 1) for i in range(int(fields["videos"]))]:
        raise ValueError(f"Clip numbering mismatch in {path}")
    for index, section in zip(clips[1::2], clips[2::2]):
        yield VIDEO.search(section)[1], (code + index, None)


def note_index():
    videos = {}
    lines = ["# All notes", "", "Search for a speaker, topic, takeaway or video code. F and P each share a note with numbered sections.", ""]
    notes = sorted((REFS / "notes").glob("*.md"))
    for series, heading in SERIES.items():
        lines.extend(["## " + heading, "", "| Note | Speakers | Recorded | Uploaded | Topics | Takeaway |", "|---|---|---|---|---|---|"])
        for path in notes:
            if not path.name.startswith(series):
                continue
            text = without_contents(path.read_text(encoding="utf8"))
            _, header, body = text.split("---", 2)
            fields = dict(line.split(": ", 1) for line in header.splitlines() if ": " in line)
            code = fields["code"]
            videos.update(note_videos(path, fields, body))
            title = re.search(r"(?m)^# (.+)", body)[1]
            takeaway = re.search(r"(?m)^\*\*Takeaway:\*\* (.+)", body)[1]
            takeaway = re.sub(r"\]\(([^/)]+\.md)\)", r"](notes/\1)", takeaway)
            row = [
                f"[{code} · {title}](notes/{path.name})",
                fields["speakers"].strip('[]"') or "Unknown",
                fields["recorded"],
                fields["published"],
                fields["topics"].strip("[]"),
                takeaway,
            ]
            lines.append("| " + " | ".join(cell.replace("|", r"\|") for cell in row) + " |")
        lines.append("")
    if len(notes) != 73 or len(videos) != 103 or len({code for code, _ in videos.values()}) != 103:
        raise ValueError("Expected 73 notes and 103 distinct videos and codes")
    return videos, "\n".join(lines)


def check_link(label, url, videos, owner=None):
    match = VIDEO.fullmatch(url)
    if not match or match[1] not in videos:
        raise ValueError(f"Unknown video link {url}")
    code, duration = videos[match[1]]
    stamp = match[2]
    if stamp is None:
        if re.fullmatch(r"[A-Z]\d+", label) and label != code:
            raise ValueError(f"Expected {code} for {url}")
        return code, False
    parts = label.split()
    if len(parts) == 1 and owner not in (code, code[0]):
        raise ValueError(f"Missing or incorrect code for {url}")
    if len(parts) == 2 and parts[0] != code:
        raise ValueError(f"Expected {code} for {url}")
    if len(parts) not in (1, 2) or seconds(parts[-1]) != int(stamp):
        raise ValueError(f"Time mismatch for {url}")
    if code in ESSAYS or (duration is not None and int(stamp) >= duration):
        raise ValueError(f"Unsupported timestamp for {url}")
    return code, True


def validate(videos):
    linked = set()
    timed = set()
    covered = set()
    for path in sorted(SKILL.rglob("*.md")):
        topic = path.parent == REFS and path.stem in TOPICS
        citations = set()
        sources = set()
        text = path.read_text(encoding="utf8")
        owner = re.search(r"(?m)^code: (.+)$", text)[1] if path.parent == REFS / "notes" else None
        for label, url in LINK.findall(text):
            if url.startswith("https://youtu.be/"):
                try:
                    code, has_time = check_link(label, url, videos, owner)
                except ValueError as error:
                    raise ValueError(f"{path.name} [{label}] {error}") from error
                if topic:
                    citations.add(url)
                    covered.add(code)
                    if has_time:
                        timed.add(code)
            elif not url.startswith(("http:", "https:", "#")):
                target = (path.parent / url.split("#")[0]).resolve()
                if not target.is_file() or SKILL not in target.parents:
                    raise ValueError(f"Broken link in {path.name} to {url}")
                if topic and target.parent == REFS / "notes":
                    linked.add(target)
                    sources.update(link for _, link in LINK.findall(target.read_text(encoding="utf8")))
        if citations - sources:
            raise ValueError(f"{path.name} lacks linked notes for {sorted(citations - sources)}")
    missing = set((REFS / "notes").glob("*.md")) - linked
    if missing:
        raise ValueError(f"Notes missing from topics {sorted(missing)}")
    codes = {code for code, _ in videos.values()}
    if covered != codes or timed != codes - ESSAYS:
        raise ValueError(f"Missing topic citations {sorted((codes - covered) | (codes - ESSAYS - timed))}")


def single_file():
    skill = sections((SKILL / "SKILL.md").read_text(encoding="utf8").split("---", 2)[2])
    parts = [
        "# NFX startup playbook",
        "Unofficial notes on 103 NFX videos, organised by the decision a founder faces. NFX is a seed fund with a preference for large outcomes and network effects.",
        "Use the relevant topics below to answer from this file alone. Links to the longer notes are optional. If the information needed is absent and the link is inaccessible, say what you cannot verify.",
    ]
    for name in KEEP:
        parts.append("## " + name + "\n\n" + skill[name])
    topics = [without_contents((REFS / (topic + ".md")).read_text(encoding="utf8")).strip() for topic in TOPICS]
    parts.insert(3, "## Find a topic\n\n" + "\n".join("- " + body.splitlines()[0][2:] for body in topics))
    for body in topics:
        body = re.sub(r"(?m)^(#+) ", lambda m: m.group(1) + "# ", body)
        parts.append(body)
    text = re.sub(r"\]\((notes/[^)]+)\)", lambda m: "](" + NOTES_URL + m[1] + ")", "\n\n".join(parts))
    (ROOT / (NAME + ".md")).write_text(text + "\n", encoding="utf8")


def archive(target, base, paths):
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as bundle:
        for path in sorted(paths):
            entry = zipfile.ZipInfo(path.relative_to(base).as_posix())
            entry.external_attr = 0o100644 << 16
            bundle.writestr(entry, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED)


def bundles():
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    skill_files = [*SKILL.rglob("*.md"), SKILL / "agents" / "openai.yaml", SKILL / "assets" / "logo.png"]
    archive(dist / (NAME + "-skill.zip"), SKILL.parent, skill_files)
    plugin = [ROOT / "plugin.json", ROOT / "README.md", ROOT / "LICENSE", ROOT / "assets" / "logo.png", *(ROOT / ".claude-plugin").glob("*.json"), *skill_files]
    archive(dist / (NAME + "-plugin.zip"), ROOT, plugin)


if __name__ == "__main__":
    versions_agree()
    videos, index = note_index()
    (REFS / "notes-index.md").write_text(index, encoding="utf8")
    contents_lists()
    validate(videos)
    single_file()
    bundles()
