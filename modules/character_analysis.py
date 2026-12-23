def analyze_characters(story):
    """
    Analyse character profiles from a structured narrative.
    Returns a list of character analysis results.
    """
    results = []
    for character in story.get("characters", []):
        name = character.get("name", "").strip()
        aliases = character.get("aliases", [])
        motivation = character.get("motivation", "").strip()
        goal = character.get("goal", "").strip()
        role = character.get("role", "").strip()
        evidence = character.get("evidence", "").strip()
        # Calculate profile completeness
        fields = [
            name,
            role,
            motivation,
            goal,
            evidence
        ]
        completed_fields = sum(
            1 for field in fields if field
        )
        completeness = round(
            (completed_fields / len(fields)) * 100,
            2
        )
        profile = {
            "character_id": character.get("character_id"),
            "name": name,
            "aliases": aliases,
            "role": role,
            "motivation": motivation,
            "goal": goal,
            "evidence": evidence,
            "profile_completeness": completeness,
            "missing_information": [
                field_name
                for field_name, value in [
                    ("role", role),
                    ("motivation", motivation),
                    ("goal", goal),
                    ("evidence", evidence)
                ]
                if not value
            ]
        }
        results.append(profile)
    return results
def get_character_by_id(characters, character_id):
    """
    Find a character using their unique ID.
    """
    for character in characters:
        if character.get("character_id") == character_id:
            return character
    return None
