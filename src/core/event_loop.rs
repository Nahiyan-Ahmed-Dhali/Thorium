use anyhow::Result;
use std::io::{BufRead, BufReader};
use crate::{commands::{executor, matcher}, config::loader::Settings, ipc::protocol::SttMessage};

pub fn run<R: std::io::Read>(
    input: R,
    registry: &crate::commands::registry::CommandRegistry,
    settings: &Settings,
) -> Result<()> {
    let reader = BufReader::new(input);
    for line in reader.lines() {
        let line = line?;
        if line.trim().is_empty() { continue; }
        let message: SttMessage = match serde_json::from_str(&line) {
            Ok(m) => m,
            Err(e) => {
                tracing::warn!("Ignoring malformed STT message: {e}");
                continue;
            }
        };
        if message.kind == "status" {
            tracing::info!("{}", message.text);
            continue;
        }
        if message.kind != "transcript" { continue; }

        tracing::info!("Heard: {}", message.text);
        if !message.text.to_lowercase().contains(&settings.wake_phrase.to_lowercase()) {
            tracing::debug!("Wake phrase not present");
            continue;
        }
        let command_text = matcher::remove_wake_phrase(&message.text, &settings.wake_phrase);
        if let Some(command) = matcher::find_command(&command_text, registry) {
            match executor::execute(command) {
                Ok(message) => tracing::info!("{message}"),
                Err(error) => tracing::error!("Command failed: {error:#}"),
            }
        } else {
            tracing::info!("No predefined command matched: {command_text}");
        }
    }
    Ok(())
}
