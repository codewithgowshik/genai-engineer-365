import requests


def get_post(post_id):
    """
    Retrieve a post from JSONPlaceholder API.
    """

    # Validate the input.
    if not isinstance(post_id, int) or isinstance(post_id, bool):
        return {
            "success": False,
            "error": "Post ID must be an integer."
        }

    if not 1 <= post_id <= 100:
        return {
            "success": False,
            "error": "Post ID must be between 1 and 100."
        }

    # External API endpoint.
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"

    try:
        # Send HTTP GET request.
        response = requests.get(url, timeout=10)

        # Check HTTP response.
        response.raise_for_status()

        # Convert JSON response into Python dictionary.
        data = response.json()

        # Return structured information.
        return {
            "success": True,
            "post_id": data["id"],
            "user_id": data["userId"],
            "title": data["title"],
            "body": data["body"]
        }

    except requests.exceptions.Timeout:
        return {
            "success": False,
            "error": "The API request timed out."
        }

    except requests.exceptions.RequestException:
        return {
            "success": False,
            "error": "Unable to connect to the external API."
        }

    except (ValueError, KeyError):
        return {
            "success": False,
            "error": "Invalid API response."
        }


# Test the API tool independently.
if __name__ == "__main__":

    result = get_post(1)

    print("\nAPI TOOL RESULT")
    print("----------------")

    print(result)