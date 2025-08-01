"""Utility functions for domain validation and parsing."""

import re
from typing import Set


def is_valid_domain(domain: str) -> bool:
    """Checks if a string is a valid domain name.

    Args:
        domain: The domain string to validate.

    Returns:
        True if the domain is valid, False otherwise.
    """
    pattern = re.compile(
        r"^([a-zA-Z0-9]([a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,6}$"
    )
    return pattern.match(domain) is not None


def parse_subdomains(certificates: list[dict[str, any]], domain: str) -> Set[str]:
    """Parses subdomains from a list of certificate records.

    This function iterates through certificate records from crt.sh,
    extracts common names and subject alternative names, and filters for
    valid subdomains of the target domain.

    Args:
        certificates: A list of certificate dictionaries from crt.sh.
        domain: The target domain to find subdomains for.

    Returns:
        A set of unique subdomains.
    """
    subdomains = set()
    for cert in certificates:
        common_name = cert.get("common_name", "")
        name_value = cert.get("name_value", "")

        for name in [common_name] + name_value.splitlines():
            # Ensure the name is a subdomain and not the domain itself
            if name.endswith(f".{domain}") and name != domain:
                # Clean up wildcard entries
                clean_name = name.lstrip("*.")
                if clean_name and clean_name != domain:
                    subdomains.add(clean_name)
    return subdomains