use serde::Deserialize;

#[derive(Debug, Clone, Deserialize)]
pub struct CommandDefinition {
    pub id: String,
    pub phrases: Vec<String>,
    pub action: String,
    #[serde(default)]
    pub argument: Option<String>,
}
