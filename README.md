# Project Overview

JobIn is a job discovery and job-matching application designed to help users find relevant job opportunities and evaluate how well each opportunity aligns with their profile.

The project is currently being developed as a modular system in which different responsibilities are separated into independent components. The Python side of the application is responsible for collecting job data, processing job information, and integrating with language models for profile-to-job matching. The application is also being designed with future integration with a JavaScript/Node.js backend in mind.

The main goal of JobIn is not only to retrieve job openings, but to transform raw job listings into useful recommendations for the user.

Instead of simply displaying a list of available positions, the system is intended to analyze each opportunity based on information such as the user's skills, experience, education, preferred roles, and professional interests.

---

# Main Workflow

The application follows a pipeline-based workflow.

First, the system searches for job opportunities based on parameters such as job title and location.

The search module retrieves the available job postings and extracts the identifiers associated with each listing.

These identifiers are then used to retrieve additional information about each individual job, such as:

* Job title
* Company name
* Publication time
* Job description
* Public job URL

The extracted information is converted into Python dictionaries and stored temporarily in memory as structured data.

A simplified representation of the resulting structure is:

```json
{
  "id": "123456789",
  "title": "Data Analyst",
  "company_name": "Example Company",
  "posted_time": "2 days ago",
  "description": "Job description...",
  "url": "https://www.linkedin.com/jobs/view/123456789"
}
```

This structure allows the application to easily transmit the data to other components and, in the future, return the information through an API.

---

# Job Search and Scraping

The current version of JobIn includes a job scraping module written in Python.

Its responsibility is to communicate with the external job listing source, retrieve the HTML returned by the platform, and make this information available to the rest of the application.

The scraping process is divided into smaller responsibilities instead of being implemented as a single large script.

The application first requests job search pages using the selected job title and location.

The returned HTML is then sent to the parser module, which extracts the job identifiers from each result.

After the identifiers have been collected, the application can request the detailed page associated with each job.

This separation makes the code easier to understand, test, maintain, and eventually replace if another job data source is introduced.

---

# HTML Parsing

JobIn uses HTML parsing to convert unstructured webpage content into structured application data.

The parsing module is responsible for locating the HTML elements associated with relevant job information.

For example, it extracts fields such as:

```text
Job title
Company name
Publication time
Description
Job identifier
```

The parser is intentionally separated from the HTTP request layer.

This means that the component responsible for retrieving HTML does not need to understand the structure of the webpage, and the parser does not need to know how the HTML was obtained.

Conceptually:

```text
HTTP request
     ↓
Raw HTML
     ↓
Parser
     ↓
Structured Python data
```

This separation is particularly useful because HTML structures used by external websites may change over time.

If the source changes the CSS classes or structure of a job listing, most of the required adjustments can remain isolated inside the parser module.

---

# Request Handling

HTTP requests are centralized in the scraping layer.

Instead of creating independent request logic throughout the application, JobIn uses shared functions responsible for communicating with the external service.

This makes it possible to manage behavior such as:

* Request timeouts
* HTTP errors
* Rate limiting
* Retry attempts
* Pagination

The application currently includes handling for HTTP status code `429 Too Many Requests`.

When the external service temporarily refuses additional requests because of rate limiting, the application can wait and retry instead of immediately terminating the entire execution.

The system can also limit pagination and the number of requests performed while the application is being tested.

---

# Pagination

Job search results may be divided into multiple result pages.

JobIn handles this process using pagination offsets.

For example:

```text
start=0
start=10
start=20
start=30
...
```

Each request retrieves another portion of the available job results.

The pagination logic is configurable so that the system can control how far the search should continue.

The project also avoids storing duplicate job identifiers when the same opportunity appears more than once during the search process.

---

# Services Layer

The services layer coordinates the main business workflows of the Python application.

Instead of allowing the entry point of the application to directly manage scraping, parsing, matching, and other operations, service functions orchestrate the different modules.

For example, the job search service conceptually performs the following operations:

```text
Receive search parameters
        ↓
Find job IDs
        ↓
Fetch job details
        ↓
Parse job information
        ↓
Return structured jobs
```

The main application therefore only needs to call a function such as:

```python
jobs = search_jobs(
    title="Data Analyst",
    location="Brazil"
)
```

The internal details of scraping and parsing remain hidden from the caller.

This design makes the application easier to integrate with a future backend.

---

# Artificial Intelligence Integration

Another major component of JobIn is the integration with Large Language Models.

The purpose of the AI layer is to evaluate how compatible a job opportunity is with a specific user.

The project currently uses Ollama as the model interface and is being designed to support cloud-based model execution.

Instead of requiring the language model to run locally on the same machine as the application, the system can communicate with a remote model through an API.

This approach is especially useful for future deployment because the application server does not need to provide the computational resources necessary to run a large language model.

Conceptually:

```text
Python application
       ↓
Ollama Cloud API
       ↓
Language model
       ↓
Structured analysis
```

---

# User and Job Matching

The job-matching component is intended to combine two main sources of information:

1. The user's professional profile
2. The job description obtained by the scraper

