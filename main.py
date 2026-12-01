
from api_service import BASE_URL

from services.fetch_posts import fetch_posts_service
from services.create_post import create_post_service
from services.delete_post import delete_post_service


def main():

    print(f"Posts client for {BASE_URL}")

    while True:

        method = input(
            "\nMethod (GET, POST, DELETE) or Q to quit: "
        ).strip().upper()

        if method == "Q":
            print("Bye!")
            return 0

        elif method == "GET":
            fetch_posts_service()

        elif method == "POST":
            create_post_service()

        elif method == "DELETE":
            delete_post_service()

        else:
            print("please type GET, POST or DELETE")


if __name__ == "__main__":

    try:
        raise SystemExit(main())

    except (KeyboardInterrupt, EOFError):
        print("\nBye!")
        raise SystemExit(0)
