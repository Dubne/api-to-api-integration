from source_client import get_users
from target_cleint import create_user
from models import TargetUser, SourceUser
from mapper import map_user
from pydantic import TypeAdapter, ValidationError
import httpx
from config import settings

async def main():
    try:
        async with httpx.Client(
            url= settings.base_api_url,
            timeout= settings.timeout
        ) as client:
            users = await get_users(client)

            if not users:
                print("No users received")
                return

            for user in users:
                target_user = map_user(user)

                result = await create_user(client, target_user)

                print(f"Created user: {result}")
    except httpx.Timeout as exc:
        print(f"Request timed out {exc}")
    except httpx.HTTPStatusError as exc:
        print(
            f"Http error"
            f"{exc.response.status_code}"             
            )
    except httpx.RequestError as exc:
        print(f"Network error: {exc}")
    except ValidationError as exc:
        print(f"Validation error: {exc}")
    except Exception as exc:
        print(f"Unexpected error: {exc}")
            
        

if __name__ == "__main__":
    main()