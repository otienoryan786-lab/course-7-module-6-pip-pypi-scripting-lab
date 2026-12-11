"""Compatibility entry point for the generate_log module."""

from lib import generate_log as _generate_log

fetch_data = _generate_log.fetch_data
generate_log = _generate_log.generate_log
requests = _generate_log.requests


if __name__ == "__main__":
    post = fetch_data()
    print("Fetched Post Title:", post.get("title", "No title found"))
