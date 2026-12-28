# Hey Aira — every feature

Complete public-safe feature list for Hey Aira up to **v0.5.2**
(big update + crash fix, exported 27 December 2026; device test pending),
grouped by what Aira can do — no version-by-version history.
**Verified** = tested live on the owner's Redmi Note 14.
Download: [v0.5.2 APK](https://github.com/shadow99-np/aira-setup-kit/releases/tag/v0.5.2) — install v0.5.2, not v0.5.0/v0.5.1 (their main screen failed to open)
· Website: https://hey-aira.vercel.app/ · Licence: GPL-3.0

## Wake and voice

- On-device "Hey Aira" wake word (Vosk small English model,
  editable wake phrases, sound-alike grammar) opening the
  default-assistant voice session like the power key.
- Wake false-trigger tightening: exact full-phrase match,
  word-confidence gating, media context, say-it-twice over video
  audio, echo cancellation. (Thresholds still to verify on device.)
- Aira-initiated live calls — she can call the owner directly
  into a live conversation, with a professional incoming-call
  screen that looks like a real phone call.
- Jarvis (professional/public) mode and Aira mode switching —
  clean professional behaviour in front of people, playful with
  the owner.
- "Aira stop" — a kill phrase plus stop control that halts
  automation and overlays immediately when the owner says stop.

## Hands — phone automation

- Accessibility automation: screen node-tree reading (passwords
  masked), tap/swipe/type/open-app, batched actions, screenshot
  and screen vision for the main brain.
- Shizuku-Next as the main power/automation engine (shell UID,
  no root), Accessibility as fallback; permission granted and
  bound, verified. Stale-helper protection: the shell service is
  versioned with a marker handshake so it cannot silently stay
  old after an in-place update.
- Local command server on the phone (port 8765), reachable
  privately over Tailscale only; batched actions, observe,
  captions, overlays. Never port-forwarded.
- Virtual background display (mini screen), verified live:
  trusted virtual display created via shell UID, apps launched
  and screenshotted there, main screen untouched, display
  released. Tap injection on it is not reliable yet.
  Background-first rule: work that can run in background / on the
  mini screen does not take over the owner's main screen.
- Keep-alive — battery-whitelist handling, watchdog auto-restart
  and Accessibility self-heal attempts, so she stays running in
  the background instead of being killed by the phone.
- In-app auto-update locked to this repo (`update.json` +
  Releases fallback): only Check for updates / Download in the
  app, verified download (SHA-256/package/version/certificate),
  owner confirms install — never silent, never downgrade, no
  user-editable update address.
- First-open welcome popup (one-time) with developer credit,
  Instagram and WhatsApp channel links; permanent Developer/About
  card with the same links.

## Eyes — vision

- Screen vision: screenshot/observe so the main brain can see and
  act on what is on screen.
- Camera eyes: front/back camera on voice command without opening
  the Camera app; cached upright frames, memory-only, indicator
  notification with Stop, auto-stop, frames never saved.
  **Back camera verified live** — owner granted Camera permission
  and Aira correctly described the scene in front of it.
  Front camera, switching, sustained/live frames and speed still
  to test.
- Highlight & Explain: Orbit style by default — orange dot and
  leader line to a small side definition card (one-line title, no
  oversized card), multi-step tours through code lines, scan mode.
  Small-card fix included; device retest pending.

## Presence — chibi and overlays

- Animated full-body chibi living on screen: walk/climb/peek/
  play, tap menu, double-tap to call, pin anywhere, petting and
  play interactions, reactions, idle-life behaviours.
- Living chibi: 16 detailed frame-by-frame actions (idle, laptop,
  walk, pet, sit, sleep, peek, wave, play, feed, calm dance,
  reading, stretch, boba, gaming, heart hands) with smooth
  avatar-style animation, calm anti-repetitive autonomous activity
  rotation, tap-head petting, pin anywhere, clean tap menu.
  Preview approved by the owner; device test pending.
- Chibi tic-tac-toe game: she can invite you to play, varied
  moves (mostly smart, sometimes playful), persistent score and
  rematch.
- Captions (multiple styles, verified live), paw cursor,
  drawing/playground overlays, reaction presets, on-screen task
  checklist, clear-screen overlay command, proactive pop-up gate.
- Clean minimal app UI (website style): top bar with search and
  settings, five spacious bottom tabs (Home / Brain / Auto /
  Chibi / More), System / Light / Dark appearance.
- Proper avatar and expressions — a real animated character
  with quality artwork, no basic symbol/emoji placeholders.

## Calls

- SIM call secretary, real multi-turn conversation verified:
  auto-answer on the owner's SIM (call-companion registration,
  shell audio capture/injection, no root, not default dialer),
  main-brain replies with honest fillers, transcript. Aira
  identifies as an AI assistant and never impersonates the owner.
  Speech-clarity improvements (segment
  collection, pre-roll with echo guard, adaptive VAD,
  resample/normalise); clarity retest pending.
- VoIP call joining/receiving prototype (Messenger/WhatsApp/
  Instagram): only when invited/armed, Aira identifies herself,
  instant stop/takeover, no recording retention. First Messenger
  test: she auto-answered but did not talk (Android silenced her
  room mic while Messenger owned it). Fix included: no mid-call
  consent ask (owner's standing consent; she identifies as his AI
  assistant, leaves on refusal without hanging up) plus shell-UID
  capture fallback that closes if it would silence the call app.
  Device retest pending.

