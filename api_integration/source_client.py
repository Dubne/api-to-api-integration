import requests
import json
from pydantic import BaseModel, ValidationError, TypeAdapter
from models import SourceUser, TargetUser
from requests.adapters import HTTPAdapter
from urllib3.util import Retry

def get_users():

    url = "https://jsonplaceholder.typicode.com/users"
    headers = {"Accept": "application/json"}

    retry_strategy = Retry(
        total=3,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"],
        respect_retry_after_header=True,
        backoff_factor=1,
    )

    adapter = HTTPAdapter(max_retries=retry_strategy)

    with requests.Session() as session:
        session.headers.update(headers)

        session.mount("https://", adapter)

        response = session.get(
                url=url,
                timeout=10
            )

        response.raise_for_status()

        data = response.json()

        return data
