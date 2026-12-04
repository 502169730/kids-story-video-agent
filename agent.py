
"""
Kids Story Video Agent
Creates children's stories and prepares animated video scenes.
"""

import json


def create_story(topic):
    return {
        "title": f"The Magical Adventure of {topic}",
        "language": "English",
        "style": "3D cartoon animation for children",
        "scenes": [
            {
                "scene": 1,
                "description": f"A beautiful magical world about {topic}.",
                "animation": "Slow camera movement and colorful scenery.",
                "voice": "Friendly children's storyteller."
            },
            {
                "scene": 2,
                "description": "A cute cartoon character begins an exciting adventure.",
                "animation": "The character walks, smiles and explores.",
                "voice": "Warm and cheerful narration."
            },
            {
                "scene": 3,
                "description": "The character discovers something wonderful.",
                "animation": "Magical lights and playful movements.",
                "voice": "Excited storytelling."
            },
            {
                "scene": 4,
                "description": "A happy ending with a positive lesson.",
                "animation": "Beautiful colorful ending scene.",
                "voice": "Gentle and happy narration."
            }
        ],
        "lesson": "Always be kind, brave and helpful."
    }


def main():
    topic = input("Enter your children's story topic: ")

    story = create_story(topic)

    with open("story_video.json", "w", encoding="utf-8") as file:
        json.dump(story, file, ensure_ascii=False, indent=4)

    print("\nStory created successfully!")
    print(json.dumps(story, ensure_ascii=False, indent=4))


if __name__ == "__main__":
    main()

