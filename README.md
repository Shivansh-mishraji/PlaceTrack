# PlaceTrack

**A Python application tracker evolving into a production-ready backend system.**

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Version](https://img.shields.io/badge/Version-v0.1.0-blue)
![Tests](https://img.shields.io/badge/Tests-7%20passed-brightgreen)
![Stage](https://img.shields.io/badge/Stage-Stable%20CLI-0f766e)

PlaceTrack helps students and job seekers organize internship and job applications, track their status and maintain records locally.

**Current milestone:** v0.1.0 — stable CLI development approved, 17 December 2026. GitHub release tagging is pending.

## Features

- Add, view, update and delete applications.
- Case-insensitive company search and status filtering.
- Permanent UUID-based application identifiers.
- JSON persistence across restarts.
- Input and stored-record validation, including strict dates and rejection of future dates.
- Atomic file replacement and in-memory rollback on reported save failures.
- Modular configuration and storage logic.
- Automated validation and storage tests.

## Getting started

Tested on Windows with Python 3.13.17. The CLI uses only the Python standard library.

From the project directory:

```bash
python main.py
```

```text
========== MAIN MENU ==========
1. Add Application
2. View All Applications
3. Search by Company
4. Filter by Status
5. Update Application
6. Delete Application
7. Exit
===============================
```

Records are stored in `applications.json` in the working directory. The file is created when data is saved. Keep personal application data out of Git.

## Project structure

```text
PlaceTrack/
├── main.py
├── config.py
├── storage.py
├── README.md
├── tests/
│   └── test_storage.py
└── docs/
    └── images/
        ├── roadmap.png
        ├── data-model.png
        ├── menu-flow.png
        └── target-architecture.png
```

`main.py` handles CLI interaction and application operations; `config.py` holds the filename and allowed statuses; `storage.py` handles record validation, loading and saving. Local data and generated caches are excluded from the intended source layout.

## Data model

```json
{
  "application_id": "1aa2bd98-dc25-42af-9497-10199c8d4e58",
  "company_name": "Example Company",
  "roll_no": "46",
  "location": "Bengaluru",
  "date": "24-11-2022",
  "status": "Offered"
}
```

Allowed statuses: Applied, Interviewing, Offered, Rejected, Withdrawn.

![Data model evolution](docs/images/data-model.png)

![Original menu flow](docs/images/menu-flow.png)

## Testing

Install the development-only testing dependency and run the suite:

```bash
python -m pip install pytest==8.3.3
python -m pytest -v
```

| Test | Result |
|---|---|
| Save and load round trip | Passed |
| Valid application | Passed |
| Invalid status | Passed |
| Missing required key | Passed |
| Invalid date format | Passed |
| Impossible calendar date | Passed |
| Future date | Passed |

Latest submitted local run: **7 passed in 0.16s**, Python 3.13.17, pytest 8.3.3. Temporary directories isolate storage tests from real records.

Manual verification also demonstrated startup, adding records, UUID generation, listing, search, matching and nonmatching filters, update with unchanged UUID, confirmed deletion, exit and persistence after restart. These results do not establish full code coverage or production readiness.

## Development history

| Version | Milestone | Status |
|---|---|---|
| v0.0.1–v0.0.5 | Python fundamentals, records, menu and input validation | Completed |
| v0.0.6–v0.0.9 | Functions, search/filter, update and delete | Completed |
| v0.0.10 | JSON persistence | Completed |
| v0.0.11 | Permanent application IDs | Completed |
| v0.0.12 | Data integrity and validation | Completed |
| v0.0.13 | Atomic file storage and rollback | Completed |
| v0.0.14 | Reusable update logic | Completed |
| v0.0.15 | Modular architecture | Completed |
| v0.0.16 | Automated testing | Completed |
| v0.1.0 | Stable CLI | Development approved; release pending |

## Upcoming roadmap

![Original learning roadmap](docs/images/roadmap.png)

The diagram records the original learning plan. The following accelerated milestones supersede its version schedule. Future features are proposals, not implemented capabilities.

| Milestone | Planned scope |
|---|---|
| v0.2.0 | SQL, PostgreSQL, schema design, constraints, transactions and database integration |
| v0.3.0 | FastAPI, HTTP, REST endpoints, schemas, error handling and API tests |
| v0.4.0 | Authentication, authorization and per-user data isolation |
| v1.0.0 | Migrations, Docker, CI/CD, deployment, security review, observability, recovery and documentation |

Learn SQL before introducing an ORM. Keep the backend modular; add caching, background jobs and other advanced components only when justified by a measured need. Production release requires verified deployment, security and recovery checks.

## Target architecture

![Proposed production backend architecture](docs/images/target-architecture.png)

The target diagram describes future components. The current implementation is a local Python CLI with JSON storage, not a deployed web service.

## Learning approach

PlaceTrack is built incrementally through independent implementation, code review, debugging and testing. Each milestone introduces concepts when a practical requirement needs them.

## Current limitations

- Single-process, local CLI; no database, API, authentication or cloud deployment yet.
- UUIDs are generated for new records, but stored UUID format and uniqueness are not independently validated.
- Atomic replacement is not a complete backup, crash-recovery or concurrent-write solution.
- Automated tests cover selected validation and persistence cases, not every failure path or CLI workflow.

## Next step

Publish the verified CLI checkpoint, then begin PostgreSQL integration.
