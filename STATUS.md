# Aira status — 28 December 2026

Public-safe status snapshot. Hey Aira **v0.4.8 Launch Update is
the stable download** in this repo's
[Releases](https://github.com/shadow99-np/aira-setup-kit/releases/tag/v0.4.8).
Newer builds are in device testing on the owner's phone and are
not published yet; they replace v0.4.8 only after passing that
test. Website https://hey-aira.vercel.app/; licence GPL-3.0.
Full feature list: [CHANGELOG.md](CHANGELOG.md).

## In device testing (not published)

- Newer Hey Aira builds after v0.4.8, including: living chibi
  (16 frame-by-frame actions) + tic-tac-toe, API setup
  (Gemini/OpenAI/Anthropic/OpenRouter/custom, keys encrypted
  on-phone), GGUF model manager + Hugging Face download,
  per-mode chat/call brains, clean UI with System/Light/Dark and
  five-tab navigation, Jarvis core (Memory Vault, Autopilot with
  approval gates, routines/morning briefing), Orbit Highlight
  small-card fix, VoIP pick-up fix, mini-Aira think-leak/call
  fixes, IME typing/clipboard ladder, skill recorder, Bluetooth
  headset button controls with redial protection.
- Compile/build verified on the build machine; **on-device test
  pending** — features above are not yet claimed device-verified.
- Stable public download until testing passes: v0.4.8.

## Installed / verified (v0.4.8)

- Health verified (wake listening, Accessibility on, Shizuku-Next
  bound as main automation engine), caption overlay verified.
- **Camera eyes**: back camera verified live — owner granted
  Camera permission, Aira described the scene correctly. Front
  camera, switching, live frames and speed still to test.
- **SIM call secretary**: real multi-turn conversation verified;
  speech-clarity retest pending.
- **Virtual mini screen**: verified live (create/launch/screenshot,
  main screen untouched); tap injection not reliable yet.
- **Instagram** [@hey_aira_official](https://instagram.com/hey_aira_official):
  profile, bio, GitHub link, Episode 1 reel posted.
- **In-app auto-update**: source locked to this repo
  (`update.json` + Releases), verified download, owner confirms
  install — never silent.

## Working rule: background-first

If a task can run in the background or on the virtual mini screen, do
it there and **do not take over the owner's main screen**.

## Not done yet

- Device test of the next build (chibi, brains, Jarvis core,
  headset, UI themes, highlight, VoIP, IME, skills, game),
  then publish it as the new stable release.
- Front camera/switch/live frames, camera speed, SIM clarity,
  wake thresholds, MiniCPM5 speed/heat.
- YouTube channel / Episode 1 Short upload.
