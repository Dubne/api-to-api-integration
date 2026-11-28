import requests
import json
from pydantic import BaseModel, ValidationError, TypeAdapter
from models import SourceUser, TargetUser

def get_users():

    url = "https://jsonplaceholder.typicode.com/users"
    headers = {"Accept": "application/json"}

    with requests.Session() as session:
        session.headers.update(headers)
        try: 
            response = session.get(
                url=url,
                timeout=10
            )

            response.raise_for_status()

        except requests.exceptions.Timeout:
            print("Request timed out.")
            return []

        except requests.exceptions.RequestException as exc:
            print(f"Request error: {exc}")
            return []
        
        data = response.json()

        return data
