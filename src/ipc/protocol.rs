use serde::Deserialize;

#[derive(Debug, Deserialize)]
pub struct SttMessage {
    #[serde(rename = "type")]
    pub kind: String,
    #[serde(default)]
    pub text: String,
    #[serde(default)]
    pub confidence: Option<f32>,
}
