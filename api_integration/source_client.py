import requests
import httpx
import json
from pydantic import BaseModel, ValidationError, TypeAdapter
from api_integration.models import SourceUser, TargetUser
from requests.adapters import HTTPAdapter

users_adapter = TypeAdapter(list[SourceUser])

async def get_users(client: httpx.AsyncClient) -> list[SourceUser]:
    response = await client.get("/users")
    response.raise_for_status()
    return users_adapter.validate_python(response.json())
    