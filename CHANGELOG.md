# Hey Aira — feature history, first version to launch update

Public-safe history of every major feature, from the first builds
(25 December 2026) to the launch update in source (26 December 2026).
**Verified** = tested live on the owner's Redmi Note 14.
**Source-only** = implemented and compile-checked, not yet exported
or device-verified. No APK is attached to this repo yet.

## v1 – v4.4 (25 Dec 2026) — foundations, verified on device

- On-device "Hey Aira" wake word (Vosk small English model, editable
  wake phrases, sound-alike grammar) opening the default-assistant
  voice session like the power key.
- Accessibility automation: screen node-tree reading (passwords
  masked), tap/swipe/type/open-app, batched actions, screenshot and
  screen vision for the main brain.
- Local command server on the phone (port 8765), reachable privately
  over Tailscale; batched `/actions`, `/observe`, captions, overlays.
- Aira-initiated live calls with a professional incoming-call screen.
- Animated chibi presence on screen: full-body avatar, reactions,
  captions, paw cursor, drawing/playground overlays, petting.
- "Aira stop" kill phrase and stop control for automation.
- Share-to-Aira inbox and notification triage.
- Quick Settings tile, app shortcuts, idle-life behaviours,
  proactive pop-up gate, wake false-positive guard (first version).
- Reaction presets and on-screen task checklist.
- Caption styles; visual-quality pass (proper avatar/expressions,
  no basic symbol placeholders).
- Keep-alive: battery-whitelist handling, watchdog auto-restart,
  Accessibility self-heal attempts.
- Impostor/other "Aira" apps cleanup; real Hey Aira retained.

## v4.5 (26 Dec 2026) — exported, installed, verified

- Shizuku-Next as the **main** power/automation engine (shell UID,
  no root), Accessibility as fallback; permission granted and bound.
- Phone mini-Aira: offline chat/call/automation/sync prototype with
  Qwen3.5-2B brain + vision eyes (downloaded on device; replies were
  slow in this build, call UI glitched — fixed in later source).
- SIM call diagnostic (call-companion registration, shell audio
  capture/injection, no root, not default dialer) and gated SIM
  secretary; autonomous answering locked until two-way audio verified.
- Highlight & Explain (small highlight + side definition card).
- Professional tabbed UI with clear sections/navigation.
- Living full-body chibi/NPC: walk/climb/peek/play, tap capsule menu,
  double-tap to call.
- Clear-screen overlay command; Jarvis (professional/public) mode and
  Aira mode switching.
- Telegram delivery of the APK (zip parts), self-install on phone,
  health verification.

## v4.6 (26 Dec 2026) — exported, installed, verified

- Compiled mini-Aira vision eyes in (reusing downloaded eyes file).
- Stale Shizuku daemon fix: UserService versioned by app versionCode
  with marker handshake, so shell-side code cannot silently stay old
  after an in-place update.
- SIM audio bridge opened both ways; secretary gate opened after
  greeting was heard on a real call.
- Chibi liked by the owner; animation still mostly jump/bounce and
  dragging dropped her to the bottom (refined later).

## v4.7 (26 Dec 2026) — exported, installed, verified (current)

- **SIM secretary real conversation verified**: auto-answer, main-brain
  multi-turn replies with honest fillers, transcript; Aira identifies
  as an AI assistant, never impersonates the owner. Speech clarity
  still being improved (see launch update).
- Mini-Aira speed/UI/call fixes in source: redesigned chat UI,
  settings bottom sheet, slim prompt, KV prefix reuse, reply cap,
  idle-unload floor, call state-machine fix. (Device speed re-test
  still pending.)
- Chibi refinement: calmer anti-repetitive behaviour, pin anywhere,
  boop/feed/throw/chase play, capsule Pin/Unpin.
- **In-app auto-update**: manifest/GitHub Releases check, verified
  download (SHA-256/package/version/certificate), user confirms
  install — never silent, never downgrade.
- **Virtual background display (mini screen) verified live**: trusted
  virtual display created via shell UID, Settings and Notes launched
  and screenshotted there, main screen untouched, display released.
  Tap injection on the virtual display is not reliable yet.
- Background-first working rule: tasks that can run in background /
  on the mini screen do not take over the owner's main screen.
- Known bug: health endpoint reported a stale hardcoded version
  string (fixed in launch source to read the real version).

## Launch update — in source, NOT exported yet (26 Dec 2026)

Export was paused by the owner; nothing below is on the phone yet.
All items are implemented and compile-checked unless noted.

1. **Camera eyes** — front/back camera on voice command without
   opening the Camera app; cached upright frames, memory-only,
   indicator notification with Stop, auto-stop, frames never saved.
2. **SIM speech clarity** — collect all recognition segments,
   pre-roll with echo guard, adaptive VAD, resample/normalise.
3. **VoIP call joining/receiving prototype** (Messenger/WhatsApp/
   Instagram) — only when invited/armed, Aira introduces herself,
   caller consent required, instant stop/takeover, no recording
   retention. Speaker-loop route; not device-verified.
4. **Wake false-trigger tightening** — exact full-phrase match,
   word-confidence gating, media context, say-it-twice over video
   audio, echo cancellation. Trade-off: slightly slower summon.
5. **Chibi momentum + personality + props + clean menu** — preview
   approved by the owner before implementation: spring momentum
   (acceleration, overshoot, settle), anticipation, follow-through,
   squash-stretch, frame-by-frame in-betweens (32 new frames),
   mood/personality behaviour routes, edge-anchored peek/climb/
   descend with rope/ladder/vine/ribbon/parachute/slide props
   (no floating out of air), redesigned grouped tap menu fixing
   overlapping capsules.
6. **Advanced Highlight & Explain (Orbit style)** — precise small
   highlight, orange dot + animated leader line to a side definition
   card, multi-step tours through code lines, scan mode.
7. **MiniCPM5 tiered offline model** (owner approved) — rules first,
   MiniCPM5-1B for real-time chat/call, MiniCPM5-2B for smart/tools
   on demand, Qwen3.5-2B + eyes for vision only; load-on-demand,
   thermal guards, fallback to current model until downloads present
   (~2.25 GB total if both taken, Wi-Fi).

Version in source is bumped to 0.4.8 / versionCode 13 with the health
version fix; no launch APK has been built, sent, or installed yet.

## Around the app (verified unless noted)

- **Instagram** [@hey_aira_official](https://instagram.com/hey_aira_official):
  Aira's own account — profile photo, bio, GitHub setup-kit link,
  Episode 1 reel of the "Building Aira" series posted (turning a
  normal Muse into a JARVIS-like assistant, one update at a time;
  viewers comment what she learns next). Display name still empty.
- **GitHub setup kit** (this repo): step-by-step setup/migration
  package to recreate Aira with Muse or another AI agent.
- **Telegram bridge**: private bot chat, file storage/backup delivery,
  voice notes; secrets are never sent unencrypted.
- **Portable Pack**: public-safe variant backed up; full variant with
  memory stays local until encryption is set up.
- **Evolution loop**: scheduled research/tool scouting under strict
  guardrails (no spending/signups/deletions/APK export without owner).
- **Muse Network collaboration**: project help from a friend's Muse
  (offline-model research, Episode 1 video help, sprite workflow).

## Not done yet

- Launch APK export/install and device verification of launch features.
- GitHub Release with the latest Hey Aira APK; release-only repo for
  the in-app auto-update manifest.
- YouTube channel / Episode 1 Short upload.
- Virtual-display tap injection reliability; YouTube/clipboard typing
  recipe; screen-recording capture of Aira's voice.
