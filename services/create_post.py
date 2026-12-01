
from routes import create_post
from helper import get_valid_id, get_valid_text
from errors_interciptor import error_interciptor


def create_post_service():

    title = get_valid_text("Title: ", "title")

    body = get_valid_text("Body: ", "body")

    user_id = get_valid_id("User id: ")

    success, data, status, error = create_post(
        title,
        body,
        user_id
    )

    if not success:
        error_interciptor(status, error)
        return

    print(f"Created post {data['id']} (status {status}).")

    print(f"Post {data['id']} by user {data['userId']}")
    print(f"Title: {data['title']}")
    print(data['body'])
