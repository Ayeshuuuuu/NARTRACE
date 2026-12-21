import json
from modules.narrative_schema import validate_narrative
def test_story_schema():
    with open(
        "data/original_stories/story_01.json",
        "r",
        encoding="utf-8"
    ) as file:
        story = json.load(file)
    is_valid, message = validate_narrative(story)
    print("\nNARTRACE STRUCTURE VALIDATION")
    print("-----------------------------")
    assert is_valid, message
    print("SUCCESS:", message)
    print("Story ID:", story["story_id"])
    print("Characters:", len(story["characters"]))
    print("Relationships:", len(story["relationships"]))
    print("Events:", len(story["events"]))
if __name__ == "__main__":
    test_story_schema()