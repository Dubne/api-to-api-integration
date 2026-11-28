import requests
from models import SourceUser, TargetUser

def create_user(user: TargetUser):
    url = "https://jsonplaceholder.typicode.com/posts"
    headers = {"Accept": "application/json"}
    payload = user.model_dump(by_alias=True)
    with requests.Session() as session:
        session.headers.update(headers)

        try:
            response = session.post(
                url=url,
                json=payload,
                timeout=10
            )

            response.raise_for_status()
            
            return response.json()

        except requests.exceptions.Timeout:
            print("Request timed out.")
            return None

        except requests.exceptions.HTTPError as exc:
            print(f"HTTP error: {exc}")
            return None

        except requests.exceptions.RequestException as exc:
            print(f"Request error: {exc}")
            return None


