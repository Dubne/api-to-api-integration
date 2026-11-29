from source_client import get_users
from target_cleint import create_user
from models import TargetUser, SourceUser
from mapper import map_user
from pydantic import TypeAdapter, ValidationError
import requests

def main():

    try:
        raw_users = get_users()

    except requests.exceptions.RequestException as exc:
        print(f"Source API error: {exc}")
        return

    if not raw_users:
        print("No users received from Source API.")
        return

    adapter = TypeAdapter(list[SourceUser])

    try:
        validated_users = adapter.validate_python(raw_users)

    except ValidationError as exc:
        print(f"Data validation error: {exc}")
        return


    for user in validated_users:
        target_user = map_user(user)

        try:
            result = create_user(target_user)

        except requests.exceptions.RequestException as exc:
            print(f"Target API error: {exc}")
            return

        print(f"Successfully created user: {result}")

    print("Synchronization completed!")


if __name__ == "__main__":
    main()