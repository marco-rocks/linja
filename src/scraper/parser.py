"""
Responsible for transforming HTML in useful data

This file contains all the management from LinkedIn's HTML Structure

If LinkedIn change the class names in the future, this will be the major file to be changed
"""

from bs4 import BeautifulSoup
from ..config.config import PUBLIC_JOB_URL

def extracts_jobs_id(search_html: str) -> list[str]:
    """
    Extracts the IDs from the jobs found in a results page
    """

    soup = BeautifulSoup(search_html, "html.parser")
    job_ids = []

    for job_item in soup.find_all("li"):
        base_card = job_item.find("div", class_="base-card")

        if base_card is None:
            continue

        entity_urn = base_card.get("data-entity-urn")

        # Example:
        # urn:li:jobPosting:123456789

        if not entity_urn:
            continue

        parts = entity_urn.split(":")

        if len(parts) < 4:
            continue

        job_id = parts[-1]
        job_ids.append(job_id)

    return job_ids

def get_element_text(soup: BeautifulSoup, tag: str, class_name: str) -> str | None:
    """
    Returns the text from a HTML element or none if it doesn't exist

    This function based on the DRY (Don't Repeat Yourself) concept to retrieve information like job title, company name, post date and description
    """

    element = soup.find(tag, class_=class_name)

    if element is None:
        return None

    return element.get_text(" ", strip = True)

def parse_job(job_id: str, job_html: str) -> dict:
    """
    Turns the HTML from a job into a Python dictionary
    """

    soup = BeautifulSoup(job_html, "html.parser")

    # A Python dict is very similar conceptually to a JavaScript object and can be converted to JSON directly

    job = {
        "id": job_id,

        "location": get_element_text(
            soup,
            "span",
            "topcard__flavor topcard__flavor--bullet"
        ),

        "title": get_element_text(
            soup,
            "h2",
            "top-card-layout__title",
        ),

        "company_name": get_element_text(
            soup,
            "a",
            "topcard__org-name-link",
        ),

        "posted_time": get_element_text(
            soup,
            "span",
            "posted-time-ago__text",
        ),

        "description": get_element_text(
            soup,
            "div",
            "description__text",
        ),

        "url": PUBLIC_JOB_URL.format(job_id=job_id),
    }

    return job
