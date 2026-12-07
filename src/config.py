"""Environment-based configuration for Cricbuzz Live Match Analytics."""

import os
from dotenv import load_dotenv

load_dotenv()

DEFAULT_RAPIDAPI_HOST = "cricbuzz-cricket.p.rapidapi.com"


def get_rapidapi_headers():
    """Return RapidAPI headers, requiring a key from the local environment."""
    api_key = os.getenv("RAPIDAPI_KEY")
    if not api_key:
        raise RuntimeError(
            "RAPIDAPI_KEY is missing. Copy .env.example to .env and add your RapidAPI key."
        )

    return {
        "X-RapidAPI-Key": api_key,
        "X-RapidAPI-Host": os.getenv("RAPIDAPI_HOST", DEFAULT_RAPIDAPI_HOST),
    }


def get_mysql_config():
    """Return MySQL connection settings from environment variables."""
    password = os.getenv("MYSQL_PASSWORD")
    if password is None:
        raise RuntimeError(
            "MYSQL_PASSWORD is missing. Add your local MySQL password to the .env file."
        )

    return {
        "host": os.getenv("MYSQL_HOST", "localhost"),
        "user": os.getenv("MYSQL_USER", "root"),
        "password": password,
        "database": os.getenv("MYSQL_DATABASE", "crickbuzz"),
    }
