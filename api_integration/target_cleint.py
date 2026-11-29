import requests
from models import SourceUser, TargetUser


def create_user(user: TargetUser):
    url = "https://jsonplaceholder.typicode.com/posts"
    headers = {"Accept": "application/json"}
    payload = user.model_dump(by_alias=True)

    with requests.Session() as session:
        session.headers.update(headers)

        response = session.post(
            url=url,
            json=payload,
            timeout=10,
        )

        response.raise_for_status()

        return response.json()


