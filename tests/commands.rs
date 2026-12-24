use thorium::commands::{definitions::CommandDefinition, matcher, registry::CommandRegistry};

#[test]
fn exact_alias_matches() {
    let registry = CommandRegistry {
        commands: vec![CommandDefinition {
            id: "test".into(),
            phrases: vec!["open notepad".into()],
            action: "open_app".into(),
            argument: Some("notepad.exe".into()),
        }],
    };
    assert_eq!(matcher::find_command("open notepad", &registry).unwrap().id, "test");
    assert!(matcher::find_command("delete everything", &registry).is_none());
}
