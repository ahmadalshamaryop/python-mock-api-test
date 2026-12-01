
from routes import get_post
from helper import check_id_validation
from errors_interciptor import error_interciptor



def fetch_post_service(post_id):

    while True:
        try:
            post_id = check_id_validation(post_id)
            break

        except ValueError as error:
            print(f"  {error}")
            post_id = input("Post id: ").strip()

    success, data, status, error = get_post(post_id)

    if not success:
        error_interciptor(status, error, post_id)
        return

    print(f"Post {data['id']} by user {data['userId']}")
    if (len(data['title']) >= 20):
        print(data['title'][:20], "...")
    else:
        print(data['body'])

    print(f"Title: {data['title']}")

    if (len(data['body']) >= 30):
        print(data['body'][:30], "...")
    else:
        print(data['body'])
