
import json
import logging
from pathlib import Path

import requests

logger = logging.getLogger(__name__)


def fetch_api_data(
    url: str,
    output_path: str | Path
) -> list | dict | None:
    """Fetch JSON data from an API and save it to a file."""

    try:
        logger.info("Fetching data from API...")

        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with open(output_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        logger.info("Data fetched and saved successfully!")

        return data

    except requests.exceptions.RequestException as error:
        logger.error("API request failed: %s", error)

    except (ValueError, json.JSONDecodeError) as error:
        logger.error("Invalid JSON response: %s", error)

    except OSError as error:
        logger.error("File operation failed: %s", error)

    return None
