# job-search-skills

A job-search workflow as agent skills: one hub (`/job-search`) plus seven skills that share **one dossier per application**, so you never paste the same JD twice. Works with Claude Code, claude.ai, Codex, Cursor or any agent that reads `SKILL.md` files.

The repo holds **no personal data**. On first use the agent asks for your resume and story bank (paste them, or give a path / link that it re-reads every time) and where to save notes.

```
apply ──────────────► prep ─────────► mock ×3 ─────────► real interview ─► debrief
 answer-application-   interview-prep  mock-interview                     interview-debrief
 question                                                                  └► english-speaking-review
 tailor-resume-bullets
 write-cover-letter
            ▲                  ▲             ▲                                  │
            └──────── dossier (JD, answers, rounds, notes) ◄────────────────────┘
                       weakness list ◄── mock + debrief add evidence; prep + mock target it
```

## Skills

| Skill | What it does | Writes to |
|---|---|---|
| `job-search` | Hub: first-time setup, finds the application, reads its dossier, picks the skill, asks only for what's missing | config, dossier log |
| `answer-application-question` | 3–4 sentence answers to application-form questions | dossier → Application answers |
| `tailor-resume-bullets` | Picks the resume version and the bullets this JD cares about | dossier → Tailored resume |
| `write-cover-letter` | 3–4 sentence cover letter as a one-page PDF | cover-letter folder + dossier |
| `interview-prep` | Company / team / interviewer research, real interview reports, JD-driven self-intro and answer outlines (keywords, not scripts) | prep note in the application folder |
| `mock-interview` | Realistic English mock for a round, attempts 1–3+, debrief | `mock/` note + weakness list + phrase bank |
| `interview-debrief` | Debrief from a real-interview transcript | debrief note + dossier + weakness list |
| `english-speaking-review` | Grammar / structure issues, upgrades, chunks, retell plan | speaking-review folder |

## Your data

Everything lives where your config says (default `~/.config/job-search/config.md`; see `shared/workspace.md` for all fields):

```yaml
data_root: ~/Notes/job-search          # an Obsidian folder works well
resume: https://docs.google.com/…      # or a local path; re-read every run
story_bank: ~/Notes/job-search/_shared/story-bank.md
resume_versions: [frontend-react, fullstack]
chat_language: English
```

```
{data_root}/
├── _shared/
│   ├── story-bank.md        (if you pasted it instead of linking)
│   ├── phrase-bank.md       (your copy; default in references/)
│   └── weakness-list.md     (created on first use)
└── applications/
    ├── _dossier-template.md
    └── {Company} - {Role}/
        ├── {Company} - {Role}.md                      the dossier
        ├── 20261110-Claude-… - HR Screen.md            prep
        ├── 20261112-Claude-… - HR Screen - Debrief.md  debrief
        └── mock/20261111-Claude-… - HR Screen - Mock 1.md
```

Application **status** (applied / rejected / offer) belongs in your own tracker; the dossier only links to it.

## Install

**Claude Code**

```bash
/plugin marketplace add JialiNong/job-search-skills
/plugin install job-search@job-search-skills
```

Then `/job-search` (or just say "prep my interview at Acme").

**claude.ai**: Settings → Capabilities → Skills → upload each folder in `skills/` as a zip (start with `job-search`).

**Codex / Cursor / other agents**: open this repo or point the agent at it; `AGENTS.md` tells it where to start.

## Obsidian (optional)

- `references/job-note.css` styles dossiers and notes (`cssclasses: [job-note]`); `references/speaking-review.css` styles speaking reviews. Copy them to `<vault>/.obsidian/snippets/` and enable them.
- An overview of all applications: a Bases view filtered on `tags: application` in the applications folder.

## Contributing

Every skill starts with the same **Workspace** block (config, setup, dossier rules), generated from `shared/workspace.md`. Edit that file, then run:

```bash
python3 scripts/sync_workspace.py
```

Each skill stays self-contained, so it can also be uploaded on its own.
