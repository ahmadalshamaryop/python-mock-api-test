
from api_service import api_request



#--------------routes:

def list_posts():
    return api_request("GET", "/posts")


def get_post(post_id):
    return api_request("GET", f"/posts/{post_id}")


def create_post(title, body, user_id):

    payload = {
        "title": title,
        "body": body,
        "userId": user_id
    }

    return api_request("POST", "/posts", payload)


def delete_post(post_id):
    return api_request("DELETE", f"/posts/{post_id}")
