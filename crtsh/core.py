"""Core logic for orchestrating the subdomain search."""

import sys

from .client import get_certificates
from .utils import parse_subdomains


async def find_subdomains(domain: str, silent: bool) -> list[str]:
    """Finds and returns a list of subdomains for a given domain.

    This function orchestrates the process of fetching certificate data,
    parsing it for subdomains, and returning a sorted list of unique results.

    Args:
        domain: The domain to search for subdomains.
        silent: If True, suppresses status messages.

    Returns:
        A sorted list of unique subdomains.
    """
    certificates = await get_certificates(domain, silent)
    if not silent:
        print(f"[*] Found {len(certificates)} certificates.", file=sys.stderr)

    subdomains = parse_subdomains(certificates, domain)

    if not silent:
        print(f"[*] Found {len(subdomains)} unique subdomains.", file=sys.stderr)

    return sorted(list(subdomains))