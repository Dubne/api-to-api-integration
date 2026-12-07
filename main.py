from api_integration.source_client import get_users
from api_integration.target_client import create_user
from api_integration.models import TargetUser, SourceUser
from api_integration.mapper import map_user
from pydantic import TypeAdapter, ValidationError
import httpx
from config import settings
import asyncio

async def main():
    try:
        async with httpx.AsyncClient(
            base_url= settings.base_api_url,
            timeout= settings.timeout
        ) as client:
            users = await get_users(client)

            if not users:
                print("No users received")
                return

            for user in users:
                target_user = map_user(user)

                result = await create_user(client, target_user)

            print(f"Successfully processed {len(users)} users")
                
    except httpx.TimeoutException as exc:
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
    asyncio.run(main())