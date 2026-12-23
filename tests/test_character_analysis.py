import json
from modules.character_analysis import (
    analyze_characters,
    get_character_by_id
)
def test_character_analysis():
    with open(
        "data/original_stories/story_01.json",
        "r",
        encoding="utf-8"
    ) as file:
        story = json.load(file)
    results = analyze_characters(story)
    print("\nNARTRACE CHARACTER ANALYSIS")
    print("---------------------------")
    assert len(results) == 2
    for character in results:
        print("\nCharacter:", character["name"])
        print("Role:", character["role"])
        print("Motivation:", character["motivation"])
        print("Goal:", character["goal"])
        print(
            "Profile completeness:",
            character["profile_completeness"], "%"
        )
    maya = get_character_by_id(results, "C1")
    assert maya is not None
    assert maya["name"] == "Maya"
    print("\nSUCCESS: Character analysis test passed!")
if __name__ == "__main__":
    test_character_analysis()
