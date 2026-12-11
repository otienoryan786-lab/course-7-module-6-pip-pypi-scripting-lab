"""Generate a timestamped log file from a list of log entries."""
from datetime import datetime

import requests


def generate_log(data):
    """Write each entry in `data` to a file named log_YYYYMMDD.txt.

    Args:
        data (list): A list of log entries (strings).

    Returns:
        str: The name of the file that was written.

    Raises:
        ValueError: If `data` is not a list.
    """
    # STEP 1: Validate input
    if not isinstance(data, list):
        raise ValueError("Log data must be provided as a list.")

    # STEP 2: Build the filename from today's date, e.g. log_20261211.txt
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # STEP 3: Write one entry per line (an empty list creates an empty file)
    with open(filename, "w") as file:
        file.writelines(f"{entry}\n" for entry in data)

    # STEP 4: Confirm to the user, including the filename
    print(f"Log written to {filename}")

    return filename

# Use requests to fetch data from a public API
def fetch_data():
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1")

    if response.status_code == 200:
        return response.json()
    return {}


if __name__ == "__main__":
    post = fetch_data()
    print("Fetched Post Title:", post.get("title", "No title found"))
