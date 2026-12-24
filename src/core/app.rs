use anyhow::{Context, Result};
use crate::{audio::stt_bridge::SttWorker, commands::{executor, matcher}, config::loader, utils::logger};

pub fn run() -> Result<()> {
    logger::init();
    let settings = loader::load_settings()?;
    let registry = loader::load_commands()?;
    tracing::info!("Thorium 2.0 starting");
    tracing::info!("Loaded {} command definitions", registry.commands.len());

    let mut worker = SttWorker::start(&settings)?;
    let stdout = worker.take_stdout()?;
    crate::core::event_loop::run(stdout, &registry, &settings)?;
    worker.stop();
    Ok(())
}
