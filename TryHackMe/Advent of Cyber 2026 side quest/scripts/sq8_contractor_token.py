#!/usr/bin/env python3
# Created By: Shankar Adhikary (hacker_anna)
"""Exchanges a temporary contractor grant for a token for the requested scope."""

import argparse
import json
import os
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("grant", type=Path, help="JSON returned by the JIT onboarding")
    parser.add_argument("scope", help="Entra scope, for example api://.../.default")
    parser.add_argument("output", type=Path, help="file to write only the JWT to")
    args = parser.parse_args()

    grant = json.loads(args.grant.read_text(encoding="utf-8"))
    form = urlencode({
        "client_id": grant["clientId"],
        "client_secret": grant["clientSecret"],
        "grant_type": "client_credentials",
        "scope": args.scope,
    }).encode("ascii")
    url = f"https://login.microsoftonline.com/{grant['tenantId']}/oauth2/v2.0/token"
    request = Request(url, data=form, headers={"Content-Type": "application/x-www-form-urlencoded"})
    with urlopen(request, timeout=20) as response:
        token = json.load(response)["access_token"]

    descriptor = os.open(args.output, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(descriptor, "w", encoding="ascii") as destination:
        destination.write(token)
    os.chmod(args.output, 0o600)
    print(f"Token written to {args.output}")


if __name__ == "__main__":
    main()
