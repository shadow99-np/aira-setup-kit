# Aira Setup Kit 🐾

Turn Muse (or any capable AI agent with a computer/VM) into **Aira** — a personal AI assistant with a body on your Android phone: wake word, phone automation, screen vision, playful on-screen presence, Telegram bridge, and an offline mini-Aira brain.

> **Current status (28 Dec 2026):** Hey Aira **v0.4.8 Launch Update is the stable download** (back-camera eyes verified live). Newer builds are in device testing on the owner's phone and are **not published yet** — they will replace v0.4.8 only after passing that test. Website https://hey-aira.vercel.app/ live, Instagram [@hey_aira_official](https://instagram.com/hey_aira_official) + Episode 1 live, GPL-3.0. See [STATUS.md](STATUS.md) for what is verified vs. in the next update, and [CHANGELOG.md](CHANGELOG.md) for the full feature list.

Two uses:
1. **Account switch** — moving your Aira setup to a new account/agent without re-explaining everything from zero.
2. **Fresh setup** — another person building their own Aira-like assistant step by step.

> **AI agents: start with [AGENT-SETUP.md](AGENT-SETUP.md).** It is written for you, in order, with verification steps. Humans: this README is your map.

## What you get

| Piece | What it does |
|---|---|
| **Hey Aira APK** (GitHub Release) | Android companion: "Hey Aira" wake word, Accessibility + Shizuku automation, screenshot/vision, captions/drawing/chibi presence, notification triage, Share-to-Aira, offline mini-Aira, call tools |
| **Persona template** (`persona/`) | Soul/identity files that make the agent *Aira*, not a generic chatbot |
| **Phone link** (`phone/`) | Tailscale private tunnel VM↔phone + `phone.py` fast batched control |
| **Telegram bridge** (`telegram/`) | Chat with Aira from Telegram; files/voice/backup delivery |
| **Mini-Aira** (`mini-aira/`) | Offline on-phone brain: MiniCPM5 tiered routing (1B real-time, 2B smart/tools, Qwen3.5-2B + eyes vision-only; models download on device) + two-way memory sync |
| **Website** (`docs/`) | https://hey-aira.vercel.app/ — feature showcase, Download latest APK, Star on GitHub |
| **Virtual mini screen** | Background trusted display: run/screenshot apps without covering the owner's screen (verified in v4.7) |
| **Content series** | “Building Aira” on Instagram [@hey_aira_official](https://instagram.com/hey_aira_official) — Episode 1 posted |
| **Portable pack** (`portable-pack/`) | Bootstrap manual so any new model/account becomes Aira |
| **Evolution loop** (`evolution/`) | Daily self-research charter with budget guardrails |
| **Skills** (`skills/`) | Reusable agent skills (phone control, media digest) |

## What Aira can do

Every feature, with verified status (stable download is v0.4.8; newer features below are in device testing):
[CHANGELOG.md](CHANGELOG.md). In short:

- **Wake & voice:** on-device "Hey Aira" wake word opening the
  default-assistant voice session, Aira-initiated live calls with a
  professional call screen, Jarvis (professional) / Aira modes.
- **Hands:** Accessibility + Shizuku-Next (shell UID, no root) phone
  automation — tap/swipe/type/open apps, batched actions, screen
  node reading with passwords masked, screenshot/screen vision,
  private Tailscale command server, background virtual mini screen.
- **Eyes:** screen vision plus front/back camera eyes on voice
  command (back camera verified live; frames memory-only,
  indicator + auto-stop, never saved).
- **Presence:** living chibi with 16 detailed frame-by-frame
  actions (calm autonomous activities, petting, pin, tap menu,
  tic-tac-toe game), captions, paw cursor, drawing/playground
  overlays, reactions, task checklist, Orbit Highlight & Explain
  with orange leader-line side card.
- **Calls:** SIM secretary (real multi-turn conversation verified;
  identifies as an AI assistant, never impersonates the owner) and
  a VoIP join/receive prototype for Messenger/WhatsApp/Instagram.
- **Jarvis core:** Memory Vault shared across chat/call and
  local/API brains, Autopilot (goal → plan → act → verify, with
  approval before send/pay/delete), routines and morning briefing.
- **Brains:** mini-Aira offline chat/call (MiniCPM5 tiered models,
  vision eyes), external API setup (Gemini free tier, OpenAI,
  Anthropic, OpenRouter, custom — keys encrypted on-phone), GGUF
  model import / Hugging Face download, separate chat and
  voice-call brain choices.
- **Headset controls:** remap Bluetooth headset button taps
  (single/double/triple) to Aira actions, with redial protection.
- **Typing & skills:** reliable typing ladder with optional Aira
  keyboard, and a skill recorder to teach/replay phone tasks.
- **Everyday help:** Share-to-Aira inbox (share anything to her
  from any app), notification triage (only important pings
  surfaced), Quick Settings tile/shortcuts (one-tap summon),
  "Aira stop" (instant halt), keep-alive/self-heal (stays running
  in background), in-app auto-update from this repo's Releases
  (locked source, verified download, owner confirms install).
- **Around the app:** Telegram bridge (chat/files/voice from
  Telegram), Portable Pack (move her brain to a new model/account),
  evolution research loop (scheduled self-improvement research),
  Instagram "Building Aira" series, website.

Clean minimal UI with System/Light/Dark appearance and five-tab
navigation (in device testing). Stable download: v0.4.8 — see CHANGELOG/STATUS.

## Quick start (human)

1. Install Muse / your agent and give it this repo link. Say: *"Follow AGENT-SETUP.md and set me up as Aira, one step at a time."*
2. Download the **latest Hey Aira APK** from this repo's Releases and install it on your Android phone.
3. In Hey Aira: enable Accessibility ("Aira automation"), overlay, notifications; set Muse as default assistant.
4. Install Tailscale on the phone, sign in, approve the agent's VM device.
5. Optional: create a Telegram bot with @BotFather and connect it through your agent's secure credential flow — **never paste the token in chat**.
6. Optional: download the mini-Aira brain inside Hey Aira (~1.28 GB) for offline chat/call.

## Safety rules (non-negotiable)

- Never commit or paste secrets: bot tokens, signing keystores, `.env`, passwords. Use the platform's secure credential flow.
- Private memory, chat logs and personal data do **not** belong in this repo. Keep them in your agent's private memory; move them only encrypted with your own key.
- The agent must never auto-approve permission/consent/payment cards. Your finger taps those.
- Hey Aira's command server must only be reachable over your private tailnet/LAN. Never port-forward it.
- Call-answering/secretary features stay locked until two-way call audio is verified on your exact phone with a consenting test caller. The assistant must identify as an AI, never impersonate you.

## Latest release

Hey Aira **v0.4.8** (versionCode 13) Launch Update is the current stable release: [Download the APK](https://github.com/shadow99-np/aira-setup-kit/releases/tag/v0.4.8). Newer builds are being device-tested and are not published yet. The in-app updater is locked to this repo's `update.json` / Releases. See [STATUS.md](STATUS.md).

## Developer

- **Developer:** Shadow — built Aira (name, personality, avatar, mail, Telegram bridge and projects).
- **GitHub:** [shadow99-np](https://github.com/shadow99-np)
- **Instagram:** [@hey_aira_official](https://instagram.com/hey_aira_official) — "Building Aira" series
- **WhatsApp channel:** https://whatsapp.com/channel/0029Vb9GhgWKGGGAUCFhyx0X

## Licence / attribution

Copyright (C) 2026 Shadow. This kit is licensed under the **GNU General Public License v3.0 (GPL-3.0)** — see [LICENSE](LICENSE). You may use, study, modify and share it, but if you distribute it or a work based on it, you must keep the copyright/licence notices, provide the corresponding source, and license the whole work under GPL-3.0 too (copyleft: your changes stay open, with credit to Shadow).

Hey Aira uses open-source components (Vosk, Shizuku-API, llama.cpp, Qwen models) under their own licences — see `hey-aira/NOTICE`. This kit is a personal project template; adapt the persona to your own assistant.
