
import requests
import json


def analyze_project(title, description):
    if not description or not description.strip():
        description = "Описание отсутствует. Не делай выводов только по названию."

    prompt = f"""
Проанализируй публикацию о робототехнике.

Название: {title}
Описание: {description}

Не выдумывай факты. Если информации недостаточно, укажи это.

Верни только JSON в таком формате:
{{
    "summary": "Краткое описание",
    "technologies": "Используемые технологии или неизвестно",
    "usefulness": "Чем полезен проект",
    "category": "Реальный проект / Исследование / Учебный материал / Новость / Другое",
    "score": 1,
    "reason": "Почему поставлена такая оценка"
}}

Оценка от 1 до 5:
5 — интересный реальный проект робота.
4 — интересная инженерная разработка.
3 — исследование или технология.
2 — общая новость.
1 — учебный материал или нерелевантная публикация.
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "qwen2.5:7b",
            "system": (
                "Ты аналитик Robotics Scout. "
                "Отвечай только на русском языке. "
                "Возвращай только корректный JSON. "
                "Не выдумывай факты."
            ),
            "prompt": prompt,
            "stream": False,
            "format": "json",
            "options": {
                "temperature": 0,
                "num_predict": 400
            }
        },
        timeout=180
    )

    response.raise_for_status()

    return json.loads(response.json()["response"])
