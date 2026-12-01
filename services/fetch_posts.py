
from routes import list_posts
from services.fetch_post import fetch_post_service
from errors_interciptor import error_interciptor


def fetch_posts_service():

    post_id = input(
        "Post id (press Enter for all posts): "
    ).strip()

    if post_id:
        fetch_post_service(post_id)
        return

    success, data, status, error = list_posts()

    if not success:
        error_interciptor(status, error)
        return

    print(f"{len(data)} posts. The first 5:")

    for post in data[:5]:
        print(f"  {post['id']}. {post['title']}")
