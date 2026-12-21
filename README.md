# Thorium

Thorium is a Windows voice assistant. This guide is for people who want to **install, start, and use Thorium**—not develop it.

GitHub: https://github.com/Nahiyan-Ahmed-Dhali/Thorium

## 1. What you need

- Windows 10 or Windows 11 (64-bit)
- A working microphone and speakers/headphones
- The Thorium project files
- The Whisper model file: `ggml-base.en.bin`

If you are building Thorium from source, you also need:
- Rust (install from https://rustup.rs/)
- Visual Studio Build Tools 2022 with **Desktop development with C++**
- LLVM, including `libclang.dll`
- CMake

## 2. Install Thorium

1. Open the [Thorium GitHub repository](https://github.com/Nahiyan-Ahmed-Dhali/Thorium).
2. Click **Code → Download ZIP**, then extract the ZIP somewhere you want Thorium to stay, for example:
   `C:\Users\YourName\Thorium`
3. Download the Whisper model `ggml-base.en.bin` from:
   https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-base.en.bin
4. Put `ggml-base.en.bin` inside the project's `src` folder.
5. Make sure the prerecorded `.mp3` voice files are also inside `src`. Do not rename them.

Your folder should look similar to this:

```text
Thorium/
├── Cargo.toml
├── Cargo.lock
├── README.md
└── src/
    ├── main.rs
    ├── ggml-base.en.bin
    ├── ok.mp3
    ├── yes-sir.mp3
    └── other voice clips...
```

### Build it for the first time

Thorium is currently distributed as source code, so build the executable on your PC.

Open PowerShell in the `Thorium` folder and run:

```powershell
$env:LIBCLANG_PATH = "C:\Program Files\LLVM\bin"
$env:Path = "$env:LIBCLANG_PATH;$env:Path"
cargo build --release
```

If LLVM is installed in a different folder, change `LIBCLANG_PATH` to the folder that contains `libclang.dll`.

When the build succeeds, the executable will be here:

```text
target\release\thorium.exe
```

To start Thorium manually, open the project folder in PowerShell and run:

```powershell
.\target\release\thorium.exe
```

**Important:** Thorium currently loads its model and voice clips using paths relative to the project folder. Run it with the project folder as its working directory. Do not move `thorium.exe` out of `target\release` unless you also update the asset paths in the program.

## 3. Start Thorium automatically when Windows starts

1. Build Thorium successfully at least once.
2. Press `Win + R`.
3. Type:

   ```text
   shell:startup
   ```

4. Press Enter. Windows opens your Startup folder.
5. Open the Thorium project folder in File Explorer.
6. Right-click `target\release\thorium.exe` and choose **Show more options → Create shortcut** (wording may vary).
7. Move the shortcut into the Startup folder.
8. Right-click the shortcut in the Startup folder and choose **Properties**.
9. In **Start in**, enter the full path to your Thorium project folder, for example:

   ```text
   C:\Users\YourName\Thorium
   ```

10. Click **Apply**, then **OK**.

Thorium should now launch when you sign in to Windows. To stop it from launching automatically, delete its shortcut from the Startup folder.

Thorium runs in the background without a normal console window. It may still appear in Task Manager. To close it, use the voice command **“Exit Thorium”**, or end its process in Task Manager.

## 4. How to use Thorium

1. Start Thorium (or sign in to Windows if you enabled Startup).
2. Say **“Thorium”** to wake it.
3. Say a supported command.
4. Say **“stop”** or **“go to sleep”** when you want it to stop responding to commands.
5. Say **“Thorium”** again to wake it.
6. Say **“Exit Thorium”** to close the assistant.

Keep your microphone connected and make sure Windows allows desktop apps to use it.

### Example commands

Try speaking naturally:

| Say this | What Thorium does |
|---|---|
| “Thorium, open Chrome” | Opens Chrome |
| “Open Notepad” | Opens Notepad |
| “Open Calculator” | Opens Calculator |
| “Open Downloads” | Opens your Downloads folder |
| “Open Bluetooth settings” | Opens Bluetooth settings |
| “Open Wi-Fi settings” | Opens Wi-Fi settings |
| “Search Google for Rust programming” | Searches Google |
| “Search YouTube for relaxing music” | Searches YouTube |
| “Take a screenshot” | Saves a screenshot in Pictures |
| “Show desktop” | Minimizes open windows |
| “Lock computer” | Locks Windows |
| “Create a folder called Games” | Creates a folder |
| “Create a file called notes.txt” | Creates a file |
| “Rename notes.txt to ideas.txt” | Renames a file |
| “Delete the file notes.txt” | Deletes a file |
| “Delete the folder Games” | Deletes a folder |
| “Stop” | Puts Thorium to sleep |
| “Exit Thorium” | Closes Thorium |

The exact phrases supported depend on the version of Thorium you installed. Speech recognition can mishear words, especially filenames and folder names.

**Be careful with file commands:** deleting a file or folder can permanently remove data. Make sure Thorium heard the correct name before using deletion commands.

## 5. Troubleshooting

### Thorium does not start with Windows

- Check that the shortcut is inside the folder opened by `shell:startup`.
- Open the shortcut's **Properties** and make sure **Target** points to `thorium.exe`.
- Make sure **Start in** points to the Thorium project folder.

### Thorium cannot find the Whisper model or voice clips

- Make sure `ggml-base.en.bin` and the MP3 files are in `src`.
- Do not rename the files.
- Make sure the shortcut's **Start in** field points to the project folder.

### Build error: `Unable to find libclang`

Install LLVM, then set the path in PowerShell before building:

```powershell
$env:LIBCLANG_PATH = "C:\Program Files\LLVM\bin"
$env:Path = "$env:LIBCLANG_PATH;$env:Path"
cargo build --release
```

### The microphone does not work

- Check Windows Settings → Privacy & security → Microphone.
- Allow desktop apps to access the microphone.
- Check that the correct microphone is selected in Windows sound settings.

---

Thorium is a work in progress. Test commands carefully, especially commands that create, rename, or delete files and folders.
