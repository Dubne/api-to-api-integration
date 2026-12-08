import httpx
from api_integration.models import SourceUser, TargetUser


async def create_user(client: httpx.AsyncClient, user: TargetUser) -> dict:
    response = await client.post("/posts", json=user)
    response.raise_for_status()
    return response.json()
    
    


