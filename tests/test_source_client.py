import httpx
import pytest
import asyncio
from pydantic import ValidationError
from api_integration.source_client import get_users

@pytest.mark.asyncio
async def test_get_users_success():
    def handler(request: httpx.Request):
        return httpx.Response(
            200,
            json=[{
                "id":1,
                "name":"John",
                "username":"Araft",
                "email":"john@gmail.com",
                "address":{"city":"London","street":"Baker Street"},
                "company":{"name":"Dedlyparkurkiller"},
            }]
        )
    async with httpx.AsyncClient(
        transport=httpx.MockTransport(handler),
        base_url="https://example.com"
    ) as client:

        users = await get_users(client)
    assert len(users) == 1
    assert users[0].id == 1
    assert users[0].name == "John"



@pytest.mark.asyncio
async def test_get_users_invalid_data():
    def handler(request: httpx.Request):
            return httpx.Response(
                200,
                json=[{"id":"invalid"}]
                )
    async with httpx.AsyncClient(
         transport=httpx.MockTransport(handler),
         base_url="https://example.com"
    ) as client:
         with pytest.raises(ValidationError):
            await get_users(client)



@pytest.mark.asyncio
async def test_get_users_http_error():
    def handler(request: httpx.Request):
            return httpx.Response(500)
    
    async with httpx.AsyncClient(
         transport=httpx.MockTransport(handler),
         base_url="https://example.com"
    ) as client:
         with pytest.raises(httpx.HTTPStatusError):
              await get_users(client)