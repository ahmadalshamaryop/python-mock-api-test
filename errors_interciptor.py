import sys

# Not i know its not a actual interciptor just a interpertation
def error_interciptor(status_code, error, post_id=None):

    if status_code == 404 and post_id is not None:
        print(f"Post {post_id} not found.")
        return

    print(
        f"error: request failed: {error}",
        file=sys.stderr
    )