## Offline mini-Aira

- On-phone mini-Aira: offline chat/call/automation prototype with
  two-way memory sync when reconnected; redesigned chat UI,
  settings bottom sheet, slim prompt, KV prefix reuse, reply cap,
  idle-unload, call state-machine fixes.
- MiniCPM5 tiered routing: rules/fast-path first, MiniCPM5-1B for
  real-time chat/call, MiniCPM5-2B for smart/tools on demand,
  Qwen3.5-2B + vision eyes for vision only; load-on-demand,
  thermal guards, fallback to the current model until the
  MiniCPM downloads are present (~2.25 GB total if both taken,
  Wi-Fi). Models not downloaded yet on the owner's phone, so
  on-device speed/heat/persona are unmeasured.

## Jarvis core

- Memory Vault: on-phone memory (facts, preferences, projects,
  tasks, summaries) shared across chat and voice call and across
  local/API brains, so switching provider keeps her memory.
  Secret-like entries are rejected; memory never leaves the phone
  except to the brain provider you chose.
- Autopilot: give a goal, she plans, acts on the phone, verifies
  the result and replans if needed — with Approve/Deny confirmation
  before send/post/pay/delete/install/call steps, password/OTP
  typing refused, and instant stop.
- Routines: time/app/notification/battery/charger/headphones/Wi-Fi
  triggers running a goal, saved skill, caption or morning
  briefing (date, battery, open tasks, notifications).

## Brains — API, models, per-mode

- External API setup: add Gemini (free tier), OpenAI, Anthropic,
  OpenRouter or any OpenAI-compatible provider; multiple saved
  profiles, keys encrypted on-phone with Android Keystore, test
  connection, honest fallback to the local brain when offline.
- Model manager: import any GGUF model from a file, or download
  one from Hugging Face (pick file/quant, resumable download,
  checksum verification when provided).
- Per-mode brains: choose chat brain and voice-call brain
  independently — local model, imported model, or API provider
  for each.
- Mini-Aira fixes: no think-tag leakage, faster greetings/replies,
  call speech-recognition fallback, stuck-reply watchdog.

## Headset controls

- Bluetooth headset button controls: remap single/double/triple
  taps of play/pause and next/previous buttons to Aira actions
  (push-to-talk, stop speaking, screen capture, and more) via an
  active MediaSession, with a button-mapper settings screen, live
  last-press debug, auto-activate on headset connect, and redial
  protection options (turn off Phone calls for the headset, or an
  experimental gated call-redirection guard).

## Typing and skills

- Reliable typing ladder: focused-field detection, set-text,
  clipboard paste with restore, and an optional Aira keyboard —
  verified readback, password fields always refused, keyboard
  never auto-switched.
- Skill recorder: teach/save multi-step phone skills with
  parameters (typed text stored as placeholders, never literally)
  and replay them on command or from routines.

## Everyday help

- Share-to-Aira inbox — share text/links/files from any app
  straight to Aira for her to act on.
- Notification triage — she watches notifications and surfaces
  the important ones instead of every ping.
- Quick Settings tile and app shortcuts — one-tap ways to summon
  or control her from outside the app.
- Impostor-app cleanup — other fake "Aira" apps removed, the
  real Hey Aira retained.

## Around the app

- **Website**: https://hey-aira.vercel.app/ — "Convert a normal
  Muse into an assistant that controls everything", feature
  showcase, Download latest APK and Star-on-GitHub calls to action.
- **Instagram** [@hey_aira_official](https://instagram.com/hey_aira_official):
  Aira's own account — profile photo, bio, GitHub setup-kit link,
  Episode 1 of the "Building Aira" series posted (turning a normal
  Muse into a JARVIS-like assistant, one update at a time;
  viewers comment what she learns next).
- **GitHub setup kit** (this repo): step-by-step setup/migration
  package to recreate Aira with Muse or another AI agent, APK in
  Releases, licensed **GPL-3.0** (distributed derivatives keep
  credit, provide source, and stay GPL-3.0).
- **Telegram bridge**: private bot chat, file storage/backup
  delivery, voice notes; secrets never sent unencrypted.
- **Portable Pack**: public-safe variant backed up; full variant
  with memory stays local until encryption is set up.
- **Evolution loop**: scheduled research/tool scouting under
  strict guardrails (no spending/signups/deletions/APK export
  without the owner).
- **Muse Network collaboration**: project help from a friend's
  Muse (offline-model research, Episode 1 video help, sprite
  workflow).

## Coming next (not included yet)

- Remaining chibi animations (headphones, thinking, drawing,
  butterfly, surprised, plant watering), OCR/translate,
  reply-drafting overlay, camera/tunnel speed, virtual-display
  input, live vision, MCP server for other AIs, encrypted
  data-server sync.

## Not done yet

- v0.5.0 device test (living chibi, API/model/per-mode brains,
  Jarvis core, headset controls, UI light/dark, Orbit, VoIP,
  IME typing, skill recorder, tic-tac-toe); front camera/switch/
  live frames and camera speed; SIM clarity retest; wake
  thresholds; MiniCPM5 speed/heat.
- YouTube channel / Episode 1 Short upload.
- Virtual-display tap injection reliability; YouTube/clipboard
  typing recipe; screen-recording capture of Aira's voice.
