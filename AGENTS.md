# For agents

This repo holds one agent skill, `nfx-startup-playbook`: notes on 103 NFX startup videos, sorted by the question a founder is facing. This file is for an agent that has been pointed at the repo.

## If you were asked to install it

Run the command for the agent you are. Each one installs the same skill.

| You are | Run |
| --- | --- |
| Claude Code | `claude plugin marketplace add benjang032/nfx-startup-playbook`, then `claude plugin install nfx-startup-playbook@nfx-startup-playbook` |
| Codex | `codex plugin marketplace add benjang032/nfx-startup-playbook`, then `codex plugin add nfx-startup-playbook@nfx-startup-playbook` |
| Any other coding agent | `npx skills add benjang032/nfx-startup-playbook` |
| An agent with the GitHub CLI and no `npx` | `gh skill install benjang032/nfx-startup-playbook nfx-startup-playbook` |

If none of these fits, copy the folder `skills/nfx-startup-playbook` into your skills directory and keep its name.

After installing, tell the person that it is installed, that it takes effect in a new session, and that they can ask a startup question as usual.

## If you were asked a startup question and have this repo open

Read `skills/nfx-startup-playbook/SKILL.md` and follow it. It says which file to read for each kind of question and how to answer.

## If you were asked to change the repo

- The notes in `skills/nfx-startup-playbook/references` are the source. `nfx-startup-playbook.md` and `dist/` are built from them, so never edit those by hand.
- Run `python3 scripts/build.py` after any change to the skill. It generates the note index, checks citations, refreshes contents lists and rebuilds the standalone guide and ZIPs. Run `python3 -B -m unittest discover -s scripts` against the result.
- Raise `version` in both `plugin.json` and `.claude-plugin/plugin.json` for a change people should receive. The build fails if the two differ. For a release, build and test from the tagged commit. Give later changes a new version and leave existing assets intact.
- Check the result with `claude plugin validate --strict .` and run the questions in `evals/` with `claude plugin eval . -j 4 --no-publish`.

Rules for the notes:

- Check each claim against its linked passage. For a clip without captions, cite the related essay directly and distinguish anything verified from the audio. Never invent a timestamp.
- The notes paraphrase. They do not quote the speakers, and the repo holds no transcripts.
- A line that is the note-taker's judgement starts with "Editor's view".
- Each note's header gives `recorded` as well as `published`, because many talks were uploaded years after they were given.
- Write plainly. One idea per sentence, and no claim the video does not support.
