from api_integration.source_client import get_users
from api_integration.target_client import create_user
from api_integration.mapper import map_user
from api_integration.logger import logger
from api_integration.hooks import log_request, log_response
from pydantic import  ValidationError
import httpx
from config import settings
import asyncio



limits = httpx.Limits(
    max_connections=20,
    max_keepalive_connections=10,
    keepalive_expiry=5.0,
)

async def main():

    logger.info("Integration started")

    try:
        async with httpx.AsyncClient(
            base_url= settings.base_api_url,
            timeout= settings.timeout,
            limits=limits,
            event_hooks={
                "request": [log_request],
                "response": [log_response]
            }
        ) as client:
            users = await get_users(client)


            if not users:
                logger.warning("No users received. Integration stopped.")
                return

            successful = 0
            failed = 0

            for user in users:
                try:
                    target_user = map_user(user)
                    result = await create_user(client, target_user)
                    successful += 1
                    logger.info("Processed user %s -> created ID %s", user.id, result.get("id"))
                except (httpx.HTTPError, ValidationError) as exc:
                    failed += 1
                    logger.exception("Integration error")
            logger.info("Integration completed. Successful: %s, Failed: %s",successful, failed)
               
    except httpx.TimeoutException as exc:
        logger.exception("Request timed out")
    except httpx.HTTPStatusError as exc:
        logger.exception(
            "HTTP error: status %s",
            exc.response.status_code            
            )
    except httpx.RequestError as exc:
        logger.exception("Network error")
    except ValidationError as exc:
        logger.exception("Validation error")
    except Exception as exc:
        logger.exception("Unexpected error")
            
        

if __name__ == "__main__":
    asyncio.run(main())