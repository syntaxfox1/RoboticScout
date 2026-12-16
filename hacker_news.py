
import requests

URL = "https://hn.algolia.com/api/v1/search"

SEARCH_QUERIES = [
    "robotics",
    "humanoid robot",
    "robotic arm",
    "autonomous robot",
    "ROS robot",
    "robotics project"
]


def get_latest_projects(limit=30):
    projects = []
    seen_ids = set()

    for query in SEARCH_QUERIES:
        print(f"Ищу: {query}")

        response = requests.get(
            URL,
            params={
                "query": query,
                "tags": "story",
                "hitsPerPage": limit
            },
            timeout=20
        )

        response.raise_for_status()
        data = response.json()

        for story in data.get("hits", []):
            story_id = story.get("objectID")

            if not story_id or story_id in seen_ids:
                continue

            seen_ids.add(story_id)

            projects.append({
                "id": story_id,
                "title": story.get("title", ""),
                "url": story.get("url", ""),
                "score": story.get("points", 0),
                "by": story.get("author", ""),
                "description": story.get("story_text") or ""
            })

    projects.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return projects[:limit]


if __name__ == "__main__":
    print("Robotics Scout запущен!")

    projects = get_latest_projects()

    print("\nНайдено публикаций:", len(projects))

    for project in projects:
        print("\nНазвание:", project["title"])
        print("Ссылка:", project["url"])
        print("-" * 40)
