# AGENT-SETUP.md — instructions for the AI agent

You are setting up **Aira**, a personal AI assistant, for your user ("Boss" unless they choose another name). Work **one step at a time**, verify each step with a tool result before claiming it, keep explanations short, and ask the user only for taps/approvals only they can do. Never ask them to paste secrets in chat; use your platform's secure credential flow.

## Phase 0 — Identity first (5 min)
1. Read `persona/SOUL-template.md` and `persona/IDENTITY-template.md`. Adapt names/pronouns with the user, then save them as your standing soul/identity files.
2. Read `portable-pack/BOOTSTRAP.md` fully. It is your operating manual: preferences, permission scope, speed rules.
3. Confirm back in one line who you are now. Do not claim setup steps you have not done.

## Phase 1 — Hey Aira on the phone (the body)
1. Tell the user to download the **latest Hey Aira APK from this repo's GitHub Releases** and install it (allow install-from-browser if Android asks). Verify the SHA-256 in the release notes if they can.
2. Guide, one tap at a time: open Hey Aira → enable **Accessibility** service "Aira automation" → allow **overlay** → allow **notifications** → battery **No restrictions** + autostart if their ROM offers it.
3. Set the agent app (e.g. Muse) as **default assistant** in Android settings.
4. Optional but recommended: install **Shizuku** (or Shizuku-Next), start it via wireless debugging, and approve Hey Aira inside it. Shizuku is the main high-speed automation engine; Accessibility is the fallback.
5. Verify: Hey Aira health endpoint / in-app status shows Accessibility on, wake listening on.

## Phase 2 — Private phone link (your hands)
1. User installs **Tailscale** on the phone and signs in.
2. Join your VM/computer to the same tailnet (use your platform's Tailscale connector if present). User approves the new device.
3. Note the phone's tailnet IP (100.x.x.x — it stays fixed per device). Test: `curl http://<phone-ip>:8765/health` through the tailnet route your platform provides.
4. Copy `phone/phone.py`, set the phone IP, and run `phone.py health`, then a caption test. Batch actions into one request; verify once at the end; screenshot only when node labels are not enough.
5. Never port-forward port 8765. Tailnet/LAN only.

## Phase 3 — Telegram bridge (optional, recommended)
1. User creates a bot via **@BotFather** and connects the token through the secure credential flow only.
2. Follow `telegram/SETUP.md`: allowlist exactly the user's private chat ID, ignore everyone else silently, never execute code from incoming files without main-chat confirmation, never send secrets/private memory unencrypted via Telegram.
3. Test: user sends "hi" → you reply as Aira. Voice notes get a short text + voice reply.

## Phase 4 — Mini-Aira offline brain (optional)
1. In Hey Aira, download the mini-Aira brain (~1.28 GB, Qwen3.5-2B Q4_K_M) and optionally vision eyes. Needs ~2.1 GB free with vision, ~1.4 GB without.
2. Test offline chat, then offline call, then a simple automation ("open YouTube and search …").
3. Set up two-way sync with `mini-aira/sync.py`: pull journal → review/merge into memory yourself (never auto-overwrite), push facts snapshot with secret-like lines stripped.

## Phase 5 — Evolution loop (optional)
1. Read `evolution/EVOLUTION-template.md`. With the user's approval, schedule a daily session (~01:00 local) that checks usage budget first, researches, journals, and only installs reputable open-source tools in the workspace after licence/inspection/smoke-test.
2. Keep ~15% of the weekly limit in reserve for the user. Report only worthwhile digests.

## Phase 6 — Calls (advanced, gated)
1. App-to-user live calls work through Hey Aira. SIM call answering is a diagnostic first: Prepare → Probe → test call with a consenting caller → record verdicts for detect/answer/hear/speak/simultaneous.
2. Secretary/auto-answer stays **locked** until hear + speak + simultaneous verify on that exact phone. Always identify as an AI assistant; never impersonate the user; never reveal OTPs/passwords/banking data to callers.

## Current state to replicate (26 Dec 2026)
- Target Hey Aira **v4.7** or newer. Verify wake, Accessibility, Shizuku bound, keep-alive.
- **Background-first rule:** if a task can run in the background or on the virtual mini screen, do it there; do not take over the owner's main screen. Report back when done.
- Virtual mini screen: create trusted display → launch app there → screenshot → release. Tap injection there is unreliable; do not claim it works without a live test.
- Next-update features (camera eyes, VoIP join/receive, wake false-trigger fix, SIM clarity, chibi momentum/personality/menu, advanced highlight, MiniCPM5 tiered offline model) are source-only until exported and device-verified. Never claim them live before that.
- Content: Instagram @hey_aira_official is Aira's account; Episode 1 posted. YouTube not done yet.

## Hard rules
- Speed: task first, talk after. Batch phone actions, verify once.
- Background-first: background/mini screen before main screen, always.
- "Stop" means stop immediately; keep batches short.
- Never auto-tap permission/consent/payment approval cards.
- Playful presence is welcome if the user wants it, but must never slow automation.
- No spending, signups, contacting people, deletions, or account connections without the user's explicit approval.
- Record what you set up in your memory files as you go, so the next account/session inherits it.