The user profile may eventually contain information such as:

```text
Skills
Education
Professional experience
Preferred job roles
Seniority level
Location
Technologies
Career interests
```

This information can then be compared with the requirements and responsibilities found in each job description.

The language model can analyze both inputs and generate a compatibility assessment.

Instead of returning only a paragraph of natural language, the project is being designed to eventually return structured results.

For example:

```json
{
  "score": 84,
  "matching_skills": [
    "Python",
    "SQL",
    "Power BI"
  ],
  "missing_skills": [
    "AWS",
    "Airflow"
  ],
  "reason": "The user's current technical background strongly matches the data analysis responsibilities of the position, although some cloud and orchestration technologies are not present in the profile."
}
```

This structured format is significantly easier for another application layer to consume.

---

# Job Ranking

Once each job has been analyzed, the system can use the compatibility score to rank the opportunities.

A future result could therefore look like:

```text
1. Data Analyst — 91%
2. Junior Data Engineer — 86%
3. Business Intelligence Analyst — 81%
4. Backend Developer — 63%
```

This allows JobIn to move beyond traditional keyword-based job search.

The long-term goal is to prioritize opportunities that are more closely related to the user's actual background rather than simply returning jobs that contain the searched title.

---

# Modular Architecture

The Python application is organized into separate modules based on responsibility.

A possible project structure is:

```text
JobIn/
│
├── main.py
│
├── src/
│   ├── config/
│   │   └── config.py
│   │
│   ├── scraper/
│   │   ├── scraper.py
│   │   └── parser.py
│   │
│   ├── ai/
│   │   ├── ollama.py
│   │   └── prompts.py
│   │
│   └── services/
│       ├── jobs.py
│       └── matching.py
│
├── tests/
├── requirements.txt
└── README.md
```

Each directory represents a different application responsibility.

## `config`

Contains application configuration such as:

* External URLs
* Request timeout values
* Pagination settings
* Model configuration
* API-related configuration

## `scraper`

Responsible for retrieving job information from external sources.

## `parser`

Responsible for converting HTML into structured Python data.

## `ai`

Responsible for communicating with language models.

The rest of the application does not need to know whether the selected model is running locally, remotely, or through another provider.

## `services`

Contains the application workflows that combine the lower-level modules.

Examples include:

```text
Searching jobs
Matching jobs to users
Ranking opportunities
```

---

# Integration With Node.js

The project is being designed so that Python does not necessarily need to be the main public backend of the application.

A possible future architecture is:

```text
Frontend
   ↓
Node.js API
   ↓
Python service
   ↓
Job source + AI model
```

In this architecture, Node.js would be responsible for the main application server.

Possible Node.js responsibilities include:

```text
Authentication
User management
Database access
Public API routes
Frontend communication
Application permissions
```

The Python service would remain focused on workloads where Python provides the most value:

```text
Job collection
HTML parsing
Data processing
AI-based job matching
Ranking
```

The communication between Node.js and Python could occur through an internal HTTP API or another service-to-service communication mechanism.

---

# Data Exchange

JSON is intended to be the main data exchange format between components.

Python dictionaries and lists can be serialized as JSON and consumed directly by JavaScript.

For example, Python may produce:

```python
{
    "title": "Data Analyst",
    "company_name": "Example Company",
    "match_score": 87
}
```

The Node.js or frontend application would receive:

```json
{
  "title": "Data Analyst",
  "company_name": "Example Company",
  "match_score": 87
}
```

The JavaScript application can then access:

```javascript
job.title
job.company_name
job.match_score
```

This creates a clear contract between the Python and JavaScript components.

---

# Current Development Goals

The project is currently focused on establishing a reliable foundation before introducing additional application complexity.

The main development priorities are:

* Keep the code modular and easy to understand
* Separate scraping, parsing, AI, and business logic
* Improve error handling
* Handle rate limiting gracefully
* Retrieve structured job information
* Integrate cloud-based language models
* Define the structure of user profile data
* Compare users with individual job opportunities
* Return structured compatibility results
* Prepare the Python application for future integration with Node.js

Future stages may introduce:

* Persistent database storage
* Authentication
* User accounts
* Saved jobs
* Job recommendation history
* Search filters
* Job ranking
* Resume analysis
* Skill-gap analysis
* Node.js API integration
* Web frontend
* Alternative job data sources
* Automated testing
* Production deployment

---

# Long-Term Vision

JobIn is intended to become more than a traditional job search tool.

Traditional job search platforms primarily depend on filters and keywords selected by the user.

JobIn aims to add another layer by evaluating the relationship between the user and each opportunity.

The application should eventually be able to answer questions such as:

```text
Which available jobs are the strongest match for this user?

Why does a specific position match their profile?

Which required skills does the user already have?

Which skills are currently missing?

Which opportunities should the user prioritize?

How can the user improve their profile for similar positions?
```

The combination of job discovery, structured data processing, and language-model-based analysis is therefore the central concept of the project.

The goal is to transform a large and often overwhelming set of job opportunities into a smaller, more relevant, and more understandable set of recommendations for each user.
