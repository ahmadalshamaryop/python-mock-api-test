
from routes import delete_post
from helper import get_valid_id
from errors_interciptor import error_interciptor


def delete_post_service():

    post_id = get_valid_id("Post id to delete: ")

    success, data, status, error = delete_post(post_id)

    if not success:
        error_interciptor(status, error, post_id)
        return

    print(f"Deleted post {post_id} (status {status}).")
