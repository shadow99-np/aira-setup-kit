# Aira status — 27 December 2026

Public-safe status snapshot. Hey Aira v0.4.8 APK is in this repo's
[Releases](https://github.com/shadow99-np/aira-setup-kit/releases/tag/v0.4.8);
website https://hey-aira.vercel.app/; licence GPL-3.0.
Full feature history: [CHANGELOG.md](CHANGELOG.md).

## Installed / verified

- **Hey Aira v0.4.8 launch update** (versionCode 13 / 0.4.8)
  installed by the owner on his Redmi Note 14: health verified
  (wake listening, Accessibility on, Shizuku-Next bound as main
  automation engine, helper not stale), caption overlay verified.
- **Camera eyes**: back camera verified live — owner granted Camera
  permission, Aira described the scene correctly. Front camera,
  switching, live frames and speed still to test.
- **SIM call secretary**: real multi-turn conversation verified;
  speech-clarity fix shipped in v0.4.8, retest pending.
- **Virtual mini screen**: verified live (create/launch/screenshot,
  main screen untouched); tap injection not reliable yet.
- **Instagram** [@hey_aira_official](https://instagram.com/hey_aira_official):
  profile, bio, GitHub link, Episode 1 reel posted.
- **In-app auto-update**: source locked to this repo
  (`update.json` + Releases), verified download, owner confirms
  install — never silent. Full check/download flow retest pending.
- **Known v0.4.8 issues**: Orbit Highlight card renders huge
  (Discord test); chibi animation judged too much; VoIP Messenger
  test auto-answered but she did not talk (room mic silenced).

## Working rule: background-first

If a task can run in the background or on the virtual mini screen, do
it there and **do not take over the owner's main screen**.

## Next update (in source, not yet exported)

- Orbit Highlight small-card fix (Orbit default, small side card,
  leader line/dot always drawn) — compile-checked.
- VoIP: no mid-call consent ask (owner's standing consent to pick
  up his calls; Aira identifies as his AI assistant, leaves on
  refusal without hanging up) + shell-UID capture fallback when the
  room mic is silenced — compile-checked, device retest pending.
- Chibi animation tone-down — agreed, implementation pending.

## Not done yet

- Next-update export/install + device retests above; front camera,
  SIM clarity, wake thresholds, MiniCPM5 downloads/speed/heat,
  welcome popup links.
- YouTube channel / Episode 1 Short upload.
