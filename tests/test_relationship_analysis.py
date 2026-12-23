
import json
from modules.narrative_schema import validate_narrative
from modules.relationship_analysis import (
    analyze_relationships,
    compare_relationships
)
def load_story(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)
def test_relationship_analysis():
    original = load_story(
        "data/original_stories/story_01.json"
    )
    modified = load_story(
        "data/modified_stories/story_01_modified.json"
    )
    # Validate both stories
    for story in [original, modified]:
        is_valid, message = validate_narrative(story)
        assert is_valid, message
    # Analyse original relationships
    original_relationships = analyze_relationships(original)
    assert len(original_relationships) == 1
    print("\nNARTRACE RELATIONSHIP ANALYSIS")
    print("--------------------------------")
    print(
        "Original status:",
        original_relationships[0]["status"]
    )
    # Compare both versions
    changes = compare_relationships(original, modified)
    assert len(changes) == 1
    assert changes[0]["change_type"] == "MODIFIED"
    differences = changes[0]["differences"]
    assert differences["status"]["original"] == "Trusting"
    assert differences["status"]["modified"] == "Distrustful"
    print("\nDetected relationship change:")
    for field, values in differences.items():
        print(
            field,
            ":",
            values["original"],
            "->",
            values["modified"]
        )
    print("\nSUCCESS: Relationship analysis test passed!")
if __name__ == "__main__":
    test_relationship_analysis()
