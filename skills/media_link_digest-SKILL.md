# Media Link Digest

Use when Boss shares a video/reel/podcast link and wants to know what it
says, a summary, or a saved copy. Installed 2026-12-26 (Evolution session 1).

## Tools

- yt-dlp 2026.12.12: `~/workspace/toolchains/yt-dlp-2026.12.12/yt-dlp`
  (Unlicense; 1,756 extractors verified). Needs a JS runtime for some
  YouTube formats: pass `--js-runtimes node` (node is on PATH).
- Transcription: faster-whisper venv `~/workspace/venvs/transcribe`,
  model `~/workspace/models/whisper-small`; see
  `~/workspace/telegram-bridge/TRANSCRIPTION.md`. ~15-25s per short clip;
  never run parallel transcriptions.
- uv 0.14.0: `~/workspace/toolchains/uv-0.14.0/uv` with
  `UV_CACHE_DIR=~/workspace/toolchains/uv-cache` for any new venv/tool.

## Flow

1. Metadata first, no download:
   `yt-dlp --js-runtimes node --skip-download --print "%(title)s | %(uploader)s | %(duration)s s" <url>`
2. Prefer existing subtitles when present:
   `yt-dlp --skip-download --write-subs --write-auto-subs --sub-langs "en.*,ne.*" -o /tmp/<slug>.%(ext)s <url>`
3. Otherwise fetch audio only (small, fast):
   `yt-dlp --js-runtimes node -x --audio-format mp3 --audio-quality 5 -o /tmp/<slug>.%(ext)s <url>`
   then transcribe with the faster-whisper venv (auto language; Boss mixes
   English/Nepali). Include a brief "heard you say..." style caveat for
   names the transcript may garble.
4. Summarise for Boss briefly; offer the transcript/file only if useful.
   Save to Telegram storage only when he asks or it is a backup.

## Limits

- Only fetch media Boss asked for / has the right to keep; no bulk
  scraping, no paywall/DRM circumvention, no logged-in cookie extraction.
- If an extractor breaks, update yt-dlp to a newer pinned release
  (verify SHA2-256SUMS) rather than using nightly builds.
- Long videos: check duration first; warn before a long download/transcribe.
