import logging
import httpx

logger = logging.getLogger("api_integration")

async def log_request(request: httpx.Request):
    logger.info(
        "HTTP Request: %s %s",
        request.method,
        request.url.path
    )

async def log_response(response: httpx.Response):
    logger.info(
        "HTTP Response: %s %s | Status: %s",
        response.request.method,
        response.request.url.path,
        response.status_code
    )