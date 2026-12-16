
import json
from pathlib import Path

from hacker_news import get_latest_projects
from ai_analyzer import analyze_project
from github_uploader import upload_results


def main():
    print("Robotic Scout запущен!")

    projects = get_latest_projects(limit=30)
    print(f"Найдено публикаций: {len(projects)}")

    results = []

    for i, project in enumerate(projects, start=1):
        print(f"\n[{i}/30] Анализирую: {project['title']}")

        try:
            analysis = analyze_project(
                project["title"],
                project.get("description", "")
            )

            results.append({
                **project,
                "analysis": analysis
            })

        except Exception as error:
            print("Ошибка анализа:", error)

    folder = Path("data")
    folder.mkdir(exist_ok=True)

    with open(folder / "results.json", "w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=4)

    print(f"\nГотово! Сохранено: {len(results)}")

    print("\nОтправляю результаты в GitHub...")
    if upload_results():
        print("Robotic Scout успешно завершил работу!")
    else:
        print("Результаты сохранены локально, но загрузка в GitHub не удалась.")


if __name__ == "__main__":
    main()
