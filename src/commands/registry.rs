use serde::Deserialize;
use super::definitions::CommandDefinition;

#[derive(Debug, Deserialize)]
pub struct CommandRegistry {
    pub commands: Vec<CommandDefinition>,
}
