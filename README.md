<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="static/images/caredesk-v2-lockup-for-dark-bg.svg">
    <img src="static/images/caredesk-v2-lockup-for-light-bg.svg" alt="CareDesk" width="320">
  </picture>
</p>

<p align="center"><strong>A connected workspace for hospital operations.</strong></p>
<p align="center">Patients, people, consultations, inventory, and billing in one application.</p>

<p align="center">
  <a href="#getting-started">Getting started</a> &middot;
  <a href="#screenshots">Screenshots</a> &middot;
  <a href="docs/project-setup/LOCAL_SETUP.md">Setup guide</a> &middot;
  <a href="docs/project-report/CAREDESK_PROJECT_REPORT.md">Project report</a>
</p>

---

## Overview

CareDesk is a hospital management application built with Django and SQLite.
It connects patient registration, staff records, clinical consultations,
prescriptions, room allocation, billing, and inventory through a shared
server-rendered interface.

The project runs locally without a separate database server. It is a development
prototype with working modules; remaining workflow and permission gaps are
listed in the [project report](docs/project-report/CAREDESK_PROJECT_REPORT.md#16-current-limitations).

## Screenshots

### Dashboard overview

Patient totals, active admissions, pending consultations, and outstanding bills
are calculated from database records when the dashboard loads.

![CareDesk dashboard showing patient registration shortcuts and hospital activity counts](static/images/screenshots/dashboard-overview.png)

### Hospital workspace

Module cards provide access to staff, admissions, billing, consultations,
departments, inventory, and patient records. Administrator-only cards are hidden
from ordinary users.

![CareDesk workspace with navigation cards for hospital management modules](static/images/screenshots/dashboard-modules.png)

## Features

| Area | What you can do |
| --- | --- |
| Dashboard | Review live record counts and open common workflows. |
| Staff | Create and manage doctor and nurse accounts, departments, specialties, and shifts. |
| Patients | Register patients and maintain names, birth dates, and status. |
| Consultations | Record consultations, diagnoses, prescriptions, and medicine items. |
| Admissions | Assign rooms and doctors, track stays, and record discharge information. |
| Billing | Calculate supported room, doctor, and prescription charges; apply percentage discounts and track payment status. |
| Inventory | Maintain medicines and supplies, filter stock, and review low-stock and expiry indicators. |
| Administration | Use Django admin alongside application screens for record management. |

Staff management and inventory use administrator checks. Other modules currently
have broader authenticated access; detailed authorization is still being developed.

## Technology

| Component | Technology |
| --- | --- |
| Backend | Python, Django 4.2 |
| Frontend | Django templates, HTML, CSS, vanilla JavaScript |
| Database | SQLite |
| Authentication | Django users and sessions |
| Branding | Shared Python configuration and SVG assets |

Python 3.12 is the version used for local verification. No frontend build step,
Node.js installation, or MySQL service is needed for the current application.

## Getting started

### 1. Install the prerequisites

Install **Python 3.12** and **Git**. On Windows, include the Python launcher when
installing Python. On macOS and Linux, ensure `python3.12` is available. Linux
also needs the matching Python venv and pip support packages; their names depend
on the distribution. Reopen your terminal after installing prerequisites.

SQLite comes with Python. No Node.js or separate database server is required.

### 2. Open the project

If you already have the files, open a terminal in the directory containing
`manage.py`. Otherwise, clone the repository after the source has been pushed:

```bash
git clone https://github.com/VartikAnand/caredesk.git
cd caredesk
```

### 3. Run the commands for your system

Run these commands one at a time from the folder containing `manage.py`.
Each block installs the runtime, prepares the database, creates your administrator,
and starts the server. Environment activation is optional.

#### Windows — PowerShell

```powershell
py -3.12 --version
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install Django==4.2
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver 8080
```

#### Windows — Git Bash

Use forward slashes in Git Bash:

```bash
py -3.12 --version
py -3.12 -m venv .venv
./.venv/Scripts/python.exe -m pip install Django==4.2
./.venv/Scripts/python.exe manage.py check
./.venv/Scripts/python.exe manage.py migrate
./.venv/Scripts/python.exe manage.py createsuperuser
./.venv/Scripts/python.exe manage.py runserver 8080
```

#### macOS — Terminal

```bash
python3.12 --version
python3.12 -m venv .venv
.venv/bin/python -m pip install Django==4.2
.venv/bin/python manage.py check
.venv/bin/python manage.py migrate
.venv/bin/python manage.py createsuperuser
.venv/bin/python manage.py runserver 8080
```

#### Linux — Terminal

```bash
python3.12 --version
python3.12 -m venv .venv
.venv/bin/python -m pip install Django==4.2
.venv/bin/python manage.py check
.venv/bin/python manage.py migrate
.venv/bin/python manage.py createsuperuser
.venv/bin/python manage.py runserver 8080
```

When prompted by `createsuperuser`, choose a username and a strong password.
Email is optional. Password characters do not appear while typing; enter the
password twice. Skip account creation if you already have a local administrator.

The application requires Django and psycopg for PostgreSQL deployments; SQLite
uses Python's standard library for local development.
The root `requirements.txt` also records notebook and data tools. To install
that broader environment, use your platform's environment Python with
`-m pip install -r requirements.txt` instead of the minimal Django installation.
The minimal installation is the environment used for local verification.

### 4. Open CareDesk

Visit **[http://127.0.0.1:8080/](http://127.0.0.1:8080/)** and sign in using your
new administrator credentials. [Django admin](http://127.0.0.1:8080/admin/)
accepts the same superuser account.

Keep the terminal open while using the application. Press **Ctrl+C** to stop it.
Migrations create `db.sqlite3` automatically. There are no default credentials
or bundled patient records. Keep existing migration files during setup.

### 5. Start again later

Open the project folder and run the command matching your terminal:

| Terminal | Command |
| --- | --- |
| Windows PowerShell | `.\.venv\Scripts\python.exe manage.py runserver 8080` |
| Windows Git Bash | `./.venv/Scripts/python.exe manage.py runserver 8080` |
| macOS / Linux | `.venv/bin/python manage.py runserver 8080` |

You do not need to recreate the environment or administrator each time. After
schema updates, apply migrations using the same interpreter and `manage.py migrate`.

### Common setup problems

| Problem | Fix |
| --- | --- |
| Python command is missing | Install Python 3.12 and reopen the terminal. On Windows, check `py -0p`. |
| Git Bash cannot find the Python executable | Use the Git Bash paths above with forward slashes. |
| `No module named django` | Install Django using the same environment Python used to start the app. |
| `manage.py` cannot be found | Open the project directory containing `manage.py`. |
| Linux cannot create the environment | Install matching Python 3.12 venv/pip support for your distribution. |
| `no such table` | Run `manage.py migrate` with your environment's Python. |
| Port 8080 is busy | Use `manage.py runserver 8081` and open `http://127.0.0.1:8081/`. |
| Forgotten password | Use your environment's Python with `manage.py changepassword YOUR_USERNAME`. |

The Windows setup was locally verified. macOS and Linux commands use the same
Django workflow with their platform's environment path; they have not been run
on those operating systems in this workspace.

### Vercel deployment

The Django settings automatically allow the deployment and production domains
provided by Vercel through `VERCEL_URL` and `VERCEL_PROJECT_PRODUCTION_URL`.
For a custom domain or another host, set `ALLOWED_HOSTS` to a comma-separated
list of hostnames (without schemes or paths). Vercel defaults to `DEBUG=False`;
set `DJANGO_SECRET_KEY` to a private, generated key in the Vercel environment.
Local development keeps `DEBUG=True` unless overridden.
The production hostname `caredesk-hms.vercel.app` is allowed by default.

The login page's Admin, Doctor, and Nurse demo buttons appear automatically
when their dedicated username and password environment variables are configured;
no `DEMO_MODE` flag is needed to show them. Selecting a demo button fills the
credentials and submits the sign-in form automatically. Configure `DEMO_SUPERUSER_USERNAME`,
`DEMO_SUPERUSER_PASSWORD`, `DEMO_DOCTOR_USERNAME`, `DEMO_DOCTOR_PASSWORD`,
`DEMO_NURSE_USERNAME`, and `DEMO_NURSE_PASSWORD` for a synthetic-data-only
deployment. Set `DATABASE_URL` to a persistent PostgreSQL database URL in
Vercel; the application uses SQLite only for local development and refuses to
start on Vercel without `DATABASE_URL`. The Vercel build script automatically
applies migrations on Production deployments and seeds the synthetic demo
accounts and records when `DEMO_MODE=True`. Preview deployments skip both
operations. Configure `DATABASE_URL`, `DEMO_MODE`, and the six demo account
variables in Vercel's Production environment, then redeploy. The seed command
is idempotent and runs on every Production deployment; only use it with
synthetic data, never with an environment containing real patient data.

It refuses to reuse unrelated accounts. Configured demo credentials are
intentionally visible to visitors.
Super-admin dashboard records are not shown to other signed-in users and are
sent with no-cache headers. Patient sign-in is not available because the app
does not yet have patient accounts or a patient-scoped portal.

The Vercel database connection uses the pooled URL's SSL setting and disables
server-side cursors for compatibility with transaction-pooling connections.
Migrations and optional demo seeding run as part of Production builds, never
during Preview builds or web requests.

### Continuous integration

GitHub Actions runs Django system checks, migration checks, and tests for pull
requests targeting `main` and pushes to `main`. Vercel's Git integration handles
preview and production deployments separately. CI does not seed demo data or
write to production storage.

For more details, see the [local setup guide](docs/project-setup/LOCAL_SETUP.md).

## First-use workflow

1. Add departments and rooms.
2. Create doctor and nurse accounts with unique usernames.
3. Enter medicine and supply inventory.
4. Register patients.
5. Record consultations and prescriptions, or create an admission.
6. Review related bills and record payment/discharge details as appropriate.

A department must exist before adding staff. Admission creation through the
application also creates a bill; check existing bills before adding another.

## Project structure

```text
accounts/           Authentication, staff profiles, dashboard, tests
departments/        Departments and rooms
patients/           Patient registration
consultations/      Consultations, medical records, prescriptions
admissions/         Admissions and discharge rules
billing/            Charges, discounts, bills
inventory/          Medicines and supplies
hospital_project/   Settings, root routes, shared branding
templates/          Application pages and reusable includes
static/             Stylesheets, SVG branding, screenshots
docs/               Local setup guide and full project report
manage.py           Django command entry point
```

## Branding

See the [branding guide](docs/BRANDING.md) for settings and a reusable configuration example.

Update `hospital_project/branding.py` to configure the application name,
description, copyright text, logo variants, wordmarks, and favicon. A shared
context processor makes these values available across application templates.
The footer year updates automatically.

The header and login use the supplied light-background wordmark. The README
selects a light or dark wordmark based on the viewer's color scheme. Wordmark
artwork and this static README need updating separately if the product is renamed.

## Verification

Run the current workspace tests and migration check:

```bash
./.venv/Scripts/python.exe manage.py test accounts
./.venv/Scripts/python.exe manage.py makemigrations --check --dry-run
```

The four workspace tests cover dashboard counts, staff-form department states,
and dashboard access/navigation. Other modules need broader automated coverage;
these checks do not establish that every hospital workflow is correct.

## Documentation

- [Local setup guide](docs/project-setup/LOCAL_SETUP.md) ? installation, database setup, accounts, startup, backups, and troubleshooting.
- [Full project report](docs/project-report/CAREDESK_PROJECT_REPORT.md) ? objectives, frontend, backend, architecture, database relationships, workflows, testing, and limitations.

## Development status

CareDesk is intended for local development and demonstration. Priorities include
more detailed access control, consistent transactional stock updates, complete
admission supply usage, expanded billing behavior, and broader tests.

The SQLite database and virtual environment are ignored by Git. Back up local
data separately; publishing the source does not publish or back up the database.
