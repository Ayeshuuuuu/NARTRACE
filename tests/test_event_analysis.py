
from modules.event_analysis import (
    analyze_events,
    get_event_by_id,
    get_character_events,
    get_event_chain,
    compare_events
)


def create_original_story():

    return {
        "story_id": "original",

        "characters": [
            {"character_id": "C1", "name": "Maya"},
            {"character_id": "C2", "name": "Arun"}
        ],

        "events": [
            {
                "event_id": "E1",
                "description": "Maya discovers a secret.",
                "character_ids": ["C1"],
                "sequence": 1,
                "cause_event_ids": []
            },
            {
                "event_id": "E2",
                "description": "Maya confronts Arun.",
                "character_ids": ["C1", "C2"],
                "sequence": 2,
                "cause_event_ids": ["E1"]
            },
            {
                "event_id": "E3",
                "description": "Arun reveals the truth.",
                "character_ids": ["C2"],
                "sequence": 3,
                "cause_event_ids": ["E2"]
            },
            {
                "event_id": "E4",
                "description": "Maya forgives Arun.",
                "character_ids": ["C1", "C2"],
                "sequence": 4,
                "cause_event_ids": ["E3"]
            }
        ]
    }


def create_modified_story():

    return {
        "story_id": "modified",

        "characters": [
            {"character_id": "C1", "name": "Maya"},
            {"character_id": "C2", "name": "Arun"}
        ],

        "events": [
            {
                "event_id": "E1",
                "description": "Maya discovers a secret.",
                "character_ids": ["C1"],
                "sequence": 1,
                "cause_event_ids": []
            },
            {
                "event_id": "E2",
                "description": "Maya confronts Arun.",
                "character_ids": ["C1", "C2"],
                "sequence": 2,
                "cause_event_ids": ["E1"]
            },
            {
                "event_id": "E3",
                "description": "Arun hides the truth.",
                "character_ids": ["C2"],
                "sequence": 3,
                "cause_event_ids": ["E2"]
            },
            {
                "event_id": "E5",
                "description": "Maya loses trust in Arun.",
                "character_ids": ["C1", "C2"],
                "sequence": 4,
                "cause_event_ids": ["E3"]
            }
        ]
    }


def test_event_analysis():

    story = create_original_story()

    events = analyze_events(story)

    assert len(events) == 4

    assert events[0]["event_id"] == "E1"

    assert events[0]["participants"] == ["Maya"]

    print("SUCCESS: Event analysis passed!")


def test_event_retrieval():

    story = create_original_story()

    events = story["events"]

    event = get_event_by_id(events, "E2")

    assert event is not None

    assert event["description"] == "Maya confronts Arun."

    maya_events = get_character_events(events, "C1")

    assert len(maya_events) == 3

    chain = get_event_chain(events, "E3")

    assert len(chain) == 1

    assert chain[0]["event_id"] == "E2"

    print("SUCCESS: Event retrieval passed!")


def test_event_comparison():

    original = create_original_story()

    modified = create_modified_story()

    changes = compare_events(original, modified)

    change_types = [
        change["change_type"]
        for change in changes
    ]

    assert change_types.count("UNCHANGED") == 2

    assert change_types.count("MODIFIED") == 2

    assert change_types.count("REMOVED") == 0

    assert change_types.count("ADDED") == 0

    modified_event = next(
        change for change in changes
        if change["original_event_id"] == "E3"
    )

    assert "description" in modified_event["differences"]

    print("SUCCESS: Event comparison passed!")


def test_different_event_ids():

    original = {
        "events": [
            {
                "event_id": "OLD1",
                "description": "Maya discovers a hidden secret.",
                "character_ids": ["C1"],
                "sequence": 1,
                "cause_event_ids": []
            }
        ]
    }

    modified = {
        "events": [
            {
                "event_id": "NEW1",
                "description": "Maya discovers a hidden secret.",
                "character_ids": ["C1"],
                "sequence": 1,
                "cause_event_ids": []
            }
        ]
    }

    changes = compare_events(original, modified)

    assert len(changes) == 1

    assert changes[0]["change_type"] == "UNCHANGED"

    print("SUCCESS: Different-ID matching passed!")


if __name__ == "__main__":

    test_event_analysis()

    test_event_retrieval()

    test_event_comparison()

    test_different_event_ids()

    print("\nALL EVENT ANALYSIS TESTS PASSED!")
