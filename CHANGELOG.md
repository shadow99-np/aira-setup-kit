# Hey Aira — every feature

Complete public-safe feature list for Hey Aira up to **v0.4.8**
(the installed launch build, 26 December 2026), grouped by what
Aira can do — no version-by-version history. Anything not in
v0.4.8 is kept separate under [Coming next](#coming-next-not-included-yet).
**Verified** = tested live on the owner's Redmi Note 14.
Download: [v0.4.8 APK](https://github.com/shadow99-np/aira-setup-kit/releases/tag/v0.4.8)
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
- Highlight & Explain: small highlight + side definition card,
  plus the Orbit style (orange dot, leader line to a side card,
  multi-step tours through code lines, scan mode). On-device test
  showed the Orbit card rendering far too large — fix is in
  Coming next, not in v0.4.8.

## Presence — chibi and overlays

- Animated full-body chibi living on screen: walk/climb/peek/
  play, tap menu, double-tap to call, pin anywhere, petting and
  play interactions, reactions, idle-life behaviours.
- Chibi momentum and personality: spring movement (acceleration,
  overshoot, settle), anticipation, follow-through,
  squash-stretch, frame-by-frame in-betweens, mood/personality
  behaviour routes, edge-anchored peek/climb/descend with
  rope/ladder/vine/ribbon/parachute/slide props (no floating out
  of air), clean grouped tap menu. Preview was approved by the
  owner before implementation; presence summon verified on
  device. Owner judged the animation too much — tone-down is in
  Coming next.
- Captions (multiple styles, verified live), paw cursor,
  drawing/playground overlays, reaction presets, on-screen task
  checklist, clear-screen overlay command, proactive pop-up gate.
- Professional tabbed app UI — clear sections and navigation
  with proper buttons, not one endless scrolling screen.
- Proper avatar and expressions — a real animated character
  with quality artwork, no basic symbol/emoji placeholders.

## Calls

- SIM call secretary, real multi-turn conversation verified:
  auto-answer on the owner's SIM (call-companion registration,
  shell audio capture/injection, no root, not default dialer),
  main-brain replies with honest fillers, transcript. Aira
  identifies as an AI assistant and never impersonates the owner.
  Speech-clarity improvements shipped in v0.4.8 (segment
  collection, pre-roll with echo guard, adaptive VAD,
  resample/normalise); clarity retest pending.
- VoIP call joining/receiving prototype (Messenger/WhatsApp/
  Instagram): only when invited/armed, Aira identifies herself,
  instant stop/takeover, no recording retention. First Messenger
  test: she auto-answered and turned speaker on but did not talk
  (Android silenced her room mic while Messenger owned it).
  The fix is in Coming next, not in v0.4.8.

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
  showcase, Download v0.4.8 and Star-on-GitHub calls to action.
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

In source and compile-checked only; no APK exported. These need
the next export/install plus device retest before being claimed
as working, and are not included in the feature list above.

- **Orbit Highlight small-card fix** — Orbit becomes the default
  style; small simple side card (one-line title, no oversized
  buttons, no chibi protruding), orange leader line and dot
  always drawn.
- **VoIP pick-up fix** — no mid-call consent ask (owner's standing
  consent to pick up his calls; Aira identifies as his AI
  assistant and talks, leaves on refusal without hanging up) and
  a shell-UID capture fallback when the room mic is silenced,
  closing immediately if capture would silence the call app.
  Which capture route carries Messenger audio on this phone, and
  whether speaker speech reaches the caller, is unverified.
- **Chibi animation tone-down** — agreed with the owner (calmer,
  still playful, anti-repetitive); implementation pending.

## Not done yet

- Front camera/switch/live frames and camera speed; SIM clarity
  retest; wake thresholds; MiniCPM5 downloads/speed/heat;
  welcome popup links; locked update check/download flow retest.
- YouTube channel / Episode 1 Short upload.
- Virtual-display tap injection reliability; YouTube/clipboard
  typing recipe; screen-recording capture of Aira's voice.
