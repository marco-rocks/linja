from bs4 import BeautifulSoup
import requests
import pandas as pd

title = 'RH'
title = title.replace(" ", "+")
location = 'Brazil'

found_jobs = []

for start in range(0, 1000, 10):
    jobs_list_url = f'https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?keywords={title}&start={start}&location={location}'
    jobs_list = requests.get(jobs_list_url)
    jobs_data = jobs_list.text
    found_jobs.append(jobs_data)


page_jobs = []
for job_found in found_jobs:
    job_html = BeautifulSoup(job_found, "html.parser")

    page_jobs.extend(job_html.find_all("li"))

jobs_id_list = []

for job in page_jobs:
    base_card_div = job.find("div", {"class": "base-card"})
    job_id = base_card_div.get("data-entity-urn").split(":")[3]
    jobs_id_list.append(job_id)

job_list = []

for job_id in jobs_id_list:
    job_url = f'https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/{job_id}'
    job_response = requests.get(job_url).text
    job_soup = BeautifulSoup(job_response, "html.parser")

    job_post = {}

    try:
        job_post["title"] = job_soup.find("h2", {"class": "top-card-layout__title"}).text.strip()
    except:
        job_post["title"] = None

    try:
        job_post["company_name"] = job_soup.find("a", {"class": "topcard__org-name-link"}).text.strip()
    except:
        job_post["company_name"] = None

    try:
        job_post["posted_time"] = job_soup.find("span", {"class": "posted-time-ago__text"}).text.strip()
    except:
        job_post["posted_time"] = None

    try:
        job_post["description"] = job_soup.find("div", {"class": "description__text"}).text.strip()
    except:
        job_post["description"] = None

    job_post["url"] = f'https://www.linkedin.com/jobs/view/{job_id}'

    job_list.append(job_post)

jobs_df = pd.DataFrame(job_list)
jobs_df.to_json