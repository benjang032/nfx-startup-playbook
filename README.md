<p align="center">
  <img src="assets/logo.png" width="300" alt="A coach in a cap and hoodie holding up a clipboard with a play drawn on it">
</p>

<h1 align="center">NFX Startup Playbook</h1>

<p align="center">
  <em>27 hours of NFX's founder masterclasses, as a skill your AI can use.</em>
</p>

<p align="center">
  <a href="https://github.com/benjang032/nfx-startup-playbook/stargazers"><img src="https://img.shields.io/github/stars/benjang032/nfx-startup-playbook?style=flat-square&color=111111&label=stars" alt="GitHub stars"></a>
  <a href="https://skills.sh/benjang032/nfx-startup-playbook"><img src="https://skills.sh/b/benjang032/nfx-startup-playbook" alt="Installs on skills.sh"></a>
  <img src="https://img.shields.io/badge/videos-103-111111?style=flat-square" alt="103 videos">
  <img src="https://img.shields.io/badge/notes-73-111111?style=flat-square" alt="73 notes">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-111111?style=flat-square" alt="Apache 2.0 license"></a>
</p>

Ask your assistant a startup question. It answers from NFX's talks, for your company, and gives you a link to the moment in the video behind each point.

```bash
npx skills add benjang032/nfx-startup-playbook
```

