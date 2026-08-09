"""
Application entrypoint
"""

import requests
import pprint

from src.services.jobs import search_jobs

def main():
    title = "RH"
    location = "Brazil"

    try:
        jobs = search_jobs(
            title = title,
            location = location
        )

        print(f"{len(jobs)} opportunities found.")
        pprint.pprint(jobs)

    except requests.RequestException as error:
        print(f"Error during application execution: {error}")

if __name__ == "__main__":
    main()