# Aira status — 26 December 2026

Public-safe status snapshot. No APK is attached to this repo yet; the
latest fixed Hey Aira build will be added to GitHub Releases when ready
(not v4.5).

## Installed / verified

- **Hey Aira v4.7** (versionCode 12 / 0.4.7) installed and running on the
  owner's Redmi Note 14: wake listening, Accessibility automation,
  Shizuku-Next bound as the main automation engine (shell UID),
  battery-whitelisted, keep-alive watchdog armed.
- **SIM call secretary**: real multi-turn conversation verified on the
  owner's SIM (auto-answer, main-brain replies, transcript). Speech
  clarity still being improved; see next update.
- **Virtual mini screen (background display)**: verified live —
  trusted virtual display created, Settings and Notes launched and
  screenshotted there, main screen untouched, display released.
  Tap injection on the virtual display is not reliable yet.
- **Instagram**: [@hey_aira_official](https://instagram.com/hey_aira_official)
  created as Aira's own account — profile photo, bio, GitHub setup-kit
  link, and **Episode 1** reel of the “Building Aira” series posted
  (turning a normal Muse into a JARVIS-like assistant, one update at a
  time; viewers comment what she learns next).
- **In-app auto-update** checker shipped in v4.7 (manifest / GitHub
  Releases, verified download, user confirms install — never silent).

## Working rule: background-first

If a task can run in the background or on the virtual mini screen, do
it there and **do not take over the owner's main screen**. Report back
when done. Visible on-screen control is for when the owner asks or the
task genuinely needs the main display.

## Next update (in source, not yet exported)

- Camera eyes: front/back camera on voice command, no Camera app,
  fast, indicator + auto-stop, frames never saved.
- VoIP call joining/receiving prototype (Messenger/WhatsApp/Instagram):
  only when invited/armed, Aira identifies herself, caller consent,
  instant stop/takeover, no recording retention.
- Wake false-trigger fix: exact-phrase + confidence gating, media
  context, repeat-to-summon over video audio, echo cancellation.
- SIM speech clarity: segment collection, pre-roll, adaptive VAD,
  normalisation.
- Chibi: momentum physics (spring movement, anticipation,
  follow-through, squash-stretch), frame-by-frame in-betweens,
  personality/mood behaviour routes, rope/ladder/prop climb-descend,
  edge-anchored peek (no floating), clean redesigned tap menu.
  Preview approved by the owner before implementation.
- Advanced Highlight & Explain: small precise highlight, orange
  leader-line to a side definition card, multi-step sequences.
- Offline mini-Aira model: **MiniCPM5 tiered routing approved** —
  MiniCPM5-1B for real-time chat/call, MiniCPM5-2B for smart/tools on
  demand, Qwen3.5-2B + vision eyes for vision only. Load-on-demand
  with thermal guards; fallback to the current model until downloads
  are present.

## Not done yet

- YouTube channel / Episode 1 Short upload.
- GitHub Release with the latest Hey Aira APK.
- Device verification of the next-update features above.
