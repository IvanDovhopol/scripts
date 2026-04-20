#!/usr/bin/env python3
import re
import sys
from urllib.parse import parse_qs, urlparse


def extract_param_numbers(url: str, param: str = "gameCategories") -> list:
    query = urlparse(url).query
    params = parse_qs(query)
    values = params.get(param, [])
    numbers = [int(v) for v in values if re.fullmatch(r"-?\d+", v)]
    return numbers


if len(sys.argv) < 2:
    print("Usage: python3 script.py <url>")
    print("Example: python3 script.py 'http://example.com/?testParam=42&testParam=7'")
    sys.exit(1)

url = sys.argv[1]
result = extract_param_numbers(url)

print(result)
