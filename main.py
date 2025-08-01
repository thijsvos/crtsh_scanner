"""Main entrypoint for the crt.sh subdomain scanner.

This script serves as the primary execution point. It parses command-line
arguments and calls the core application logic.
"""

import asyncio
import sys
import traceback

import aiohttp

from crtsh.cli import parse_arguments
from crtsh.core import find_subdomains


async def main() -> None:
    """The main asynchronous function.

    Parses arguments, runs the subdomain search, and prints the results.
    """
    args = parse_arguments()

    try:
        subdomains = await find_subdomains(args.domain, args.silent)
        for subdomain in subdomains:
            print(subdomain)
    except (aiohttp.ClientError, asyncio.TimeoutError) as e:
        if not args.silent:
            print(f"[!] Network error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception:
        if not args.silent:
            print("[!] An unexpected error occurred:", file=sys.stderr)
            traceback.print_exc(file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
