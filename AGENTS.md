# Agent instructions (Codex, Cursor, Claude Code, any agent)

This repo is a job-search workflow as agent skills. It contains no personal data.

- Start with `skills/job-search/SKILL.md`: it finds the user's config (or runs first-time setup) and decides which skill to run (application questions, resume bullets, cover letter, interview prep, mock interview, interview debrief, English speaking review).
- Then open `skills/{skill}/SKILL.md` and follow it.
- The user's material (resume, story bank, notes, dossiers) lives where their config points: `~/.config/job-search/config.md` by default. Sources may be local paths or URLs; read them fresh each run.
- Name your notes with your agent name (`agent_tag`, e.g. `Codex`), never edit other agents' notes or the user's own, and append to dossiers only as described.
- Steps that mention tools you don't have (SendUserFile, the Skill tool, artifact pages): skip them.
