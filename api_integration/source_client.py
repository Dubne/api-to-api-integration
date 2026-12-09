import httpx
from pydantic import TypeAdapter

from api_integration.models import SourceUser
from api_integration.logger import logger

users_adapter = TypeAdapter(list[SourceUser])

async def get_users(client: httpx.AsyncClient) -> list[SourceUser]:

    logger.info("Fetching users from Source API")

    response = await client.get("/users")
    response.raise_for_status()

    logger.info("Users succesfully fetched")

    return users_adapter.validate_python(response.json())
    