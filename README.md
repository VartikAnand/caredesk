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

### 1. Open the project

If you already have the files, open a terminal in the directory containing
`manage.py`. Otherwise, clone the repository after the source has been pushed:

```bash
git clone https://github.com/VartikAnand/hms.git
cd hms
```

### 2. Create a Python environment

On Windows, use Python 3.12:

```bash
py -3.12 -m venv .venv
```

The commands below use **Git Bash on Windows**, with forward slashes. Activation
is optional because each command selects the environment's Python directly.

### 3. Install the runtime

The current application directly requires Django and Python's standard library:

```bash
./.venv/Scripts/python.exe -m pip install Django==4.2
```

`requirements.txt` contains a broader recorded environment, including notebook
and data tooling. If you need those additional packages, install it with
`./.venv/Scripts/python.exe -m pip install -r requirements.txt`. The minimal
runtime above is the setup used for the local application checks.

### 4. Prepare the database and administrator

```bash
./.venv/Scripts/python.exe manage.py check
./.venv/Scripts/python.exe manage.py migrate
./.venv/Scripts/python.exe manage.py createsuperuser
```

Migrations create `db.sqlite3` automatically. Choose your own administrator
username and password; there are no default credentials or bundled patient records.
Keep the existing migrations when setting up the application.

### 5. Start the application

```bash
./.venv/Scripts/python.exe manage.py runserver 8080
```

Open [CareDesk](http://127.0.0.1:8080/) and sign in with your administrator account.
[Django admin](http://127.0.0.1:8080/admin/) is available with the same superuser
credentials. Keep the terminal open and press `Ctrl+C` to stop the server.

**PowerShell:** use `.\.venv\Scripts\python.exe` in place of
`./.venv/Scripts/python.exe`.

**macOS / Linux:** create the environment with `python3.12 -m venv .venv`, then
use `.venv/bin/python` in place of the Windows interpreter path.

For installation details and troubleshooting, see the
[step-by-step setup guide](docs/project-setup/LOCAL_SETUP.md).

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

## Acknowledgements

The application builds on the original Group 5 hospital management project by
Ian Abesia, Ave Cyril G. Antolijao, Snyd T. Jabines, Vince Clark B. Lanticse, and
Allen N. Lariosa. Original module contributions covered accounts, departments,
consultations, admissions, patients, inventory, and billing.
