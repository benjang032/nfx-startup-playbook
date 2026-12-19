# NFX Playbook (unofficial)

Startup advice from NFX's founder masterclasses and workshops, packaged so an AI assistant can use it.

NFX is a seed fund started by founders. It has published about 27 hours of teaching: the Speed Masterclass, the Network Effects Masterclass, 15 workshops, and dozens of talks and interviews. This is a set of notes on 103 of those videos, sorted by the question a founder is facing. Every point links to the moment in the video where it is made.

Once it is installed, ask your assistant a startup question as you normally would. It reads the notes that fit, applies them to your company, and gives you the links.

- "We charge £400 a month flat. Is that the right way to price it?"
- "Here is my pre-seed deck. What would NFX push on?"
- "Do we really have a network effect?"
- "Should I meet investors before I'm ready to raise?"

These are one founder's notes. NFX did not make or endorse them. The talks and the ideas are NFX's.

## Install

### Claude Code

```bash
claude plugin marketplace add benjang032/nfx-playbook
```

```bash
claude plugin install nfx-playbook@nfx-playbook
```

Inside a session, the same two steps are `/plugin marketplace add benjang032/nfx-playbook` and `/plugin install nfx-playbook@nfx-playbook`.

### Claude app (web and desktop)

Either of these works:

- **As a plugin:** open Customize, then Plugins, add a marketplace from a repository, and enter `benjang032/nfx-playbook`.
- **As a skill:** download `nfx-playbook-skill.zip` from [Releases](https://github.com/benjang032/nfx-playbook/releases) and upload it under Customize, then Skills. Skills need "Code execution and file creation" switched on in Settings, under Capabilities.

### ChatGPT and Codex

In Codex:

```bash
codex plugin marketplace add benjang032/nfx-playbook
```

```bash
codex plugin add nfx-playbook@nfx-playbook
```

In ChatGPT, import `nfx-playbook-plugin.zip` from [Releases](https://github.com/benjang032/nfx-playbook/releases) on the Plugins page, where your plan allows it. If it does not, use the single file below in a Project.

### Other agents

Cursor, Gemini CLI and other agents that read the open skill format can install it with:

```bash
npx skills add benjang032/nfx-playbook
```

### Any other chat

Attach [nfx-playbook.md](nfx-playbook.md) to the conversation, or add it to a project's files. It is the whole playbook in one file of about 6,500 words, without the longer notes.

## What is inside

| File | What it holds |
|---|---|
| [skills/nfx-playbook/SKILL.md](skills/nfx-playbook/SKILL.md) | Instructions for the assistant: where to look and how to answer |
| [references/](skills/nfx-playbook/references/) | 13 topic files: the advice, checklists and numbers to copy, and where NFX disagrees with itself |
| [references/notes/](skills/nfx-playbook/references/notes/) | 73 notes, one per video or set of clips: lessons, frameworks, what to do, and what to be careful about |
| [references/notes-index.md](skills/nfx-playbook/references/notes-index.md) | Every note with a one-line takeaway |
| [references/reading-list.md](skills/nfx-playbook/references/reading-list.md) | The essays NFX sets as further reading |
| [nfx-playbook.md](nfx-playbook.md) | Everything except the notes, in one file |

The assistant reads only what a question needs: the instructions, then one or two topic files, then a note if it needs more.

## Read it with care

- It is one firm's experience. Most numbers have no source, and nearly every example is a company that won.
- NFX backs network effect companies and wants very large outcomes. A good smaller business fails many of these tests.
- Most workshops were recorded between 2015 and 2019, though NFX uploaded them in 2026. Each note says when it was recorded.
- The notes are paraphrases, not transcripts. Lines marked "Editor's view" are the note-taker's judgement and not NFX's.

## Change it

The notes in `skills/nfx-playbook` are the source. After a change, run `python3 scripts/build.py` to rebuild `nfx-playbook.md` and the two ZIP files in `dist/`, and raise `version` in `plugin.json` and `.claude-plugin/plugin.json` so that people who installed it get the update.

The questions in `evals/` test it. Run them with `claude plugin eval . -j 4`.
