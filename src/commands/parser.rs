use super::matcher::normalize;

/// Normalizes recognized speech before exact alias matching.
/// Deliberately does not guess parameters or use an LLM.
pub fn parse_transcript(text: &str) -> String {
    normalize(text)
}
