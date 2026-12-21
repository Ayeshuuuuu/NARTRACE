REQUIRED_TOP_LEVEL_FIELDS = [
    "story_id",
    "characters",
    "relationships",
    "events"
]
def validate_narrative(story):
    if not isinstance(story, dict):
        return False, "Story must be a JSON object"
    # Check required fields
    for field in REQUIRED_TOP_LEVEL_FIELDS:
        if field not in story:
            return False, f"Missing field: {field}"
    # Check collection types
    for field in ["characters", "relationships", "events"]:
        if not isinstance(story[field], list):
            return False, f"{field} must be a list"
    # Validate characters
    character_ids = set()
    for character in story["characters"]:
        if not isinstance(character, dict):
            return False, "Each character must be an object"
        required = ["character_id", "name", "role"]
        for field in required:
            if not character.get(field):
                return False, f"Character missing {field}"
        character_id = character["character_id"]
        if character_id in character_ids:
            return False, f"Duplicate character ID: {character_id}"
        character_ids.add(character_id)
    # Validate events
    event_ids = set()
    for event in story["events"]:
        if not isinstance(event, dict):
            return False, "Each event must be an object"
        required = [
            "event_id",
            "description",
            "character_ids"
        ]
        for field in required:
            if field not in event:
                return False, f"Event missing {field}"
        event_id = event["event_id"]
        if event_id in event_ids:
            return False, f"Duplicate event ID: {event_id}"
        event_ids.add(event_id)
        if not isinstance(event["character_ids"], list):
            return False, "character_ids must be a list"
        for character_id in event["character_ids"]:
            if character_id not in character_ids:
                return False, (
                    f"Unknown character ID: {character_id}"
                )
    # Validate relationships
    for relationship in story["relationships"]:
        if not isinstance(relationship, dict):
            return False, "Each relationship must be an object"
        required = [
            "source_character_id",
            "target_character_id",
            "relationship_type"
        ]
        for field in required:
            if not relationship.get(field):
                return False, f"Relationship missing {field}"
        source = relationship["source_character_id"]
        target = relationship["target_character_id"]
        if source not in character_ids or target not in character_ids:
            return False, "Relationship references unknown character"
    return True, "Narrative structure is valid!"