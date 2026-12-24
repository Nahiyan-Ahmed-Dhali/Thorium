use anyhow::{Context, Result};
use std::{io::{BufRead, BufReader}, process::{Child, ChildStdout, Command, Stdio}};

pub struct SttWorker {
    child: Child,
    stdout: Option<ChildStdout>,
}

impl SttWorker {
    pub fn start(settings: &crate::config::loader::Settings) -> Result<Self> {
        let python = settings.python_executable.as_deref().unwrap_or("python");
        let mut child = Command::new(python)
            .args(["-u", "-m", "thorium_stt.main"])
            .env("THORIUM_SETTINGS", "config/settings.toml")
            .env("PYTHONPATH", "python")
            .stdin(Stdio::null())
            .stdout(Stdio::piped())
            .stderr(Stdio::inherit())
            .spawn()
            .context("Could not start Python STT worker. Check Python and install python/requirements.txt")?;
        let stdout = child.stdout.take().context("Python worker stdout unavailable")?;
        Ok(Self { child, stdout: Some(stdout) })
    }

    pub fn take_stdout(&mut self) -> Result<ChildStdout> {
        self.stdout.take().context("STT stdout was already taken")
    }

    pub fn stop(&mut self) {
        let _ = self.child.kill();
        let _ = self.child.wait();
    }
}

impl Drop for SttWorker {
    fn drop(&mut self) { self.stop(); }
}
