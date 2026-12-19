import pathlib, re, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "nfx-playbook"
REFS = SKILL / "references"
NOTES_URL = "https://github.com/benjang032/nfx-playbook/blob/main/skills/nfx-playbook/references/"
TOPICS = ["idea", "demand", "positioning", "pricing", "speed", "growth", "retention", "metrics", "defensibility", "fundraising", "team", "judgement", "ai"]
KEEP = ["How to answer", "Reviewing a deck, a pitch, a price or a plan", "What NFX repeats most", "Read all of it with care"]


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


def absolute(text):
    text = re.sub(r"\]\((?:references/)?(notes/[^)]+)\)", lambda m: "](" + NOTES_URL + m.group(1) + ")", text)
    return re.sub(r"`references/(notes/[^`]+|[a-z-]+\.md)`", lambda m: "[" + m.group(1) + "](" + NOTES_URL + m.group(1) + ")", text)


def single_file():
    skill = sections((SKILL / "SKILL.md").read_text(encoding="utf8").split("---", 2)[2])
    parts = [
        "# NFX playbook",
        "Notes on 103 NFX videos, about 27 hours, sorted by the question a founder is facing. NFX is a seed fund started by founders. The notes are unofficial.",
        "This file is the whole playbook in one piece, for a chat or project that cannot install a skill. Attach it, then ask your question. Each topic ends with links to the longer notes behind it.",
    ]
    for name in KEEP:
        parts.append("## " + name + "\n\n" + skill[name])
    for topic in TOPICS:
        body = (REFS / (topic + ".md")).read_text(encoding="utf8").strip()
        body = re.sub(r"(?m)^(#+) ", lambda m: m.group(1) + "# ", body)
        parts.append(body)
    codes = skill["How the codes work"].split("\n\n")
    parts.append("## How the codes work\n\n" + codes[0].split(" A note's file name")[0] + "\n\n" + "\n".join(line.split(", all in")[0] + (" |" if ", all in" in line else "") for line in codes[1].split("\n")))
    (ROOT / "nfx-playbook.md").write_text(absolute("\n\n".join(parts)) + "\n", encoding="utf8")


def archive(target, base, paths):
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as bundle:
        for path in sorted(paths):
            if path.is_file():
                bundle.write(path, path.relative_to(base).as_posix())


def bundles():
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    archive(dist / "nfx-playbook-skill.zip", SKILL.parent, SKILL.rglob("*"))
    plugin = [ROOT / "plugin.json", ROOT / "README.md", *(ROOT / ".claude-plugin").rglob("*"), *SKILL.rglob("*")]
    archive(dist / "nfx-playbook-plugin.zip", ROOT, plugin)


single_file()
bundles()
