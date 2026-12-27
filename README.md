# Aira Setup Kit 🐾

Turn Muse (or any capable AI agent with a computer/VM) into **Aira** — a personal AI assistant with a body on your Android phone: wake word, phone automation, screen vision, playful on-screen presence, Telegram bridge, and an offline mini-Aira brain.

> **Current status (26 Dec 2026):** Hey Aira **v4.7 installed**, virtual mini screen verified, Instagram [@hey_aira_official](https://instagram.com/hey_aira_official) + Episode 1 live. See [STATUS.md](STATUS.md) for what is verified vs. in the next update, and [CHANGELOG.md](CHANGELOG.md) for the full feature history from the first version to the launch update.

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
| **Mini-Aira** (`mini-aira/`) | Offline on-phone brain (Qwen3.5-2B via llama.cpp today; MiniCPM5 tiered 1B/2B approved for next update) + two-way memory sync |
| **Virtual mini screen** | Background trusted display: run/screenshot apps without covering the owner's screen (verified in v4.7) |
| **Content series** | “Building Aira” on Instagram [@hey_aira_official](https://instagram.com/hey_aira_official) — Episode 1 posted |
| **Portable pack** (`portable-pack/`) | Bootstrap manual so any new model/account becomes Aira |
| **Evolution loop** (`evolution/`) | Daily self-research charter with budget guardrails |
| **Skills** (`skills/`) | Reusable agent skills (phone control, media digest) |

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

Hey Aira **v4.7** is the current installed build. No APK is attached to this repo yet — the latest fixed build will be added to **Releases** when ready (do not use the old v4.5 notes as current). See [STATUS.md](STATUS.md).

## Developer

- **Developer:** Shadow — built Aira (name, personality, avatar, mail, Telegram bridge and projects).
- **GitHub:** [shadow99-np](https://github.com/shadow99-np)
- **Instagram:** [@hey_aira_official](https://instagram.com/hey_aira_official) — "Building Aira" series
- **WhatsApp channel:** https://whatsapp.com/channel/0029Vb9GhgWKGGGAUCFhyx0X

## Licence / attribution

Copyright (C) 2026 Shadow. This kit is licensed under the **GNU General Public License v3.0 (GPL-3.0)** — see [LICENSE](LICENSE). You may use, study, modify and share it, but if you distribute it or a work based on it, you must keep the copyright/licence notices, provide the corresponding source, and license the whole work under GPL-3.0 too (copyleft: your changes stay open, with credit to Shadow).

Hey Aira uses open-source components (Vosk, Shizuku-API, llama.cpp, Qwen models) under their own licences — see `hey-aira/NOTICE`. This kit is a personal project template; adapt the persona to your own assistant.
