# Thorium 2.0

A local, predefined-command desktop voice assistant. Python handles speech recognition; Rust handles command matching and execution. There is no LLM and no cloud AI.

## Current status

This repository is a functional development scaffold:
- Python microphone capture and local Faster-Whisper transcription.
- A simple energy-based voice activity detector.
- Wake phrase filtering (`thorium` by default).
- JSON-lines IPC from Python to Rust.
- TOML command aliases and deterministic matching.
- Windows application launching.
- A clearly isolated GUI automation adapter awaiting verification against the exact RustAutoGUI crate/API you intend to use.

The RustAutoGUI adapter intentionally returns an explanatory error until its real API is wired in. No guessed third-party API is included.

## Requirements

- Windows 10/11 (the included app-launch command is Windows-specific).
- Rust stable toolchain.
- Python 3.10–3.12 recommended.
- A working microphone.
- Internet only for the first Whisper model download, unless you manually place a model locally.

## Setup

### 1. Python environment

PowerShell, from the project root:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r python\requirements.txt
```

### 2. Choose a Whisper model

The default is `small.en`. Faster-Whisper downloads it on first run and caches it. For a slower computer, change `model` in `config/settings.toml` to `base.en` or `tiny.en`.

### 3. Configure commands

Edit `config/commands.toml`. Each command has an ID, a list of exact phrases/aliases, an action, and an optional argument.

Example:

```toml
[[commands]]
id = "open_notepad"
phrases = ["open notepad", "launch notepad", "start notepad"]
action = "open_app"
argument = "notepad.exe"
```

### 4. Run

```powershell
cargo run
```

Thorium starts the Python worker as a child process. Speak the wake phrase followed by a configured command, for example: "Thorium, open notepad."

## Configuration

- `config/settings.toml`: microphone, Whisper model, wake phrase and recognition settings.
- `config/commands.toml`: deterministic command definitions.
- `config/applications.toml`: optional application shortcuts.

## IPC format

Python writes one JSON object per line to stdout:

```json
{"type":"transcript","text":"thorium open notepad","confidence":0.91}
```

Diagnostics go to stderr so stdout remains machine-readable.

## Safety

- Add only commands you understand.
- Do not map destructive actions to short or ambiguous phrases.
- Add confirmation handling before implementing shutdown, deletion, purchases, or other irreversible actions.
- The current sample intentionally does not include shutdown/restart commands.
- Speech recognition can mishear words. Test commands in a safe environment.

## RustAutoGUI integration

GUI automation is isolated in `src/automation/rustautogui_adapter.rs`. Before implementing it, verify the exact crate/repository and API you want to use. Replace the adapter's placeholder implementation with calls from that documentation. The rest of the project does not depend on guessed API names.

## Project layout

```text
Thorium-2.0/
├── Cargo.toml
├── src/
│   ├── main.rs
│   ├── lib.rs
│   ├── core/
│   ├── commands/
│   ├── automation/
│   ├── audio/
│   ├── ipc/
│   ├── response/
│   ├── config/
│   └── utils/
├── python/
│   ├── requirements.txt
│   └── thorium_stt/
├── config/
├── models/
├── data/
└── scripts/
```
