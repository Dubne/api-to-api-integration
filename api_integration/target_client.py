import httpx
from api_integration.models import TargetUser
from api_integration.logger import logger

async def create_user(client: httpx.AsyncClient, user: TargetUser) -> dict:
    logger.info("Sending user to Target API")

    response = await client.post("/posts", json=user.model_dump(by_alias=True))
    response.raise_for_status()

    logger.info("User successfully send")

    return response.json()
    
    


