
def analyze_relationships(story):
    """
    Extract structured relationship profiles
    from a validated narrative.
    """

    characters = {
        character["character_id"]: character["name"]
        for character in story.get("characters", [])
    }

    results = []

    for relationship in story.get("relationships", []):

        source_id = relationship["source_character_id"]
        target_id = relationship["target_character_id"]

        results.append({
            "source_character_id": source_id,
            "source_character": characters.get(source_id, "Unknown"),
            "target_character_id": target_id,
            "target_character": characters.get(target_id, "Unknown"),
            "relationship_type": relationship["relationship_type"],
            "status": relationship.get("status", "Unspecified"),
            "evidence": relationship.get("evidence", "")
        })

    return results


def compare_relationships(original_story, modified_story):
    """
    Compare relationships in two narrative versions.

    Detects:
    - Added relationships
    - Removed relationships
    - Modified relationship status
    - Modified relationship type
    """

    original = analyze_relationships(original_story)
    modified = analyze_relationships(modified_story)

    def make_key(relationship):
        # Character IDs are sorted so that the same pair
        # can be matched even if direction is reversed.
        pair = tuple(sorted([
            relationship["source_character_id"],
            relationship["target_character_id"]
        ]))

        return pair

    original_map = {
        make_key(r): r for r in original
    }

    modified_map = {
        make_key(r): r for r in modified
    }

    changes = []

    all_keys = set(original_map) | set(modified_map)

    for key in sorted(all_keys):

        old = original_map.get(key)
        new = modified_map.get(key)

        if old is None:
            changes.append({
                "change_type": "ADDED",
                "relationship": new
            })
        elif new is None:
            changes.append({
                "change_type": "REMOVED",
                "relationship": old
            })
        else:
            modifications = {}
            for field in [
                "relationship_type",
                "status"
            ]:
                old_value = old[field]
                new_value = new[field]
                if old_value.casefold() != new_value.casefold():
                    modifications[field] = {
                        "original": old_value,
                        "modified": new_value
                    }
            if modifications:
                changes.append({
                    "change_type": "MODIFIED",
                    "original": old,
                    "modified": new,
                    "differences": modifications
                })
    return changes
