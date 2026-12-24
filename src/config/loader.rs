use anyhow::{Context, Result};
use serde::Deserialize;
use std::{fs, path::Path};

#[derive(Debug, Deserialize)]
pub struct Settings {
    #[serde(default = "default_wake")]
    pub wake_phrase: String,
    #[serde(default = "default_model")]
    pub model: String,
    #[serde(default = "default_rate")]
    pub sample_rate: u32,
    #[serde(default = "default_silence")]
    pub silence_seconds: f32,
    #[serde(default = "default_energy")]
    pub energy_threshold: f32,
    pub python_executable: Option<String>,
}

fn default_wake() -> String { "thorium".into() }
fn default_model() -> String { "small.en".into() }
fn default_rate() -> u32 { 16000 }
fn default_silence() -> f32 { 0.9 }
fn default_energy() -> f32 { 0.012 }

pub fn load_settings() -> Result<Settings> {
    let path = Path::new("config/settings.toml");
    let content = fs::read_to_string(path).with_context(|| format!("Reading {}", path.display()))?;
    toml::from_str(&content).context("Parsing settings.toml")
}

pub fn load_commands() -> Result<crate::commands::registry::CommandRegistry> {
    let content = fs::read_to_string("config/commands.toml").context("Reading config/commands.toml")?;
    toml::from_str(&content).context("Parsing commands.toml")
}
