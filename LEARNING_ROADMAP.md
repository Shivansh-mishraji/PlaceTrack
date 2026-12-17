# PlaceTrack

**A project-based journey from Python fundamentals to production backend engineering.**

![Learning roadmap](docs/images/roadmap.png)

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Current mission](https://img.shields.io/badge/Mission-005-2563eb)
![Stage](https://img.shields.io/badge/Stage-learning%20CLI-0f766e)

> **Current assignment:** v0.0.5 — Input validation.  
> **Latest submitted version:** v0.0.5. The CLI validates application count, required fields, dates and statuses.  
> **Last documented:** 6 December 2026. This README is a living learning plan, not a claim that the future system already exists.

## Contents

- [What are we building?](#what-are-we-building)
- [How to learn with this project](#how-to-learn-with-this-project)
- [Run the current project](#run-the-current-project)
- [Version tracker](#version-tracker)
- [Phase 1–3: Python, CLI and persistence](#phase-13-python-cli-and-persistence)
- [Phase 4: Structured software](#phase-4-structured-software)
- [Phase 5: Database integration](#phase-5-database-integration)
- [Phase 6: REST API](#phase-6-rest-api)
- [Phase 7: Multi-user and security](#phase-7-multi-user-and-security)
- [Phase 8: Professional backend](#phase-8-professional-backend)
- [Phase 9: Advanced backend](#phase-9-advanced-backend)
- [Phase 10: Deployment](#phase-10-deployment)
- [Phase 11: Production engineering](#phase-11-production-engineering)
- [Phase 12: Portfolio release](#phase-12-portfolio-release)
- [Target architecture](#target-architecture)
- [Learning record and release checklist](#learning-record-and-release-checklist)

## What are we building?

PlaceTrack helps students manage internship and job applications: where they applied, for which role, when, and what happened next.

The initial program is intentionally small. It evolves into a multi-user backend with durable storage, validated APIs, access control, reliable tests and a repeatable deployment.

**Learning goal:** implement, debug, test and explain the system independently. Learn unfamiliar concepts when the next requirement actually needs them, rather than completing a long prerequisite course.

### Product requirements (evolving)

| Priority | Requirements |
|---|---|
| Must have | Add, view, update, delete and find applications; persist records; validate inputs; isolate each user's data when multi-user support arrives. |
| Should have | REST API, filtering, pagination, testing, secure authentication, backups, deployment, logs and documentation. |
| Could have | Reminders, export, caching, background jobs and a minimal web client. These require a justified use case. |
| Won't have in the initial CLI | Databases, frameworks, external dependencies, login or cloud services. |
| Won't have in the planned first production release | Unnecessary microservices, Kubernetes clusters or automated scraping of job boards. |

## How to learn with this project

1. Read the current mission's problem and acceptance criteria.
2. Design a small change; explain why it is needed.
3. Write your own code. Use hints or documentation only when blocked.
4. Run normal, boundary and invalid-input tests.
5. Submit the code, output and checkpoint answers for review.
6. Fix defects, save the working version and only then move forward.

Do not copy a complete future implementation to skip these steps. If a concept is familiar, demonstrate it in code and move on. If a concept is new, study only the part needed for this version.

Version numbers below identify teaching checkpoints. They are not a formal promise of public Semantic Versioning compatibility. Future versions are proposed and can change after code review. Each table row is an assignment, not an instruction to implement all rows at once.

## Run the current project

Requirements: Python 3.10 or newer. No external dependencies are needed for this stage.

```bash
python --version
python main.py
```

On Windows, if `python` is not recognized, try `py main.py`.

Current folder layout:

```text
PlaceTrack/
├── main.py                 # Your existing Python code
├── README.md               # This living learning guide
└── docs/
    └── images/
        ├── roadmap.png
        ├── data-model.png
        ├── menu-flow.png
        └── target-architecture.png
```

The documentation package does not include or overwrite `main.py`. Future folders and tools should be introduced only in the version that needs them.

## Version tracker

| Status | Version | Mission | Evidence / next action |
|---|---|---|---|
| Core passed | v0.0.1 | 001 — Single application | Source reviewed; terminal output not submitted. |
| Core passed | v0.0.2 | 002 — Dictionary model | Source reviewed; naming and cleaning feedback applied in the next submission. |
| Core passed | v0.0.3 | 003 — Multiple applications | Source reviewed; add numbering and total count, improve variable names, confirm runtime tests. |
| Previous | v0.0.4 | 004 — Menu-driven CLI | Menu loop and application listing; count-based input remains. |
| **Current** | **v0.0.5** | **005 — Input validation** | Validate count, required fields, dates and allowed statuses. |
| Planned | v0.0.6–v0.1.0 | Remaining CLI work | Functions, search, updates, JSON and final CLI. |
| Planned | v0.1.1–v0.2.0 | Structured software | Modules, OOP, types and testable architecture. |
| Planned | v0.2.1–v0.3.0 | Database | SQLite, SQL and PostgreSQL. |
| Planned | v0.3.1–v0.4.0 | API | HTTP and FastAPI. |
| Planned | v0.4.1–v0.5.0 | Multi-user | Authentication and authorization. |
| Planned | v0.5.1–v0.6.0 | Professional backend | ORM, migrations, service layers, tests. |
| Planned | v0.6.1–v0.7.0 | Advanced backend | Concurrency, caching, jobs and reliability. |
| Planned | v0.7.1–v0.8.0 | Deployment | Linux, Docker, CI/CD, hosting. |
| Planned | v0.8.1–v0.9.0 | Production engineering | Observability, performance, recovery. |
| Planned | v0.9.1–v1.0.0 | Portfolio release | Documentation, security review, demonstration. |

Progress: **3 of the 10 initial CLI core objectives source-reviewed** (30% of that phase only). No claim of full runtime verification, deployment or production readiness.

## Phase 1–3: Python, CLI and persistence

### Mission 001 — v0.0.1: Basic input and output

**Problem:** Record one job application during a single execution.

**Assignment:** Collect company name, role, location, date and status using `input()`. Store the values in meaningful variables and display them using f-strings.

**Topics:** Variables, strings, standard input/output, f-strings, naming, basic program flow.

**Acceptance:** All five fields are collected and printed accurately; no external libraries, functions or classes.

**Review:** Core objective passed. Values disappear when the process exits, and invalid input is not yet handled. Terminal output is still unverified.

<details>
<summary>Illustrative terminal output</summary>

```text
Welcome to PlaceTrack v0.0.1
Enter Company Name: Amazon
Enter Your Role: Backend Engineer
Enter Location: Bengaluru
Enter Date: 04-12-2026
Enter Status: Applied

======= APPLICATION DETAILS =======
Company  : Amazon
Role     : Backend Engineer
Location : Bengaluru
Date     : 04-12-2026
Status   : Applied
```

</details>

### Mission 002 — v0.0.2: Model a record using a dictionary

**Problem:** Related fields should belong to one entity, rather than separate variables.

**Assignment:** Store the five fields in a dictionary named `application`, clean input with `strip()` and read values using dictionary keys. Keep the original output.

**Topics:** Dictionaries, key-value pairs, mutability, entity modeling, input trimming and refactoring.

**Acceptance:** All fields stored in one dictionary; output preserved; surrounding spaces removed from every field.

**Review:** Direct assignment to dictionary keys was correct. The original name `user` was misleading, and only company name was trimmed. Both were improved in v0.0.3. Use `f"Company: {application['company_name']}"` for compatibility with Python versions before 3.12.

**Checkpoint:** Why is a dictionary more suitable than a list for a record? What happens when a missing key is accessed? Answers have not yet been submitted.

### Mission 003 — v0.0.3: Store multiple applications

**Problem:** A user may have many applications, not just one.

**Assignment:** Ask for a number of applications; collect records in a loop; create a fresh dictionary inside each iteration; append each record to `applications`; display all records with numbering and a total.

**Topics:** Lists, loops, `range()`, `append()`, nested data, object references, `enumerate()`, `len()`, complexity.

![Data model evolution from variables to list of dictionaries](docs/images/data-model.png)

**Review:** The list and fresh dictionaries are correct. Remaining changes: replace `users` with a meaningful count name, correct the prompt typo, add numbering and total count. Same-quote nested f-strings require Python 3.12+. Runtime evidence and checkpoint answers remain pending.

**Tests:** One, three and zero applications; two records for the same company; inspect negative and non-numeric count behavior (validation is a later mission). Assuming fixed-size records, storing and displaying `n` records is O(n) time and O(n) space; list append is amortized O(1).

**Checkpoint:** What would happen if the same dictionary were mutated and appended repeatedly? What are the time and space complexities for `n` records?

### Mission 004 — v0.0.4: Menu-driven application (PREVIOUS)

**Problem:** Users must currently choose the number of applications before starting. They should be able to add or view applications repeatedly until they exit.

![Menu loop flowchart](docs/images/menu-flow.png)

**Assignment:** Remove the initial count prompt and use a continuous menu. Keep the same list of dictionaries. Add one record at a time and preserve the collection until the program exits.

**Topics:** `while`, `if/elif/else`, `break`, control flow, application state, truthiness, string-based menu input.

Expected interaction (illustrative, not a verified screenshot):

```text
Welcome to PlaceTrack v0.0.4

========== MAIN MENU ==========
1. Add Application
2. View All Applications
3. Exit
===============================
Enter your choice: 1
Enter Company Name: Amazon
Enter Role: Backend Engineer
Enter Location: Bengaluru
Enter Date: 05-12-2026
Enter Status: Applied

Application added successfully!

========== MAIN MENU ==========
1. Add Application
2. View All Applications
3. Exit
===============================
Enter your choice: 2

Application 1
Company  : Amazon
Role     : Backend Engineer
Location : Bengaluru
Date     : 05-12-2026
Status   : Applied
Total applications: 1

========== MAIN MENU ==========
1. Add Application
2. View All Applications
3. Exit
===============================
Enter your choice: 3
Thank you for using PlaceTrack!
```

Acceptance criteria:

- [ ] Initialize the `applications` list only once, outside the menu loop.
- [ ] Option 1 creates and appends a fresh dictionary containing all five trimmed fields.
- [ ] Option 2 displays all records, numbered from 1, with a total count.
- [ ] When the list is empty, show a clear message.
- [ ] Option 3 exits cleanly.
- [ ] Invalid menu choices (including blank or non-numeric text) do not crash the program.
- [ ] Records survive repeated menu operations within the same execution.

Do not introduce functions, classes, databases or dependencies yet. Keep everything in `main.py`.

<details>
<summary>Hints — use only if stuck</summary>

- A `while True:` loop can repeat the menu.
- Compare the trimmed input to `"1"`, `"2"` and `"3"` without converting to `int`.
- Use `if not applications` to detect an empty list.
- Use `enumerate(applications, start=1)` for numbering and `len(applications)` for the total.
- Use `break` only for the exit branch.

</details>

| Test | Expected result |
|---|---|
| Choose 2 before adding anything | Empty-list message |
| Choose 1 three times, then 2 | All three records displayed, correct count |
| Choose 2 twice | Same data; viewing does not mutate records |
| Enter `7`, `abc` or blank | Invalid-choice message; menu repeats |
| Choose 3 | Exit cleanly |

**Interview checkpoint:** (1) Why must the list be outside the `while` loop? (2) Why compare menu choices as strings instead of calling `int()`?

**Submission:** Send your updated `main.py`, terminal output or test results and the two checkpoint answers.

### Remaining CLI missions (planned)

The following are small increments. Complete and review one at a time.

| Version | Assignment / why it matters | Topics | Acceptance test |
|---|---|---|---|
| **v0.0.5 (current)** | Validate fields: reject blank company/role/location, parse date and restrict status; retry invalid input. | `datetime`, exceptions, loops, membership, normalization | Bad date, empty input, unknown status rejected; valid record added once. |
| v0.0.6 | Extract reusable add, display and validation functions. Pass the collection explicitly. | Functions, parameters, return values, scope, separation of concerns | Same menu behavior; no duplicated collection or unexpected mutation. |
| v0.0.7 | Add case-insensitive company search and status filter. | String methods, comprehensions, predicates, linear search | Multiple matches, no matches, mixed case, empty list. |
| v0.0.8 | Assign stable local IDs; update a record's status and delete a record after confirmation. | CRUD, lookup, mutation, ID uniqueness, confirmation | Unknown ID handled; deleting a record does not change other IDs. |
| v0.0.9 | Save/load JSON so applications survive restarts; handle missing or malformed files without silently discarding data. | File I/O, `json`, context managers, exceptions, temporary files | Restart restores records; corrupt file reports error; failed save leaves previous data intact. |
| v0.1.0 | Complete CLI release: manual test matrix, help text, usage examples, README and version checkpoint. | Integration testing, debugging, Git basics, documentation | Add/search/update/delete, restart and validation pass end-to-end. |

**CLI milestone:** a complete, usable, single-user tracker on your machine. JSON remains local; no network or server.

## Phase 4: Structured software

**Goal:** Make the CLI easier to change, understand and test before adding a database.

| Version | Assignment / why it matters | Topics | Acceptance test |
|---|---|---|---|
| v0.1.1 | Move input, domain logic and JSON storage into separate modules. | Imports, packages, `__name__`, separation of concerns | CLI entry point works; importing a module does not start the menu. |
| v0.1.2 | Introduce a typed `Application` dataclass; convert to/from saved dictionaries. | OOP, dataclasses, type hints, constructors | All fields round-trip through JSON without loss. |
| v0.1.3 | Move validation into domain functions and use a controlled status enum. | Enums, invariants, custom exceptions | Invalid status/date rejected outside the CLI as well. |
| v0.1.4 | Define a repository interface and separate in-memory and JSON implementations. | Abstraction, composition, protocols, dependency injection | Same service behavior with either storage implementation. |
| v0.1.5 | Add automated unit tests for validation and CRUD using temporary test data. | `unittest` or pytest, fixtures, assertions, isolation | Tests run independently and do not modify real records. |
| v0.1.6 | Add basic linting, type checks and consistent error handling. | Style, static analysis, exception boundaries, refactoring | Tests still pass; issues are understood and resolved. |
| v0.2.0 | Release the modular CLI with a documented package layout. | Maintainability, regression testing, version control | Fresh checkout runs; tests and previous CLI scenarios pass. |

Illustrative structure at the end of this phase:

```text
placetrack/
├── __init__.py
├── cli.py
├── models.py
├── validation.py
├── services.py
└── repositories/
    ├── memory.py
    └── json_file.py
tests/
main.py
README.md
```

Checkpoint: Why separate business rules from input/output? How can a storage implementation be replaced without changing business logic?

## Phase 5: Database integration

**Goal:** Learn relational storage by replacing JSON with SQL. Start locally; understand the SQL before using an ORM.

| Version | Assignment / why it matters | Topics | Acceptance test |
|---|---|---|---|
| v0.2.1 | Design the applications table and create it with SQLite. | Tables, primary keys, types, constraints, schema design | Schema initializes repeatedly without destroying data. |
| v0.2.2 | Implement insert and select operations with parameterized SQL. | `sqlite3`, CRUD, binding, SQL injection prevention | Records persist; apostrophes and SQL-like text are stored safely. |
| v0.2.3 | Implement update/delete and transaction boundaries. | `UPDATE`, `DELETE`, commit, rollback, ACID basics | Failure rolls back; unknown IDs are handled. |
| v0.2.4 | Add SQL filters, sorting, counts and a paginated list. | `WHERE`, `ORDER BY`, `LIMIT`, `OFFSET`, aggregates | Results match filters; page ordering is stable. |
| v0.2.5 | Normalize repeated company information and join records; inspect indexes. | Foreign keys, normalization, joins, query plans, indexes | Company relationships preserved; query plan inspected before and after indexing. |
| v0.2.6 | Write a one-time JSON-to-SQL importer with duplicate and error handling. | Data migration, transactions, validation, reconciliation | Import count reconciles; repeat import cannot silently duplicate records. |
| v0.2.7 | Introduce a local PostgreSQL database and adapt the repository. | PostgreSQL, drivers, connection configuration, dialect differences | CRUD and transaction tests pass against PostgreSQL. |
| v0.3.0 | Release a database-backed CLI with tested schema setup and migration instructions. | Integration tests, durability, database lifecycle | Restart retains data; SQLite/PG choice is documented and target DB tests pass. |

Starting schema concept (planned; revise as requirements evolve):

| Field | Meaning |
|---|---|
| `id` | Stable primary key |
| `company_name` | Required company name, before normalization |
| `role` | Required job title |
| `location` | Job location |
| `application_date` | Valid calendar date |
| `status` | Controlled application status |
| `created_at`, `updated_at` | Record lifecycle timestamps (added when needed) |

Checkpoint: Why use parameterized queries? When does an index improve reads, and what costs does it introduce?

## Phase 6: REST API

**Goal:** Make the same application logic available over HTTP. Keep the CLI until the API is verified.

| Version | Assignment / why it matters | Topics | Acceptance test |
|---|---|---|---|
| v0.3.1 | Run a minimal FastAPI application and add a health endpoint. | HTTP, request/response, JSON, ASGI, local server | `GET /health` returns 200 and expected JSON. |
| v0.3.2 | Add a read-only endpoint using existing services. | Routing, serialization, response schemas, dependency injection | Empty and populated lists return valid JSON. |
| v0.3.3 | Create records using a validated request schema. | POST, Pydantic, HTTP 201, validation | Invalid body rejected; valid body creates one record. |
| v0.3.4 | Add a single-record endpoint, partial update and deletion. | Path parameters, PATCH, DELETE, 404, 204 | Missing ID returns 404; updates affect the requested record only. |
| v0.3.5 | Implement query filters, bounded pagination and stable ordering. | Query parameters, limits, API contracts | Invalid limits rejected; filters and ordering correct. |
| v0.3.6 | Standardize error responses and generate OpenAPI examples. | Status codes, error mapping, OpenAPI, API testing | Client sees useful errors without internal stack traces. |
| v0.4.0 | Release a local single-user API with integration tests and usage instructions. | End-to-end HTTP tests, API versioning | Complete CRUD works through HTTP, using a test database. |

Planned endpoint contract:

| Method | Route | Purpose |
|---|---|---|
| GET | `/health` | Process health |
| POST | `/api/v1/applications` | Create an application |
| GET | `/api/v1/applications` | List/filter applications |
| GET | `/api/v1/applications/{id}` | Read one application |
| PATCH | `/api/v1/applications/{id}` | Partially update |
| DELETE | `/api/v1/applications/{id}` | Delete |

**Security boundary:** the single-user API is for local development only. Do not expose real student data publicly before authentication, authorization and deployment safeguards are implemented.

## Phase 7: Multi-user and security

**Goal:** Each student can access only their own application records.

| Version | Assignment / why it matters | Topics | Acceptance test |
|---|---|---|---|
| v0.4.1 | Add users and application ownership; define a safe migration for existing records. | Relationships, unique email, foreign keys, ownership | Every application has a valid owner; migration preserves data. |
| v0.4.2 | Add registration with secure password hashing using a maintained library. | Password hashing, salts, secret handling, validation | No plaintext password stored/logged; duplicate user rejected. |
| v0.4.3 | Implement login and an expiring authenticated session/token. | Authentication, token/session lifecycle, HTTP 401 | Valid login succeeds; expired/invalid credentials fail. |
| v0.4.4 | Enforce ownership in every CRUD query and operation. | Authorization, object-level access control, IDOR | User A cannot read, modify or delete user B's records. |
| v0.4.5 | Add logout/session revocation or a documented short-lived token strategy. | Session security, revocation, expiration, threat modeling | Logout behavior and token lifetime are tested and documented. |
| v0.4.6 | Harden configuration, login throttling, request limits and CORS policy as applicable. | Environment variables, rate limits, secure defaults | Secrets absent from Git; excessive login attempts rejected. |
| v0.5.0 | Release a multi-user API after security-focused tests. | Threat modeling, negative testing, privacy | Cross-user access tests pass for every endpoint. |

Checkpoint: What is the difference between authentication and authorization? Why is filtering by owner in the backend necessary even when a client hides other records?

## Phase 8: Professional backend

**Goal:** Improve the backend as it grows. Prefer a modular monolith over unnecessary distributed services.

| Version | Assignment / why it matters | Topics | Acceptance test |
|---|---|---|---|
| v0.5.1 | Introduce SQLAlchemy for database access after mastering raw SQL; preserve repository behavior. | ORM, sessions, mapping, unit of work | Existing CRUD tests pass against the ORM repository. |
| v0.5.2 | Introduce Alembic migrations with a safe initial baseline. | Schema versions, upgrades, rollback plans | Fresh and existing test databases migrate successfully. |
| v0.5.3 | Clarify route/service/repository boundaries and transaction ownership. | Dependency inversion, service layer, test doubles | Domain rules work without importing HTTP framework code. |
| v0.5.4 | Add dedicated API, service and database test suites. | pytest, fixtures, integration tests, coverage interpretation | Critical success, failure and authorization scenarios tested. |
| v0.5.5 | Add application history/status transitions and make updates atomic. | Domain invariants, audit trail, transactions | Status change and history entry succeed or fail together. |
| v0.5.6 | Add a CI-friendly test database configuration and deterministic seed fixtures. | Configuration, repeatability, isolated environments | Tests can run twice on fresh data with identical outcomes. |
| v0.6.0 | Release a maintainable backend with migrations and automated regression tests. | Architecture review, refactoring, testing discipline | Clean setup, migration and full test suite pass. |

## Phase 9: Advanced backend

**Goal:** Measure real problems before optimizing. Caching and jobs are learning opportunities, not mandatory production dependencies.

| Version | Assignment / why it matters | Topics | Acceptance test |
|---|---|---|---|
| v0.6.1 | Add a status-summary endpoint and measure its query cost. | Aggregation, profiling, query plans, baseline measurement | Summary matches records and baseline is reproducible. |
| v0.6.2 | Investigate concurrent requests and protect a chosen update operation. | Sync vs async I/O, concurrency, races, transactions | Concurrent test detects/prevents the chosen lost-update scenario. |
| v0.6.3 | Prototype Redis caching only for a measured read bottleneck. | Cache-aside, keys, TTL, hit rate | Cache hit/miss behavior is measured; data is scoped to the owner. |
| v0.6.4 | Invalidate cached summaries after writes; degrade safely if cache is down. | Invalidation, consistency, fallback | Writes are reflected correctly; outage does not prevent core CRUD. |
| v0.6.5 | Prototype a background reminder or export job with a worker. | Queues, job state, asynchronous work | Request returns without waiting for the job; status is observable. |
| v0.6.6 | Add bounded retries and idempotency to the chosen job. | Backoff, duplicates, failure handling, idempotency | Duplicate delivery cannot repeat a protected side effect. |
| v0.7.0 | Review measured trade-offs; retain only justified advanced components. | Load measurement, complexity, architecture decisions | Benchmarks documented; optional components can be disabled. |

## Phase 10: Deployment

**Goal:** Deploy repeatably and safely. Hosting provider and costs are not selected yet; use a local production-like environment if free remote hosting is unavailable.

| Version | Assignment / why it matters | Topics | Acceptance test |
|---|---|---|---|
| v0.7.1 | Document Linux commands, environment variables, ports and process startup. | Shell, permissions, networking, process lifecycle | Clean Linux environment can start the service. |
| v0.7.2 | Build a minimal Docker image running as a non-root user. | Dockerfile, layers, image security, dependency pinning | Container starts and health endpoint succeeds. |
| v0.7.3 | Add local Compose configuration for API and PostgreSQL; optional worker/cache only if used. | Containers, volumes, service networking, readiness | Restart preserves DB records; configuration uses no committed secrets. |
| v0.7.4 | Automate lint/test/build in GitHub Actions or an equivalent CI service. | CI, pipelines, Git, build reproducibility | A failing test blocks the pipeline; passing changes build. |
| v0.7.5 | Establish a staging deployment with HTTPS, secrets and migrations. | Cloud configuration, TLS, environment separation | Staging health and smoke tests pass; no real personal data used. |
| v0.7.6 | Document deployment, rollback and safe release procedure. | CD, release gates, migrations, operational runbooks | Rollback rehearsal restores a compatible working release. |
| v0.8.0 | Release the deployment package and verify a production-like environment. | Deployment verification, infrastructure documentation | Fresh deployment and end-to-end smoke test succeed. |

## Phase 11: Production engineering

**Goal:** Learn to operate the application, diagnose failures and prove it can recover.

| Version | Assignment / why it matters | Topics | Acceptance test |
|---|---|---|---|
| v0.8.1 | Introduce structured logs and request correlation IDs. | Logging levels, request tracing, redaction | Errors can be correlated; passwords/tokens are never logged. |
| v0.8.2 | Add readiness checks and basic latency/error/request metrics. | Health vs readiness, observability, percentiles | DB outage fails readiness; request metrics reflect test traffic. |
| v0.8.3 | Run a reproducible load test on a non-production environment. | Throughput, p95 latency, bottlenecks, capacity | Workload, environment and measurements recorded without invented targets. |
| v0.8.4 | Fix one measured performance bottleneck and compare results. | Profiling, indexing, connection pools, optimization | Before/after results and trade-offs documented. |
| v0.8.5 | Create a DB backup and restore it into a separate environment. | Backups, recovery, RPO/RTO, disaster recovery | Restore succeeds and record counts/data checks reconcile. |
| v0.8.6 | Rehearse dependency failure and alert/runbook response. | Timeouts, graceful degradation, incident management | Chosen failure is detected; recovery procedure works. |
| v0.9.0 | Review security, reliability and operations; define realistic service objectives. | SLOs, reliability review, risk assessment | Critical failures addressed; remaining risks and targets recorded. |

## Phase 12: Portfolio release

**Goal:** Demonstrate an application you can build, operate and explain—not just a list of technologies.

| Version | Assignment / why it matters | Topics | Acceptance test |
|---|---|---|---|
| v0.9.1 | Build a simple web client or polished CLI/API demonstration as appropriate. | Client-server integration, HTTP, UX, safe token handling | Demo can add, view, filter and update applications for the authenticated user. |
| v0.9.2 | Document data model, API contract and architecture decisions. | ER diagrams, ADRs, system design, technical writing | Another developer can explain and run the system from documentation. |
| v0.9.3 | Perform final dependency/security review and clean sample data. | Vulnerability review, least privilege, privacy | Critical known issues addressed; no sensitive data in public repo. |
| v0.9.4 | Write measured project case studies and interview questions. | Trade-offs, complexity, debugging, STAR-style project explanation | Each claim links to code, tests or actual measurements. |
| v1.0.0 | Tag the first portfolio-ready release after the release checklist passes. | Release management, demonstration, maintenance | Reproducible setup, core workflows, security and recovery checks all evidenced. |

### Proposed production release criteria

- [ ] Core application tracking workflows pass automated and end-to-end tests.
- [ ] Users cannot access one another's records.
- [ ] Passwords, tokens and credentials are handled securely.
- [ ] Database changes use reviewed, repeatable migrations.
- [ ] Deployment and recovery are documented and rehearsed.
- [ ] Logs, health checks and baseline metrics exist.
- [ ] Load and recovery results are measured, not estimated as accomplishments.
- [ ] README, API documentation and architecture match the implementation.

## Target architecture

![Planned production backend architecture](docs/images/target-architecture.png)

This is a destination, not the starting architecture. Today the system is only `main.py` and an in-memory collection. PostgreSQL, FastAPI, an ORM, a worker and cache enter the project at their respective teaching checkpoints.

**Design decisions (proposed):**

| Decision | Rationale |
|---|---|
| CLI before HTTP | Learn business logic and state without framework overhead. |
| JSON before SQL | Understand persistence and file failure modes. |
| SQL before ORM | Understand the queries and transactions that the ORM abstracts. |
| Modular monolith before distributed services | Keep deployment and debugging simple. |
| Measure before adding caching or workers | Avoid complexity without a demonstrated benefit. |
| Local development before hosting | Reduce expense and accidental exposure of sensitive information. |

Libraries, exact dependency versions, deployment provider, final data schema and authentication strategy will be chosen or verified against official documentation when their missions arrive. This is a plan, not a tested compatibility matrix.

## Learning record and release checklist

Use this section after every mission. Update the tracker above only after your review and tests.

| Version | Code review | Runtime tests | Checkpoint answers | Evidence |
|---|---|---|---|---|
| v0.0.1 | Core passed | Not submitted | Not submitted | Code in mentoring conversation |
| v0.0.2 | Core passed | Not submitted | Not submitted | Code in mentoring conversation |
| v0.0.3 | Core passed; presentation fixes pending | Not submitted | Not submitted | Code in mentoring conversation |
| v0.0.4 | Awaiting implementation | Pending | Pending | Add after submission |

<details>
<summary>Copy this template into your learning log after each mission</summary>

```markdown
### vX.Y.Z — Mission title

- Problem:
- What I changed:
- Concepts I used:
- New concepts I learned:
- Test cases and actual results:
- Bug I encountered and how I fixed it:
- Time/space complexity (where applicable):
- Checkpoint answers:
- Mentor feedback:
- Follow-up fixes:
- Commit or tag (once Git is introduced):
```

</details>

### Keep a history of your work

Continue editing the same project, rather than starting a new folder for every version. When you are comfortable using Git, commit working changes with a descriptive message and optionally tag the verified learning checkpoint. Do not label a planned version as completed or commit sensitive application data. No repository URL or license has been selected for PlaceTrack yet.

**Next action:** finish Mission 004, submit your code and test output, and update this README after the review.