That one command works for Claude Code, Codex, Cursor, Gemini CLI and most other coding agents. [Other ways to install](#install) are below, including the Claude and ChatGPT apps.

[NFX](https://www.nfx.com) is a seed fund started by founders. It has published about 27 hours of teaching: the Speed Masterclass, the Network Effects Masterclass, 15 workshops, and dozens of talks and interviews. This repo holds notes on 103 of those videos, sorted by the question a founder is facing.

These are unofficial notes. NFX did not make or endorse them. The talks and the ideas are NFX's.

## Try it

Ask as you normally would. You don't need to mention NFX. If your assistant answers without the playbook, which smaller models often do, call the skill by name.

```text
We charge £400 a month flat. Is that the right way to price it?

Here is my pre-seed deck. What would NFX push on?

Do we really have a network effect, or is it just a marketplace?

Should I meet investors before I'm ready to raise?

Most of our users leave in the first week. Where do I start?
```

## What an answer looks like

A founder asked whether 12% growth a month is enough to get seed meetings. This is part of the reply, shortened, from a test run on Claude Sonnet:

> One seed investor's reaction, recorded in 2022: 10% a month is probably no meeting, 20% maybe, 30% probably, 50% excited, 80 to 100% clears the day. [C3 4:08](https://youtu.be/RoFzvfP4NEE?t=248) So 12% sits just above "probably no meeting".
>
> - It is one fund's view, with no source. The note says it is unclear whether it means users or revenue. It is also from 2022, and investor expectations move. Check it against what seed investors are saying this year.
> - **My view, not NFX's:** 12% a month compounds to about 3.9x a year and about 2x over the six months before you raise. That is solid growth for a mature business, but it is thin for a seed pitch if the base is small, because small bases grow fast.
>
> What NFX stresses more than the growth rate is retention. It says retention matters most, because it shows whether the business can get big. [C3 0:01](https://youtu.be/RoFzvfP4NEE?t=1)

Every answer works this way:

- **A link for each point.** It opens the video at the moment the point is made, so you can check it.
- **Three voices kept apart.** What NFX said, what the note-taker thinks, and what the assistant thinks are each marked.
- **The age of the advice.** Many workshops were recorded between 2015 and 2019. The assistant says so when it matters.
- **NFX's disagreements with itself.** Where two talks give opposite advice, you get both.

## Install

The skill is plain text. It needs no API key, account or background process.

### Any coding agent

```bash
npx skills add benjang032/nfx-startup-playbook
```

The GitHub CLI can install it too:

```bash
gh skill install benjang032/nfx-startup-playbook nfx-startup-playbook
```

### Claude Code

```bash
claude plugin marketplace add benjang032/nfx-startup-playbook
claude plugin install nfx-startup-playbook@nfx-startup-playbook
```

Then ask a startup question. To call it by name, type `/nfx-startup-playbook:nfx-startup-playbook` followed by your question.

### Claude app, on the web or desktop

Either of these works:

- **As a plugin:** open Customize, then Plugins, add a marketplace from a repository, and enter `benjang032/nfx-startup-playbook`.
- **As a skill:** download `nfx-startup-playbook-skill.zip` from [Releases](https://github.com/benjang032/nfx-startup-playbook/releases) and upload it under Customize, then Skills. Skills need "Code execution and file creation" switched on in Settings, under Capabilities.

### Codex

```bash
codex plugin marketplace add benjang032/nfx-startup-playbook
codex plugin add nfx-startup-playbook@nfx-startup-playbook
```

Start a new task and ask your question. If Codex doesn't pick the skill up by itself, name it: `$nfx-startup-playbook review my pitch deck`.

### ChatGPT

Import `nfx-startup-playbook-plugin.zip` from [Releases](https://github.com/benjang032/nfx-startup-playbook/releases) on the Plugins page, where your plan allows it. If it doesn't, use the single file below in a Project.

### Any other chat

Attach [nfx-startup-playbook.md](nfx-startup-playbook.md) to the conversation, or add it to a project's files. It is the whole playbook in one file of about 7,000 words, without the longer notes.

### Ask your agent to install it

Paste this to the agent you use:

```text
Install the skill from https://github.com/benjang032/nfx-startup-playbook. Its AGENTS.md has the install command for each agent.
```

### Update or remove

| Host | Update | Remove |
| --- | --- | --- |
| `npx skills` | `npx skills update` | `npx skills remove nfx-startup-playbook` |
| Claude Code | `claude plugin update nfx-startup-playbook@nfx-startup-playbook` | `claude plugin uninstall nfx-startup-playbook@nfx-startup-playbook` |
| Codex | `codex plugin marketplace upgrade nfx-startup-playbook` | `codex plugin remove nfx-startup-playbook@nfx-startup-playbook` |

## What is inside

| File | What it holds |
| --- | --- |
| [SKILL.md](skills/nfx-startup-playbook/SKILL.md) | Instructions for the assistant: where to look and how to answer |
| [references/](skills/nfx-startup-playbook/references/) | 13 topic files: the advice, checklists and numbers to copy, and where NFX disagrees with itself |
| [references/notes/](skills/nfx-startup-playbook/references/notes/) | 73 notes, one per video or set of clips: lessons, frameworks, what to do, and what to be careful about |
| [references/notes-index.md](skills/nfx-startup-playbook/references/notes-index.md) | Every note with a one-line takeaway |
| [references/reading-list.md](skills/nfx-startup-playbook/references/reading-list.md) | The essays NFX sets as further reading |
| [nfx-startup-playbook.md](nfx-startup-playbook.md) | Everything except the notes, in one file |

The assistant reads only what a question needs. About 300 tokens sit in every session. A typical answer then reads the instructions, one or two topic files and two to four notes, which is about 20,000 tokens.

| Topic | Question it answers |
| --- | --- |
| [idea](skills/nfx-startup-playbook/references/idea.md) | Is this the right idea? Should we pivot? |
| [demand](skills/nfx-startup-playbook/references/demand.md) | Do people want it? |
| [positioning](skills/nfx-startup-playbook/references/positioning.md) | What do we call it and say? |
| [pricing](skills/nfx-startup-playbook/references/pricing.md) | What do we charge? |
| [speed](skills/nfx-startup-playbook/references/speed.md) | How do we go faster? |
| [growth](skills/nfx-startup-playbook/references/growth.md) | How do we grow? |
| [retention](skills/nfx-startup-playbook/references/retention.md) | How do we keep them? |
| [metrics](skills/nfx-startup-playbook/references/metrics.md) | What do we measure? |
| [defensibility](skills/nfx-startup-playbook/references/defensibility.md) | What will protect us? |
| [fundraising](skills/nfx-startup-playbook/references/fundraising.md) | How do we raise money? |
| [team](skills/nfx-startup-playbook/references/team.md) | Who do we hire, and how do we run the team? |
| [judgement](skills/nfx-startup-playbook/references/judgement.md) | How do I look after my own judgement? |
| [ai](skills/nfx-startup-playbook/references/ai.md) | What has AI changed? |

## How it was tested

Four founder questions were answered with and without the skill, on Claude Sonnet. The questions and their pass checks are in [evals/](evals/).

| | With the skill | Without |
| --- | --- | --- |
| Checks passed | 23 of 23 | 9 of 23 |
| Video links given | 62 | 0 |
| Links that are not in the notes | 0 | none to check |

In Claude Code the skill came up by itself on founder questions that never mention NFX, and stayed quiet on six unrelated ones, such as a Stripe set-up question. That was on Claude Sonnet. On Claude Haiku it came up for one question in three, so name it there.

Run the same questions yourself with `claude plugin eval . -j 4`.

## Read it with care

- It is one firm's experience. Most numbers have no source, and nearly every example is a company that won.
- NFX backs network effect companies and wants very large outcomes. A good smaller business fails many of these tests.
- Most workshops were recorded between 2015 and 2019, though NFX uploaded them in 2026. Each note says when it was recorded.
- The notes are paraphrases, not transcripts. Lines marked "Editor's view" are the note-taker's judgement and not NFX's.

## Change it

The notes in `skills/nfx-startup-playbook` are the source. After a change, run `python3 scripts/build.py`. It refreshes the contents list at the top of each long file, and rebuilds `nfx-startup-playbook.md` and the two ZIP files in `dist/`. Raise `version` in `plugin.json` and `.claude-plugin/plugin.json` so that people who installed it get the update.

Corrections are welcome. Open an issue or a pull request with the video link that shows what the talk says.

## Credit and licence

The talks, frameworks and ideas belong to [NFX](https://www.nfx.com) and its speakers. Watch the originals at [nfx.com/masterclass](https://www.nfx.com/masterclass).

The notes and the code in this repo are under the [Apache 2.0 licence](LICENSE). That licence does not cover NFX's videos, essays, name or logo.
