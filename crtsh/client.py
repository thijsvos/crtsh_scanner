"""Asynchronous client for fetching data from crt.sh."""

import asyncio
import random
import sys

import aiohttp
from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type,
)

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/108.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.1 Safari/605.1.15",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/108.0.0.0 Safari/537.36",
]


async def _fetch_certificates(domain: str) -> list[dict[str, any]]:
    """Performs a single request to fetch certificate data from crt.sh.

    Args:
        domain: The domain to query.

    Returns:
        A list of certificate dictionaries.

    Raises:
        aiohttp.ClientError: If a client-side error occurs.
        asyncio.TimeoutError: If the request times out.
    """
    url = f"https://crt.sh/?q={domain}&output=json"
    headers = {"User-Agent": random.choice(USER_AGENTS)}
    async with aiohttp.ClientSession() as session:
        async with session.get(
            url, timeout=30, ssl=False, headers=headers
        ) as response:
            response.raise_for_status()
            # crt.sh can return a 200 OK with an empty body for invalid queries
            if response.content_length == 0:
                return []
            return await response.json()


@retry(
    stop=stop_after_attempt(5),
    wait=wait_exponential(multiplier=1, min=2, max=16),
    retry=retry_if_exception_type((aiohttp.ClientError, asyncio.TimeoutError)),
)
async def get_certificates(domain: str, silent: bool) -> list[dict[str, any]]:
    """Fetches certificate data from crt.sh with a robust retry strategy.

    This function wraps the base fetcher with a tenacity retry decorator
    to handle transient network errors and timeouts.

    Args:
        domain: The domain to query.
        silent: If True, suppresses status and error messages.

    Returns:
        A list of certificate dictionaries.

    Raises:
        aiohttp.ClientError: If a client-side error persists after retries.
        asyncio.TimeoutError: If the request times out after retries.
    """
    if not silent:
        print(f"[*] Fetching certificates for {domain}...", file=sys.stderr)
    try:
        return await _fetch_certificates(domain)
    except (aiohttp.ClientError, asyncio.TimeoutError) as e:
        if not silent:
            print(f"[!] Error fetching certificates: {e}. Retrying...", file=sys.stderr)
        raise