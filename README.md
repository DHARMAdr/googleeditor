# Google Editor

**Google Editor v1.0.0** is a modernized, offline-first AI video & shorts studio recreated from the complete **ShortsForge v0.36.0** core engine and algorithms, featuring an upgraded Obsidian Slate + Sky-Teal Pro-NLE interface, format preset chips, enhanced GGUF offline AI model management, and standalone installers for **Windows**, **macOS**, and **Android**.

No cloud required. No subscription.

## What's Inside (100% ShortsForge Core Preserved)
- **Automated Gameplay Highlight & Kill Detection**
  - **Valorant**: Pixel-level kill-feed outline reader (`killfeed.py`, `namefeed.py`, `picture.py`, `games/valorant.json`) for exact kills, doubles, triples, quadras, and aces.
  - **11+ Other Games**: Multi-game excitement/event detection (`gameaction.py`, `games/catalog.json`) covering **PUBG / BGMI**, **GTA V / GTA Online** (with WASTED screen detection), **X-Men / Marvel Rivals**, **Fortnite**, **Apex Legends**, **CS2**, **Call of Duty / Warzone**, **Free Fire**, **Overwatch 2**, **Minecraft**, and any generic game.
  - **Teach Tab**: Teach your own in-game name or character icons to improve accuracy on custom HUDs or lower-resolution footage.
- **Talking Video Viral Scoring**: Sentence alignment, Whisper word-timing captions, face-following speaker crop, topic segmentation, and viral profile scoring (`segments.py`, `scoring.py`, `topics.py`, `reframe.py`).
- **Multi-Shot Clipping & Combining**: Batch select, trim, change aspect/fit/resolution/fps, toggle kill pop-up layers, generate catchy titles/descriptions/tags, combine multiple shots, and send shots directly to the Editor in fresh sequences.
- **Pro Multi-Track Timeline Editor**: Multi-track video/overlay/text/audio timeline, film strips & waveforms, keyframes, masks, blend modes, speed curves, background removal (`pphumanseg.onnx` / `u2netp.onnx`), motion tracking, text-to-speech, auto-captions, chroma key, transitions, effects, 60+ CapCut-compatible shortcuts, and dual-preview sync.
- **Forge Assistant (Voiceover + Offline Control)**: One unified AI assistant with hands-free microphone voiceover control, barge-in echo filtering, offline command book (`commandbook.py`), fuzzy typo recovery, companion goals/reminders, and built-in web search (`localsearch/`).
- **In-App Offline AI Models (GGUF)**: Download verified **Qwen3.5 GGUF** models directly inside **Settings → Assistant & Offline AI Models** (no terminal required!):
  - **Qwen3.5 9B** — **5.68 GB** (+ 0.92 GB Vision Reader = **6.60 GB total**)
  - **Qwen3.5 4B** — **2.74 GB** (+ 0.67 GB Vision Reader = **3.41 GB total**)
  - Automatically detects and **reuses existing ShortsForge GGUF downloads** if already on your PC.
- **Modernized Cinema Studio UI/UX**: New default **Obsidian Slate + Sky-Teal** dark theme (with crisp **Daylight** light theme), frosted studio top bar, quick format preset chips (`9:16`, `1:1`, `4:5`, `16:9`, `Original`), keyboard shortcuts button (`F1`), live pulsing voiceover indicator, native light-dismiss dialogs, and responsive mobile layout — while keeping all 10 classic themes selectable in Settings.

## Downloads & Standalone Installers
Grab the latest builds from the **[Releases](https://github.com/DHARMAdr/googleeditor/releases)** page (automatically built by GitHub Actions):
- **Windows**: `GoogleEditor-v1.0.0-Setup.exe` (standalone installer, no terminal needed) or `GoogleEditor-v1.0.0-Windows.zip` (portable).
- **macOS (Apple Silicon)**: `GoogleEditor-v1.0.0-Mac.dmg` (drag to Applications) or `GoogleEditor-v1.0.0-Mac.zip`.
- **Android Mobile**: `GoogleEditor-v1.0.0-Android.apk` (companion controller app that pairs with your desktop PC over Wi-Fi via **Settings → Use it from your phone**).

## Run from Source (Optional)
```bash
pip install -r requirements-app.txt
python googleeditor_app.py
```

## Credits & Licensing
Built on the complete algorithms and architecture of [ShortsForge v0.36.0](https://github.com/DHARMAdr/Shortsforge). See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for bundled open-source licenses. Only edit videos you own or have permission to reuse.
