use anyhow::{bail, Result};
use crate::{automation::rustautogui_adapter, commands::definitions::CommandDefinition, system::applications};

pub fn execute(command: &CommandDefinition) -> Result<String> {
    match command.action.as_str() {
        "open_app" => {
            let app = command.argument.as_deref().ok_or_else(|| anyhow::anyhow!("Command '{}' has no argument", command.id))?;
            applications::open_application(app)?;
            Ok(format!("Opened {app}"))
        }
        "mouse_click" => {
            rustautogui_adapter::click().map_err(anyhow::Error::msg)?;
            Ok("Mouse click sent".into())
        }
        "type_text" => {
            let text = command.argument.as_deref().ok_or_else(|| anyhow::anyhow!("Command '{}' has no text", command.id))?;
            rustautogui_adapter::type_text(text).map_err(anyhow::Error::msg)?;
            Ok("Typed text".into())
        }
        other => bail!("Unknown action '{other}' in command '{}'", command.id),
    }
}
