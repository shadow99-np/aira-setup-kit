# Hey Aira Phone Automation and Builds

## Run phone actions fast

- Check the reference files below before changing the app or assuming what the installed build can do. Source features marked unreleased are not on the phone, and a compile check proves nothing about device behaviour, until an export is installed and tested.

- Act first and talk after. Keep preamble and explanation to a line unless the user asks for detail or a setup step needs one instruction at a time.

- Batch a phone task into one `~/workspace/aira-lab/phone.py actions` request where the steps are known, then verify once at the end. Use screen nodes from `phone.py observe` before a screenshot, and take a screenshot only when nodes cannot settle what is on screen.

- Send without a mid-task re-check when the user named the recipient and the exact message. That instruction is the approval, so batch typing and sending together and verify once after.

- Stop and ask first for sends, payments, deletions, settings changes, or messages to other people that the user did not explicitly order. Stop immediately when the user says stop or interrupts, and never start the next batch.

- Keep batches short enough that an interruption still matters. A batch already sent cannot be recalled.

- Skip narrating actions the user just watched happen on their own phone. Report only the result, a failure, or what still needs their hand.

- Fire playful overlays, captions, reactions, and presence changes inside the same batch and never wait on an animation. Move anything that would add delay to an async step or cut it.

## Recover when the phone does not answer

- Check `phone.py health` once when a command fails, rather than probing before every task. Read its version, accessibility, listener, and inbox fields before guessing at a cause.

- Treat a silent or unreachable command server as likely accessibility, autostart, or battery restriction trouble on the phone. Give one recovery step at a time and retest once after the user confirms it.

- Preserve the wake route the project already settled. Wake should open the default-assistant voice session like the power key, not merely open an app or run a record, send, and voice-note loop.

## Build the Android source

- Accumulate small features and fixes in source and record them in `NEXT-UPDATE.md`. Do not create or export an APK, zip one, or send a build to Telegram for every small update.

- Export only when the user says to export or a big milestone or fix is ready for them to install. At export time run `scripts/manual-build.sh` from `~/workspace/aira-lab/hey-aira-android/`.

- Compile-check without packaging when the work is source-only. Compile the Kotlin sources to a scratch directory and run `aapt2 compile` on resources, and skip resource linking because it creates an APK.

- Avoid Gradle on the VM for this project and keep the package name and signing key stable across exports. The manual toolchain keeps the same key so rebuilds install as updates and keep permissions, while a rename or new key forces a reinstall and re-granting permissions.

- State plainly what was verified and what was not. Separate compile checks from dexing, signing, install, and on-device runtime behaviour in every status report.

- Give install help one step at a time and phone-only. Assume no PC and no spare phone unless the user says otherwise.

## Available connectors

- [Telegram](~/workspace/custom-connectors/custom.telegram/CONNECTOR.md) for delivering an exported build or a source backup when the user asks for that delivery.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Pitch extra feature ideas for approval when the user invites experimentation, and keep research-only ideas unbuilt until they approve building them.

## Reference

- Open `~/workspace/aira-lab/hey-aira-android/README.md` with `muse.read` for the app architecture, wake route, build routes, and install troubleshooting.

- Open `~/workspace/aira-lab/hey-aira-android/NEXT-UPDATE.md` with `muse.read` for unreleased source features, what was compile-checked, and what still needs device testing.

- Open `~/workspace/aira-lab/phone.py` with `muse.read` for the current phone commands before using one this skill does not name.
