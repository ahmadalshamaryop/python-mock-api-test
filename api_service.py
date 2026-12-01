import requests
import os


BASE_URL = os.getenv(
    "API_URL",
    "https://jsonplaceholder.typicode.com"
).rstrip("/")




def api_request(method, endpoint, payload=None):

    url = f"{BASE_URL}{endpoint}"

    try:
        response = requests.request(
            method=method.upper(),
            url=url,
            json=payload,
            timeout=10
        )

        status_code = response.status_code

        response.raise_for_status()

        if not response.content:
            return True, None, status_code, None

        try:
            data = response.json()

        except requests.exceptions.JSONDecodeError:
            return (
                False,
                None,
                status_code,
                "API returned invalid JSON."
            )

        return True, data, status_code, None

    except requests.exceptions.HTTPError as error:

        status_code = (
            error.response.status_code
            if error.response is not None
            else None
        )

        if error.response is not None:
            message = (
                f"HTTP {status_code}: "
                f"{error.response.reason}"
            )
        else:
            message = str(error)

        return False, None, status_code, message

    except requests.exceptions.Timeout:
        return False, None, None, "Request timed out."

    except requests.exceptions.ConnectionError:
        return False, None, None, "Could not connect to the API."

    except requests.exceptions.RequestException as error:
        return False, None, None, str(error)

