import os
import base64
import requests

from config import (
    GITHUB_TOKEN,
    GITHUB_USERNAME,
    GITHUB_REPOSITORY,
    GITHUB_BRANCH,
    GITHUB_FILE_PATH,
    RESULTS_FILE,
)


def upload_results():
    if not all([GITHUB_TOKEN, GITHUB_USERNAME, GITHUB_REPOSITORY]):
        print("ERROR: GitHub settings are missing.")
        return False

    if not os.path.exists(RESULTS_FILE):
        print(f"ERROR: File not found: {RESULTS_FILE}")
        return False

    with open(RESULTS_FILE, "rb") as file:
        content = base64.b64encode(file.read()).decode("utf-8")

    url = (
        f"https://api.github.com/repos/"
        f"{GITHUB_USERNAME}/{GITHUB_REPOSITORY}/contents/"
        f"{GITHUB_FILE_PATH}"
    )

    headers = {
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }

    response = requests.get(
        url,
        headers=headers,
        params={"ref": GITHUB_BRANCH},
        timeout=30,
    )

    payload = {
        "message": "Update Robotic Scout results",
        "content": content,
        "branch": GITHUB_BRANCH,
    }

    if response.status_code == 200:
        payload["sha"] = response.json()["sha"]
    elif response.status_code != 404:
        print("GitHub read error:", response.status_code)
        return False

    response = requests.put(
        url,
        headers=headers,
        json=payload,
        timeout=30,
    )

    if response.status_code in (200, 201):
        print("SUCCESS: Results uploaded to GitHub!")
        return True

    print("GitHub upload error:", response.status_code)
    print(response.text[:500])
    return False
