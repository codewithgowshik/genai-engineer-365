import requests

BASE_URL = "https://jsonplaceholder.typicode.com/posts"

def get_post(post_id):
    if isinstance(post_id, bool) or not isinstance(post_id, int):
        raise ValueError("Post ID must be an integer.")
    if not 1 <= post_id <= 100:
        raise ValueError("Post ID must be between 1 and 100.")
    response = requests.get(f"{BASE_URL}/{post_id}", timeout=10)
    response.raise_for_status()
    data = response.json()
    return {"id": data["id"], "title": data["title"], "body": data["body"]}
