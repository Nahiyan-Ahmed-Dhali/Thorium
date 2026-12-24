use serde::Serialize;
use std::io::{self, Write};

#[derive(Serialize)]
pub struct OutgoingMessage<'a> {
    #[serde(rename = "type")]
    pub kind: &'a str,
    pub text: &'a str,
}

pub fn write_json_line(message: &OutgoingMessage<'_>) -> io::Result<()> {
    let stdout = io::stdout();
    let mut lock = stdout.lock();
    serde_json::to_writer(&mut lock, message)?;
    writeln!(lock)
}
