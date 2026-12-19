import json, pathlib, re, zipfile

NAME = "nfx-startup-playbook"
ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / NAME
REFS = SKILL / "references"
NOTES_URL = "https://github.com/benjang032/" + NAME + "/blob/main/skills/" + NAME + "/references/"
TOPICS = ["idea", "demand", "positioning", "pricing", "speed", "growth", "retention", "metrics", "defensibility", "fundraising", "team", "judgement", "ai"]
KEEP = ["How to answer", "Reviewing a deck, a pitch, a price or a plan", "What NFX repeats most", "Read all of it with care"]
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


def absolute(text):
    text = re.sub(r"\]\((?:references/)?(notes/[^)]+)\)", lambda m: "](" + NOTES_URL + m.group(1) + ")", text)
    return re.sub(r"`references/(notes/[^`]+|[a-z-]+\.md)`", lambda m: "[" + m.group(1) + "](" + NOTES_URL + m.group(1) + ")", text)


def single_file():
    skill = sections((SKILL / "SKILL.md").read_text(encoding="utf8").split("---", 2)[2])
    parts = [
        "# NFX startup playbook",
        "Notes on 103 NFX videos, about 27 hours, sorted by the question a founder is facing. NFX is a seed fund started by founders. The notes are unofficial.",
        "This file is the whole playbook in one piece, for a chat or project that cannot install a skill. Attach it, then ask your question. Each topic ends with links to the longer notes behind it.",
    ]
    for name in KEEP:
        parts.append("## " + name + "\n\n" + skill[name])
    for topic in TOPICS:
        body = without_contents((REFS / (topic + ".md")).read_text(encoding="utf8")).strip()
        body = re.sub(r"(?m)^(#+) ", lambda m: m.group(1) + "# ", body)
        parts.append(body)
    codes = skill["How the codes work"].split("\n\n")
    parts.append("## How the codes work\n\n" + codes[0].split(" A note's file name")[0] + "\n\n" + "\n".join(line.split(", all in")[0] + (" |" if ", all in" in line else "") for line in codes[1].split("\n")))
    (ROOT / (NAME + ".md")).write_text(absolute("\n\n".join(parts)) + "\n", encoding="utf8")


def archive(target, base, paths):
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as bundle:
        for path in sorted(paths):
            if path.is_file():
                bundle.write(path, path.relative_to(base).as_posix())


def bundles():
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    archive(dist / (NAME + "-skill.zip"), SKILL.parent, SKILL.rglob("*"))
    plugin = [ROOT / "plugin.json", ROOT / "README.md", ROOT / "LICENSE", ROOT / "assets" / "logo.png", *(ROOT / ".claude-plugin").rglob("*"), *SKILL.rglob("*")]
    archive(dist / (NAME + "-plugin.zip"), ROOT, plugin)


versions_agree()
contents_lists()
single_file()
bundles()
