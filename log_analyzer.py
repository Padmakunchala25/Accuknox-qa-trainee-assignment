

#!/usr/bin/env python3

import argparse
import re
from collections import Counter

LOG_PATTERN = re.compile(
    r'(?P<ip>\S+)\s+\S+\s+\S+\s+'
    r'\[[^\]]+\]\s+'
    r'"(?P<method>\S+)\s+(?P<page>\S+)\s+[^"]+"\s+'
    r'(?P<status>\d{3})\s+(?P<size>\S+)'
)


def analyze_log(file_path):
    total_requests = 0
    errors_404 = 0
    pages = Counter()
    ips = Counter()
    invalid_lines = 0

    try:
        with open(file_path, "r", encoding="utf-8", errors="replace") as log_file:
            for line in log_file:
                match = LOG_PATTERN.search(line)

                if not match:
                    invalid_lines += 1
                    continue

                total_requests += 1

                ip = match.group("ip")
                page = match.group("page").split("?")[0]
                status = match.group("status")

                ips[ip] += 1
                pages[page] += 1

                if status == "404":
                    errors_404 += 1

    except FileNotFoundError:
        print(f"Error: File not found: {file_path}")
        return 1
    except PermissionError:
        print(f"Error: Permission denied: {file_path}")
        return 1
    except OSError as error:
        print(f"Error reading file: {error}")
        return 1

    print("\n========== WEB SERVER LOG REPORT ==========")
    print(f"Total requests: {total_requests}")
    print(f"404 errors: {errors_404}")

    print("\nMost requested pages:")
    for page, count in pages.most_common(5):
        print(f"{page}: {count}")

    print("\nIP addresses with most requests:")
    for ip, count in ips.most_common(5):
        print(f"{ip}: {count}")

    print(f"\nInvalid log lines: {invalid_lines}")
    print("===========================================")

    return 0


def main():
    parser = argparse.ArgumentParser(
        description="Analyze Apache/Nginx web server access logs."
    )
    parser.add_argument("file", help="Path to the web server log file")
    args = parser.parse_args()

    return analyze_log(args.file)


if __name__ == "__main__":
    raise SystemExit(main())
