# testing/test_generate_log.py

import os
import pytest
from datetime import datetime
import generate_log as top_level_generate_log
from lib.generate_log import fetch_data, generate_log

@pytest.fixture
def log_data():
    return ["Entry one", "Entry two", "Entry three"]

@pytest.fixture
def generated_file(log_data):
    filename = generate_log(log_data)
    yield filename
    if os.path.exists(filename):
        os.remove(filename)

def test_log_file_created(generated_file):
    """Test that the log file is created with today's date in the filename."""
    assert os.path.exists(generated_file), f"{generated_file} not found."

def test_log_file_name_format(generated_file):
    """Test that the filename follows the expected naming convention."""
    today = datetime.now().strftime("%Y%m%d")
    assert generated_file == f"log_{today}.txt", "Filename does not match expected format."

def test_log_file_content_matches_input(generated_file, log_data):
    """Test that the content written to the log matches the input list."""
    with open(generated_file, "r") as file:
        lines = [line.strip() for line in file.readlines()]
    assert lines == log_data, "Log file contents do not match input data."

def test_generate_log_raises_error_on_invalid_input():
    """Test that the function raises a ValueError when input is not a list."""
    with pytest.raises(ValueError):
        generate_log("This should be a list")

def test_empty_log_list_creates_empty_file():
    """Test that passing an empty list still creates an empty log file."""
    filename = generate_log([])
    with open(filename, "r") as file:
        content = file.read()
    assert content == ""
    os.remove(filename)


def test_fetch_data_returns_json_payload(monkeypatch):
    """Test that fetch_data calls response.json() and returns its payload."""
    payload = {"title": "Fetched title"}

    class FakeResponse:
        status_code = 200

        def json(self):
            return payload

    monkeypatch.setattr(
        "lib.generate_log.requests.get",
        lambda url: FakeResponse(),
    )

    assert fetch_data() == payload


def test_top_level_generate_log_import():
    """Test that the expected top-level module exposes generate_log."""
    assert top_level_generate_log.generate_log is generate_log
