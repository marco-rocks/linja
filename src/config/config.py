import os

from dotenv import load_dotenv

load_dotenv()

OLLAMA_HOST = "https://ollama.com"

OLLAMA_API_KEY = os.getenv("OLLAMA_API_KEY")

OLLAMA_MODEL = "gemma4:31b"



"""
General configurations from the scraper

These values can be changed as you wish for getting more accurate results
"""

SEARCH_URL = "https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search"
JOB_URL = "https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/{job_id}"
PUBLIC_JOB_URL = "https://www.linkedin.com/jobs/view/{job_id}"

# LinkedIn search pagination
PAGE_STEP = 10

# Maximum pagination offset
MAX_SEARCH_OFFSET = 1000

# Maximum number of jobs processed in one execution
MAX_JOBS = 10

# Defining a max time for a request
REQUEST_TIMEOUT = 10

# Number of attempts after receiving HTTP 429
MAX_RETRIES = 3