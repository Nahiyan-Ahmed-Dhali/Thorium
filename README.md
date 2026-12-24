Thorium 2.0

A local, predefined-command desktop voice assistant for Windows. Python handles speech recognition, and Rust handles command matching and execution. There is no LLM and no cloud AI.

Current Status

This repository is a functional development scaffold:
• Python microphone capture and local Faster-Whisper transcription
• Simple energy-based voice activity detector
• Wake phrase filtering (thorium by default)
• JSON-lines IPC from Python to Rust
• TOML command aliases and deterministic matching
• Windows application launching
• Isolated GUI automation adapter awaiting verification against the exact RustAutoGUI crate/API you intend to use
Note: The RustAutoGUI adapter intentionally returns an explanatory error until its real API is wired in. No guessed third-party API is included.

Requirements

• Windows 10 or Windows 11 (64-bit)
• Rust stable toolchain
• Python 3.10–3.12 (recommended)
• A working microphone
• Internet access for the initial Whisper model download (unless you place a model locally)

Setup


1. Python Environment

Run the following commands in PowerShell from the project root:
powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r python\requirements.txt
Use code with caution.

2. Choose a Whisper Model

The default model is small.en. Faster-Whisper downloads it automatically on the first run and caches it locally. For slower hardware, change model in config/settings.toml to base.en or tiny.en.

3. Configure Commands

Edit config/commands.toml. Each command requires an ID, a list of exact phrases/aliases, an action, and an optional argument:
toml
[[commands]]
id = "open_notepad"
phrases = ["open notepad", "launch notepad", "start notepad"]
action = "open_app"
argument = "notepad.exe"
Use code with caution.

4. Run

powershell
cargo run
Use code with caution.
Thorium starts the Python worker as a child process. Speak the wake phrase followed by a configured command—for example: "Thorium, open notepad."

Configuration

• config/settings.toml — Microphone, Whisper model, wake phrase, and recognition settings.
• config/commands.toml — Deterministic command definitions.
• config/applications.toml — Optional application shortcuts.

IPC Format

Python writes one JSON object per line to stdout:
json
{"type":"transcript","text":"thorium open notepad","confidence":0.91}
Use code with caution.
Diagnostics go to stderr so stdout remains machine-readable.

RustAutoGUI Integration

GUI automation is isolated in src/automation/rustautogui_adapter.rs. Before implementing it, verify the exact crate/repository and API you want to use, then replace the adapter's placeholder implementation with calls from that documentation. The rest of the project does not depend on guessed API names.

Project Layout

Show Code
Download diagram SVG

Safety

• Add only commands you understand.
• Do not map destructive actions to short or ambiguous phrases.
• Add confirmation handling before implementing shutdown, deletion, purchases, or other irreversible actions.
• The current sample intentionally excludes shutdown and restart commands.
• Speech recognition can mishear words—always test new commands in a safe environment.