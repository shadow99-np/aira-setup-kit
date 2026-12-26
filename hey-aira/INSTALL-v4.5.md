# Hey Aira v4.5 — install & setup checklist (Boss, 26 Dec 2026)

One step at a time. Tick each before moving on. APK arrives in Telegram
as `hey-aira-debug-v4.5.zip` (zip because APK > Telegram bot 50 MB limit).

## Install
- [ ] 1. Download the zip from Telegram, extract `hey-aira-debug-v4.5.apk`.
- [ ] 2. Tap the APK → Install (allow "install unknown apps" for your
      file manager/Telegram if Android asks). It updates v4.4 in place —
      same signature, settings kept.
- [ ] 3. Open **Hey Aira** once. Check top card shows version 0.4.5.

## Core permissions (one-time)
- [ ] 4. **Accessibility**: in-app banner/card → turn ON "Aira automation"
      (HyperOS may have switched it off during update).
- [ ] 5. **Shizuku**: make sure Shizuku-Next is RUNNING (wireless debugging),
      then in Hey Aira "Shizuku — main engine" card tap **Approve** →
      allow in Shizuku-Next. Status should show uid 2000.
- [ ] 6. **Notification access**: Notification triage card → grant access
      (OTP content is always hidden, never captioned/stored).
- [ ] 7. **Keep Aira alive**: tap battery **No restrictions** and
      **Autostart** ON (HyperOS). Lock Hey Aira in Recents.
- [ ] 8. Say **"Hey Aira"** — she should wake into a live call.

## Mini-Aira offline brain
- [ ] 9. "Mini-Aira — offline brain" card → **Download brain (1.28 GB)**.
      Wi-Fi recommended. Resumable if interrupted; SHA-256 verified.
- [ ] 10. Skip the optional Vision eyes download (668 MB) for now —
      vision snapshot is not enabled in this build; text/call/automation
      work offline without it. Saves storage.
- [ ] 11. Test: aeroplane mode ON → Chat offline / Call offline → ask her
      something, then "open YouTube and search …" (automation needs
      Accessibility on). Aeroplane mode OFF after.

## SIM call secretary (diagnostic first — auto-answer stays OFF until verified)
- [ ] 12. Turn OFF HyperOS auto call-recording and XiaoAi call assistant
      if enabled (they can grab call audio first → one-way calls).
- [ ] 13. Call diagnostic card → **Prepare** (registers Aira as call
      companion via Shizuku; your dialer stays default) → **Probe**.
      Read the route/conflict report.
- [ ] 14. Test call with a consenting caller (friend/family who knows):
      they call you → diagnostic **Answer** → audio test. Check verdict
      table: detect / answer / hear caller / speak to caller /
      simultaneous. If one route fails, try the other route and repeat.
- [ ] 15. Only if hear + speak + simultaneous all verify: enable a
      secretary mode (start with **Unknown numbers** or **Busy**) and set
      greeting/instructions. Aira always introduces herself as your AI
      assistant, never shares OTP/banking/private info, and you can
      take over anytime.
- [ ] 16. Outgoing test: ask Aira to call a consenting contact with a
      simple goal; check the post-call summary arrives.

## If something misbehaves
- Rollback: call diagnostic card → **Rollback** unregisters the call
  companion instantly. Secretary modes can be switched OFF in-app.
- "Aira stop" halts automation. Long-press chibi hides her.
- Tell big Aira exactly which step failed + what the card/verdict showed.
