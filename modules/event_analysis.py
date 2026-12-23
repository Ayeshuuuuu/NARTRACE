
from difflib import SequenceMatcher


def analyze_events(story):
    """
    Extract structured information from narrative events.
    """

    characters = {
        character["character_id"]: character["name"]
        for character in story.get("characters", [])
    }

    results = []

    for event in story.get("events", []):

        character_ids = event.get("character_ids", [])

        participants = [
            characters.get(cid, "Unknown")
            for cid in character_ids
        ]

        causes = event.get("cause_event_ids", [])

        results.append({
            "event_id": event.get("event_id"),
            "description": event.get("description", ""),
            "character_ids": character_ids,
            "participants": participants,
            "sequence": event.get("sequence"),
            "cause_event_ids": causes,
            "participant_count": len(participants),
            "has_cause": bool(causes)
        })

    results.sort(
        key=lambda event: (
            event["sequence"]
            if event["sequence"] is not None
            else float("inf")
        )
    )

    return results


def get_event_by_id(events, event_id):
    """Find an event using its ID."""

    for event in events:
        if event.get("event_id") == event_id:
            return event

    return None


def get_character_events(events, character_id):
    """Find all events involving a character."""

    return [
        event for event in events
        if character_id in event.get("character_ids", [])
    ]


def get_event_chain(events, event_id):
    """Find the direct causes of an event."""

    event_map = {
        event["event_id"]: event
        for event in events
    }

    event = event_map.get(event_id)

    if event is None:
        return []

    return [
        event_map[cause_id]
        for cause_id in event.get("cause_event_ids", [])
        if cause_id in event_map
    ]


def _text_similarity(text1, text2):
    """Calculate basic textual similarity."""

    return SequenceMatcher(
        None,
        text1.lower().strip(),
        text2.lower().strip()
    ).ratio()


def _match_score(old, new):
    """
    Estimate whether two events represent
    the same underlying narrative event.
    """

    description_score = _text_similarity(
        old.get("description", ""),
        new.get("description", "")
    )

    old_characters = set(old.get("character_ids", []))
    new_characters = set(new.get("character_ids", []))

    if old_characters or new_characters:
        union = old_characters | new_characters
        intersection = old_characters & new_characters

        participant_score = (
            len(intersection) / len(union)
            if union else 0
        )
    else:
        participant_score = 1.0

    # Description receives more weight than participants.
    return (
        0.75 * description_score
        + 0.25 * participant_score
    )


def compare_events(original_story, modified_story):
    """
    Compare two story versions.

    Detects:
    - Unchanged events
    - Modified events
    - Added events
    - Removed events
    - Participant changes
    - Chronology changes
    - Causal changes

    Matching is based on stable event IDs first,
    followed by a conservative similarity heuristic.
    """

    original = original_story.get("events", [])
    modified = modified_story.get("events", [])

    original_map = {
        event["event_id"]: event
        for event in original
    }

    modified_map = {
        event["event_id"]: event
        for event in modified
    }

    matched = []
    used_original = set()
    used_modified = set()

    # 1. Match events with identical IDs.
    for event_id in original_map:

        if event_id in modified_map:

            matched.append((
                original_map[event_id],
                modified_map[event_id]
            ))

            used_original.add(event_id)
            used_modified.add(event_id)

    # 2. Match remaining events using similarity.
    candidates = []

    for old in original:
        if old["event_id"] in used_original:
            continue

        for new in modified:
            if new["event_id"] in used_modified:
                continue

            score = _match_score(old, new)

            if score >= 0.55:
                candidates.append((score, old, new))

    # Greedy one-to-one matching.
    candidates.sort(key=lambda item: item[0], reverse=True)

    for score, old, new in candidates:

        old_id = old["event_id"]
        new_id = new["event_id"]

        if old_id in used_original or new_id in used_modified:
            continue

        matched.append((old, new))

        used_original.add(old_id)
        used_modified.add(new_id)

    changes = []

    # 3. Build ID mapping for causal comparison.
    event_id_mapping = {
        old["event_id"]: new["event_id"]
        for old, new in matched
    }

    # 4. Compare matched events.
    for old, new in matched:

        differences = {}

        if old.get("description", "").strip().casefold() != (
            new.get("description", "").strip().casefold()
        ):
            differences["description"] = {
                "original": old.get("description", ""),
                "modified": new.get("description", "")
            }

        old_participants = set(old.get("character_ids", []))
        new_participants = set(new.get("character_ids", []))

        if old_participants != new_participants:
            differences["participants"] = {
                "original": sorted(old_participants),
                "modified": sorted(new_participants)
            }

        if old.get("sequence") != new.get("sequence"):
            differences["sequence"] = {
                "original": old.get("sequence"),
                "modified": new.get("sequence")
            }

        old_causes = {
            event_id_mapping.get(cid, cid)
            for cid in old.get("cause_event_ids", [])
        }

        new_causes = set(new.get("cause_event_ids", []))

        if old_causes != new_causes:
            differences["causal_links"] = {
                "original": sorted(old_causes),
                "modified": sorted(new_causes)
            }

        changes.append({
            "change_type": (
                "MODIFIED" if differences else "UNCHANGED"
            ),
            "original_event_id": old["event_id"],
            "modified_event_id": new["event_id"],
            "differences": differences
        })

    # 5. Identify added events.
    for event in modified:

        if event["event_id"] not in used_modified:
            changes.append({
                "change_type": "ADDED",
                "event": event
            })

    # 6. Identify removed events.
    for event in original:

        if event["event_id"] not in used_original:
            changes.append({
                "change_type": "REMOVED",
                "event": event
            })

    return changes
