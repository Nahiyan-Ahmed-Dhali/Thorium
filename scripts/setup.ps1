$ErrorActionPreference = "Stop"
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r python\requirements.txt
cargo build
Write-Host "Thorium setup complete."
