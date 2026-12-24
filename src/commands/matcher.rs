use super::{definitions::CommandDefinition, registry::CommandRegistry};

pub fn normalize(input: &str) -> String {
    input.to_lowercase()
        .chars()
        .map(|c| if c.is_alphanumeric() || c.is_whitespace() { c } else { ' ' })
        .collect::<String>()
        .split_whitespace()
        .collect::<Vec<_>>()
        .join(" ")
}

pub fn remove_wake_phrase(text: &str, wake: &str) -> String {
    let normalized_text = normalize(text);
    let normalized_wake = normalize(wake);
    normalized_text.replacen(&normalized_wake, "", 1).trim().to_string()
}

pub fn find_command<'a>(text: &str, registry: &'a CommandRegistry) -> Option<&'a CommandDefinition> {
    let candidate = normalize(text);
    registry.commands.iter().find(|command| {
        command.phrases.iter().any(|phrase| normalize(phrase) == candidate)
    })
}
