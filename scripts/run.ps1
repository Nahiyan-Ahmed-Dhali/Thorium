$ErrorActionPreference = "Stop"
if (Test-Path ".venv\Scripts\python.exe") {
    # Rust inherits PATH; use the venv Python explicitly in settings.toml if needed.
    $env:PATH = "$(Resolve-Path .venv\Scripts);$env:PATH"
}
cargo run --release
