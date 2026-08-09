"""
This module conects scraper.py and parser.py

It knows the whole process, but don't know the internal details from HTTP or even HTML parsing
"""

from ..config.config import MAX_SEARCH_OFFSET, PAGE_STEP
from ..scraper.scraper  import fetch_search_page, fetch_job_page
from ..scraper.parser import extracts_jobs_id, parse_job

def find_job_ids(
    title: str,
    location: str,
) -> list[str]:

    job_ids = []

    for start in range(
        0,
        MAX_SEARCH_OFFSET,
        PAGE_STEP,
    ):
        search_html = fetch_search_page(
            title=title,
            location=location,
            start=start,
        )

        if search_html is None:
            break

        page_job_ids = extracts_jobs_id(search_html)

        if not page_job_ids:
            break

        for job_id in page_job_ids:
            if job_id not in job_ids:
                job_ids.append(job_id)

    return job_ids

def fetch_jobs(job_ids: list[str]) -> list[dict]:
    """
    Searches for the details of each ID and returns a list of jobs opportunities
    """

    jobs = []

    for job_id in job_ids:
        job_html = fetch_job_page(job_id)
        job = parse_job(job_id, job_html)
        jobs.append(job)

    return jobs

def search_jobs(title: str, location: str) -> list[dict]:
    """
    Executes the whole workflow from job search

    This is the main function that the rest of the application needs to know
    """

    job_ids = find_job_ids(
        title = title,
        location = location,
    )

    jobs = fetch_jobs(job_ids)

    return jobs