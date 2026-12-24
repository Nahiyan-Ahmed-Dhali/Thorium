use anyhow::{bail, Context, Result};
use std::process::Command;

pub fn open_application(application: &str) -> Result<()> {
    if application.trim().is_empty() { bail!("Application name is empty"); }
    #[cfg(target_os = "windows")]
    {
        Command::new("cmd")
            .args(["/C", "start", "", application])
            .spawn()
            .with_context(|| format!("Could not launch {application}"))?;
        Ok(())
    }
    #[cfg(not(target_os = "windows"))]
    {
        Command::new(application)
            .spawn()
            .with_context(|| format!("Could not launch {application}"))?;
        Ok(())
    }
}
