import time

import requests

from src.config.config import (
    JOB_URL,
    MAX_RETRIES,
    REQUEST_TIMEOUT,
    SEARCH_URL,
)


def make_request(
    url: str,
    params: dict | None = None,
) -> str | None:
    """
    Executes an HTTP request.

    If LinkedIn returns HTTP 429, waits before trying again.

    Returns:
        str: HTML returned by LinkedIn.
        None: If the rate limit persists after all attempts.
    """

    for attempt in range(MAX_RETRIES):
        response = requests.get(
            url,
            params=params,
            timeout=REQUEST_TIMEOUT,
        )

        # HTTP 429 means that LinkedIn is currently
        # refusing requests because of rate limiting.
        if response.status_code == 429:
            retry_after = response.headers.get("Retry-After")

            if retry_after and retry_after.isdigit():
                wait_time = int(retry_after)
            else:
                # Exponential backoff:
                # attempt 0 -> 2 seconds
                # attempt 1 -> 4 seconds
                # attempt 2 -> 8 seconds
                wait_time = 2 ** (attempt + 1)

            print(
                f"LinkedIn rate limit reached. "
                f"Waiting {wait_time} seconds..."
            )

            time.sleep(wait_time)
            continue

        # Raises an exception for other HTTP errors,
        # such as 404 or 500.
        response.raise_for_status()

        return response.text

    print(
        "LinkedIn continued returning HTTP 429. "
        "Stopping this request."
    )

    return None


def fetch_search_page(
    title: str,
    location: str,
    start: int,
) -> str | None:
    """
    Fetches one LinkedIn job search page.
    """

    params = {
        "keywords": title,
        "location": location,
        "start": start,
    }

    return make_request(
        url=SEARCH_URL,
        params=params,
    )


def fetch_job_page(job_id: str) -> str | None:
    """
    Fetches the HTML page of a specific LinkedIn job.
    """

    url = JOB_URL.format(job_id=job_id)

    return make_request(url=url)