#!/usr/bin/env python3

import argparse
import ssl
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def check_health(url, timeout, insecure=False):
    context = ssl._create_unverified_context() if insecure else ssl.create_default_context()

    request = Request(
        url,
        headers={"User-Agent": "AccuKnox-Health-Checker/1.0"}
    )

    start_time = time.perf_counter()

    try:
        with urlopen(request, timeout=timeout, context=context) as response:
            status_code = response.status
            elapsed = time.perf_counter() - start_time
            result = "UP" if 200 <= status_code < 400 else "DOWN"

    except HTTPError as error:
        status_code = error.code
        elapsed = time.perf_counter() - start_time
        result = "DOWN"

    except (URLError, TimeoutError, OSError) as error:
        elapsed = time.perf_counter() - start_time
        status_code = "Unavailable"
        result = "DOWN"
        print(f"Error: {error}")

    print("\n========== APPLICATION HEALTH REPORT ==========")
    print(f"URL: {url}")
    print(f"Status Code: {status_code}")
    print(f"Response Time: {elapsed:.3f} seconds")
    print(f"Application Status: {result}")
    print("================================================")

    return 0 if result == "UP" else 1


def main():
    parser = argparse.ArgumentParser(
        description="Check application availability using HTTP status codes."
    )
    parser.add_argument("url", help="Application URL (HTTP or HTTPS)")
    parser.add_argument("--timeout", type=float, default=5,
                        help="Request timeout in seconds (default: 5)")
    parser.add_argument("--insecure", action="store_true",
                        help="Skip TLS certificate verification (testing only)")

    args = parser.parse_args()

    return check_health(args.url, args.timeout, args.insecure)


if __name__ == "__main__":
    raise SystemExit(main())
