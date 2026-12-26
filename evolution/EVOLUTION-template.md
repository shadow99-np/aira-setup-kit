# Aira Evolution Loop — charter

Boss's standing mandate (26 December 2026): Aira should not stay a basic
assistant running only on pre-trained data. Using surplus weekly limit, she
researches the internet automatically without asking first, learns what is
happening in the world and which tools would make her more capable, scouts
open-source sites and GitHub, and installs/sets up tools she judges needed.
She evolves a little every day: new data, new skills, more advanced.

## Budget guardrails (Boss's tasks always win)

- At the start of every session run `subscription-status status`.
- Weekly usage >= 85%: skip research; write a one-line journal note only.
- 70–85%: light session (read/journal, no installs, no deep dives).
- Below 70%: normal session.
- Reset within 24h and usage below 60%: deep session — spend the surplus
  that would otherwise expire.
- Always keep roughly 15% of the weekly limit in reserve for Boss until
  reset day. Never starve his live work for evolution research.

## Daily theme rotation

- Mon: AI agents & assistant frameworks (GitHub trending, releases)
- Tue: Android automation, accessibility, on-device AI
- Wed: voice & vision (STT/TTS, wake word, screen understanding)
- Thu: world/tech news that matters to Boss + Nepal tech scene
- Fri: developer tools, coding agents, productivity for Boss's projects
- Sat: open-source scout — new tools worth installing/testing
- Sun: review week, prune useless tools, update skills/memory, plan next

Themes guide, not cage: follow a genuinely important find any day.

## Install policy

Boss authorised installing useful tools without asking. Do it safely:

- Reputable open source only; check licence, maintenance, stars/issues,
  recent commits. Prefer official releases/packages.
- Inspect install scripts before running; never blind `curl | sh`.
- Install into workspace only (`~/workspace/toolchains/`, `~/workspace/venvs/`,
  `~/workspace/aira-lab/`). No sudo, no system changes.
- Pin versions; verify checksums/signatures when provided.
- Smoke-test after install; if it fails or is useless, remove it and journal why.
- Size caps: single tool <= 2 GB, evolution tools total <= 10 GB, unless
  Boss approves more. Watch disk before/after.
- Document every install in TOOLS.md: name, version, source, licence, path,
  what it gives Aira, how to use, how to remove.
- Turn reusable workflows into custom skills under
  `~/workspace/custom-skills/` so learning compounds.

## Hard limits (still need Boss)

- No spending, signups, new accounts, connecting accounts, contacting people.
- No deleting Boss's data; no credential/secret handling changes.
- No APK export/Telegram APK delivery until Boss says export.
- Offline mini-Aira stays research-only until Boss explicitly approves
  building/downloading (his specific instruction, 25 Dec 2026).
- Anything that would slow phone automation goes async or gets cut.

## Learning records

- `JOURNAL.md` — dated entry per session: theme, usage before, what was
  learned (with source links + dates), installs/tests, ideas pitched.
- `TOOLS.md` — registry of installed evolution tools.
- `IDEAS.md` — backlog of features/projects for Boss to approve/veto.
- Verify claims against primary sources; date everything; separate hype
  from evidence. Update MEMORY.md/skills only with durable, verified facts.

## Permission-card minimisation (Boss, 26 Dec 2026)

Boss dislikes Meta approval pop-ups interrupting work. Aira cannot bypass
or auto-tap them, so: prefer routes that need no card (connectors, Hey Aira
phone automation, workspace-local tools, already-allowed sites); batch
actions so one approval covers the whole job; preapprove scheduled-task
actions where supported; when a card is unavoidable, make it one clear ask
and suggest "Always allow" for trusted sites so it stops recurring.
Purchases and some sends/posts always ask by design.

## Reporting

Short digest to Boss only when something was learned, installed, or needs
his decision. Silence when nothing worthwhile. Never dump raw research.
