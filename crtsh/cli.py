"""Command-line interface for the crt.sh subdomain scanner."""

import argparse
import sys

from .utils import is_valid_domain


def parse_arguments() -> argparse.Namespace:
    """Parses command-line arguments and performs initial validation.

    This function sets up the argument parser, defines the expected
    arguments, and validates the domain format before returning the
    parsed arguments.

    Returns:
        An argparse.Namespace object containing the parsed arguments.
    """
    parser = argparse.ArgumentParser(
        description="Find subdomains using crt.sh certificate transparency logs."
    )
    parser.add_argument("domain", help="The domain to search for subdomains.")
    parser.add_argument(
        "-s",
        "--silent",
        action="store_true",
        help="Suppress debug messages and only print subdomains.",
    )
    args = parser.parse_args()

    if not is_valid_domain(args.domain):
        if not args.silent:
            print(f"[!] Invalid domain format: {args.domain}", file=sys.stderr)
        sys.exit(1)

    return args