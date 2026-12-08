import httpx
import pytest
import asyncio
from api_integration.target_client import create_user

@pytest.fixture
def target_user():
    return {"userId":1, "title":"John", "body": "john@example.com | Kiyv | Orgasm"}


@pytest.mark.asyncio
async def test_create_user_success(target_user):
    def handler(request: httpx.Request):
        assert request.method == "POST"
        assert request.url.path == "/posts"

        payload = request.read()
        import json
        data = json.loads(payload)

        assert data["userId"] == 1
        assert data["title"] == "John"
        return httpx.Response(
            201,
            json={
                "id":101,
                **data,
            },
        )
    
    async with httpx.AsyncClient(
        transport=httpx.MockTransport(handler),
          base_url="https://example.com"
        ) as client:
        result = await create_user(client, target_user)

        assert result["userId"] == 1
        assert result["id"] == 101
        assert result["title"] == "John"

@pytest.mark.asyncio
async def test_create_user_http_error(target_user):
    def handler(request: httpx.Request):
        return httpx.Response(500)
    async with httpx.AsyncClient(
        transport=httpx.MockTransport(handler),
        base_url="https://example.com"
    ) as client:
        with pytest.raises(httpx.HTTPStatusError):
            await create_user(client, target_user)

