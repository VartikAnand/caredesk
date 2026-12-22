# CareDesk
## Hospital Management System — Project Report

| Document detail | Value |
| --- | --- |
| Application | CareDesk |
| Report date | 22 December 2026 |
| Report version | 1.0 |
| Repository | `https://github.com/VartikAnand/caredesk.git` |
| Architecture | Django server-rendered web application |
| Local database | SQLite |
| Implementation status | Functional development prototype with known gaps |

This report describes the current source code and locally verified behavior.
Proposed improvements are identified separately from implemented functionality.
It does not claim production readiness, clinical certification, or complete
workflow test coverage.

## Contents

1. Abstract
2. Introduction and problem statement
3. Objectives and project scope
4. Users and access model
5. Technology stack and requirements
6. System architecture
7. Source code organization
8. Frontend design and implementation
9. Backend design and implementation
10. Database design
11. Module specifications
12. End-to-end workflows
13. Business rules and calculations
14. Local installation and operation
15. Testing and verification
16. Current limitations
17. Future development
18. Conclusion
19. Source reference index

## 1. Abstract

CareDesk is a browser-based hospital management application that brings patient
registration, staff records, consultations, prescriptions, admissions, billing,
and inventory into a shared workspace. It uses Django models to represent
hospital records, Django forms and views to process user input, and HTML
templates with CSS and JavaScript to present the interface.

The current implementation uses SQLite for local persistence and Django's
built-in authentication for account access. Its dashboard displays live counts
of patients, active admissions, pending consultations, and outstanding bills.
The project demonstrates the integration of several administrative workflows
while retaining identified areas for improvement in authorization, stock
consistency, transaction handling, and automated testing.

## 2. Introduction and problem statement

Hospital administration involves related records that must remain consistent.
A patient may have several consultations, prescriptions, admissions, and bills.
Rooms belong to departments, staff members have departmental assignments, and
prescribed medicines affect available inventory.

When these activities are represented in disconnected records, operators must
repeat information and reconcile updates manually. CareDesk addresses this
design problem by connecting records through a relational data model and
providing a common interface for routine data entry and review.

This problem statement explains the project's motivation. No field study,
measured efficiency improvement, or hospital deployment is asserted by this
report.

## 3. Objectives and project scope

### 3.1 Objectives

- Maintain patient information in a central register.
- Manage doctor and nurse accounts and their department assignments.
- Record consultations, medical records, prescriptions, and medicine items.
- Track patient admissions, room allocation, and discharge information.
- Calculate supported admission and prescription charges and record bill status.
- Maintain medicine and supply inventory with stock and expiry indicators.
- Present key record counts and navigation in one dashboard.
- Make local installation possible without a separate database server.

### 3.2 Implemented scope

The application includes seven Django apps: accounts, departments, patients,
consultations, admissions, billing, and inventory. Most record types have list,
create, update, and delete screens. Billing also has a detail screen. Django
admin provides a separate administrative interface.

### 3.3 Scope boundaries

The current code does not implement a patient self-service portal, online
payments, insurance claim processing, laboratory results, imaging integration,
telemedicine, or automated external notifications. An admission supply usage
model exists, but its complete application workflow is unfinished. These
features should not be presented as delivered functionality.

## 4. Users and access model

The project uses Django's built-in `User` model alongside profile models.

| Account category | Representation | Current behavior |
| --- | --- | --- |
| Superuser | `User.is_superuser` | Recognized as an administrator by the application; can access Django admin. |
| Staff account | `User.is_staff` | Recognized as an administrator by the application's `user_is_admin` helper; Django admin operations depend on Django permissions. |
| Application administrator | `UserProfile.role = Admin` | Recognized by application administrator checks; does not automatically receive Django admin access. |
| Doctor | `DoctorProfile` and usually `UserProfile.role = Doctor` | Has a departmental profile and access to login-protected screens. |
| Nurse | `NurseProfile` and usually `UserProfile.role = Nurse` | Has a departmental profile and shift information. |

Doctor and nurse management and inventory screens use `admin_required`.
Many other modules use `login_required` without separate role or patient-level
restrictions. The dashboard hides administrator-only staff and inventory links
from ordinary users, but that presentation rule is not a substitute for backend
authorization.

There is no public registration flow. The initial administrator is created with
`createsuperuser`; doctor and nurse accounts can then be created through the
staff management screens.

## 5. Technology stack and requirements

| Layer | Current technology | Purpose |
| --- | --- | --- |
| Runtime | Python 3.12 used for local verification | Executes Django and application logic. |
| Web framework | Django 4.2 | URL routing, authentication, forms, ORM, templates, and admin. |
| Database | SQLite | Stores local application data in `db.sqlite3`. |
| Presentation | HTML and Django templates | Renders pages on the server. |
| Styling | CSS, including `static/css/workspace.css` | Shared layout, forms, cards, and responsive behavior. |
| Browser behavior | Vanilla JavaScript | Password visibility, form previews, date handling, and charge updates. |
| Branding assets | SVG and a shared template include | Supplies the app mark and favicon. |
| Version control | Git | Tracks source changes and connects to the configured GitHub remote. |

The application is not a React or Vue single-page application. Although the
root requirements file contains additional tools and libraries, the inspected
runtime code directly depends on Django and Python's standard library.
The minimal Django installation was verified; the full recorded dependency
list was not installed as part of that verification.

For local use, a computer needs Python 3.12, a terminal, a browser, and disk
space for the virtual environment and database. Git is needed when obtaining
or synchronizing source through GitHub. No hardware performance benchmark or
minimum RAM guarantee has been established.

## 6. System architecture

CareDesk follows Django's model-template-view organization. A request reaches a
URL pattern, which selects a view. The view checks access, loads data through
the ORM, validates submitted forms where applicable, and renders a template
or returns a redirect.

```mermaid
flowchart LR
    Browser[Browser: HTML, CSS, JavaScript] --> Routes[Django URL routing]
    Routes --> Access[Authentication and access decorators]
    Access --> Views[Application views]
    Views --> Forms[Django forms and validation]
    Forms --> Models[Django models and ORM]
    Views --> Models
    Models --> Database[(SQLite)]
    Views --> Templates[Django templates]
    Brand[Branding configuration and context processor] --> Templates
    Templates --> Browser
```

Ordinary form submissions use HTTP POST and CSRF tokens. Successful writes
typically redirect to a record list, which avoids a normal browser refresh
resubmitting the same form. The application does not expose a separately
implemented REST API for its main workflows.

## 7. Source code organization

```text
HospitalManagement/
|-- accounts/             Authentication, staff profiles, dashboard, tests
|-- departments/          Departments and rooms
|-- patients/             Patient registration and age calculation
|-- consultations/        Consultations, prescriptions, medical records
|-- admissions/           Admissions and supply usage model
|-- billing/              Bill models, calculations, forms, views
|   `-- templates/        Additional billing templates
|-- inventory/            Medicines and supplies
|-- hospital_project/
|   |-- settings.py       Framework and SQLite configuration
|   |-- urls.py           Root URL routes
|   |-- branding.py       Shared application identity
|   `-- context_processors.py
|-- templates/            Primary application templates
|   `-- includes/brand.html
|-- static/
|   |-- css/workspace.css
|   `-- images/           CareDesk wordmarks, marks, and app icon
|-- docs/
|   |-- project-setup/    Local installation guide
|   `-- project-report/   This report
|-- manage.py             Django command entry point
|-- requirements.txt      Recorded package dependencies
`-- db.sqlite3            Local database, ignored by Git
```

Each main app contains model, form, view, URL, admin, and migration files.
The main templates directory is searched before app-specific template
directories. Duplicate billing template names therefore require care when
deciding which template a change affects. Legacy nested inventory files and
archived template material are not separate installed applications.

## 8. Frontend design and implementation

### 8.1 Shared layout

`templates/base.html` defines the page shell, brand navigation, signed-in user
display, messages, main content area, and footer. Child templates fill content
and title blocks. Shared CSS provides white surfaces, a light neutral page
background, teal actions, rounded inputs, tables, and status badges.

Forms using `.form-card` are centered horizontally with a maximum width and
responsive sizing. Staff fields use two columns on larger screens and one
column on smaller screens. Some older templates contain inline CSS, so styling
is not yet fully consolidated.

### 8.2 Dashboard

The dashboard replaces the earlier photographic background with a readable
workspace layout. It contains a welcome area, patient registration shortcuts,
record-count cards, and module navigation.

| Dashboard metric | Source |
| --- | --- |
| Total patients | Count of all `Patient` records. |
| Active admissions | Admissions whose status is `Active`. |
| Pending consultations | Consultations whose status is `Pending`. |
| Outstanding bills | Bills marked `Unpaid` or `Partially Paid`. |

Counts are calculated when the page is requested. They are not automatically
streamed or refreshed in the background, and the consultation count is not
limited to the current day.

### 8.3 Staff forms and empty states

Doctor and nurse forms display required and optional field indicators. When
there are no departments, the form shows a setup explanation, provides an
Add Department link, and disables account saving. A department must be created
before returning to create the staff account. Usernames are checked for
uniqueness; an existing administrator username cannot also be used for a new
doctor account.

### 8.4 Browser interactions

JavaScript supports password visibility on login, patient-age previews,
prescription price previews, admission discharge-field visibility, and billing
charge previews. Server-side validation remains necessary because browser
values and previews can be changed by the client.

### 8.5 Branding and accessibility support

`hospital_project/branding.py` is the runtime source for the app name,
description, copyright notice, and logo path. A context processor supplies
these values to templates. `templates/includes/brand.html` renders the logo
and name for the navigation and login screen using the supplied wordmark.
The separate square app-icon SVG serves as the browser icon. Light and dark
logo variants are configured centrally. The footer year uses Django's current-date template tag.

The interface includes labeled fields, visible keyboard focus, text-based
empty-state guidance, and reduced-motion CSS support. No formal accessibility
audit or browser compatibility certification has been completed.

## 9. Backend design and implementation

### 9.1 Views and forms

Views are predominantly function-based. They use `get_object_or_404` for record
lookup, `ModelForm` classes for submitted data, and `render` or `redirect` for
responses. Selected relationship-heavy lists use `select_related` to load
associated records efficiently.

Forms define editable fields, date input formats, dropdown options, and custom
checks. Some business rules are also implemented in model `clean` or `save`
methods. Not every model automatically calls `full_clean`, so validation
coverage differs between form-driven writes and direct model writes.

### 9.2 Authentication and sessions

Login uses Django `authenticate` and `login`. Logout ends the current session.
Profile editing updates names, email, and optionally a password, preserving
the current session after a password change. Account passwords are set through
Django's password-handling methods rather than stored as plain text.

Session settings specify a 1,800-second cookie age, saving on each request,
and expiration when the browser closes. The configured application timezone
is currently `Asia/Manila`; a deployment for another location should review
that choice and the form date conversions.

### 9.3 Persistence and migrations

The ORM stores records in `BASE_DIR / 'db.sqlite3'`. Schema changes are tracked
with migrations. The migration `patients.0002_alter_patient_age` aligns the
age-field default with the current model. SQLite setup does not transfer
records or user accounts from the previous MySQL database.

## 10. Database design

### 10.1 Entity catalogue

This is a summary data dictionary; model and migration files remain the exact
schema reference. Django also creates authentication, permission, session,
content type, admin log, and migration bookkeeping tables.

| Entity | Principal fields and relationships |
| --- | --- |
| User | Username, names, email, password representation, active/staff/superuser flags. |
| UserProfile | One-to-one user, role, optional creating administrator. |
| AdminProfile | One-to-one user, access level, tracked last login. |
| DoctorProfile | One-to-one user, department, specialization, unique license number, contact, daily rate. |
| NurseProfile | One-to-one user, department, shift schedule, contact. |
| Department | Department name and status. |
| Room | Department, unique room number, type, occupancy status, daily rate. |
| Patient | Name, birth date, stored age, status. |
| Consultation | Patient, doctor, optional prescription, date, time, status, remarks. |
| MedicalRecord | Patient, doctor, diagnosis, notes, record date. |
| Prescription | Patient, doctor, date, total item count, remarks. |
| PrescriptionItem | Prescription, medicine, quantity, stored line price. |
| Admission | Patient, room, attending doctor, admission/discharge times, status, remarks. |
| AdmissionSupplyUsage | Admission, supply, quantity used, unit cost, line total, used date. |
| Billing | Patient, optional admission/consultation/prescription, subtotal, discount percentage, total, payment status, date. |
| InventoryMedicine | Name, category, quantity, unit, expiry date, unit price. |
| Supplies | Name, category, quantity, unit, expiry date, unit price. |

### 10.2 Main relationships

The diagram summarizes the main relationships and omits several administrative
profile links for readability. Optionality shown here follows the model fields;
individual forms may impose additional input requirements.

```mermaid
erDiagram
    USER ||--o| USER_PROFILE : has
    USER ||--o| ADMIN_PROFILE : has
    USER ||--o| DOCTOR : has
    USER ||--o| NURSE : has
    DEPARTMENT ||--o{ DOCTOR : groups
    DEPARTMENT ||--o{ NURSE : groups
    DEPARTMENT ||--o{ ROOM : contains
    PATIENT ||--o{ CONSULTATION : attends
    DOCTOR ||--o{ CONSULTATION : conducts
    PATIENT ||--o{ MEDICAL_RECORD : has
    DOCTOR ||--o{ MEDICAL_RECORD : writes
    PATIENT ||--o{ PRESCRIPTION : receives
    DOCTOR ||--o{ PRESCRIPTION : issues
    PRESCRIPTION o|--o{ CONSULTATION : linked_to
    PRESCRIPTION ||--o{ PRESCRIPTION_ITEM : contains
    MEDICINE ||--o{ PRESCRIPTION_ITEM : selected_for
    PATIENT ||--o{ ADMISSION : has
    ROOM o|--o{ ADMISSION : assigned_to
    DOCTOR o|--o{ ADMISSION : attends
    ADMISSION ||--o{ SUPPLY_USAGE : has
    SUPPLY ||--o{ SUPPLY_USAGE : referenced_by
    PATIENT ||--o{ BILLING : receives
    ADMISSION o|--o{ BILLING : linked_to
    CONSULTATION o|--o{ BILLING : linked_to
    PRESCRIPTION o|--o{ BILLING : linked_to
```

### 10.3 Integrity considerations

Foreign keys connect related records. Staff department links use `PROTECT`,
while several patient and clinical relationships use `CASCADE`. Optional bill
links and admission room/doctor links use `SET_NULL`. These deletion policies
must be reviewed before applying the project to real record-retention needs.
An admission-to-bill relationship is not a database-level one-to-one constraint.

## 11. Module specifications

| Module | Main screens | Backend responsibility |
| --- | --- | --- |
| Accounts | Login, profile editing, doctor and nurse directories and forms | Authentication, administrator checks, user/profile creation, dashboard counts. |
| Departments | Department and room lists and forms | Department organization, room metadata and daily rates. |
| Patients | Patient list and forms | Registration, birth date, age calculation, status. |
| Consultations | Consultation, prescription, item, and medical-record lists and forms | Links patient care records to doctors and medicines. |
| Admissions | Admission list, create/edit forms, deletion confirmation | Date/status validation, occupancy updates, automatic bill creation through application views. |
| Billing | Summary, list, detail, create/edit forms | Supported charge calculation, discounts, payment status, paid/discharge flow. |
| Inventory | Summary, medicine and supply lists and forms | Stock entry, category/name filters, stock and expiry indicators. |

Main entry routes are:

| Area | Route |
| --- | --- |
| Dashboard | `/` |
| Login / profile | `/login/`, `/edit-profile/` |
| Django admin | `/admin/` |
| Staff | `/accounts/doctors/`, `/accounts/nurses/` |
| Departments / rooms | `/departments/`, `/departments/rooms/` |
| Patients | `/patients/` |
| Consultations | `/consultations/` |
| Prescriptions / items | `/consultations/prescriptions/`, `/consultations/prescription-items/` |
| Medical records | `/consultations/records/` |
| Admissions | `/admissions/` |
| Billing summary / list | `/billing/`, `/billing/list/` |
| Inventory | `/inventory/` |
| Medicines / supplies | `/inventory/medicines/`, `/inventory/supplies/` |

## 12. End-to-end workflows

### 12.1 Initial administration

1. Create the local database with migrations.
2. Create a superuser and sign in.
3. Add departments and rooms.
4. Create doctor and nurse accounts with unique usernames.
5. Enter medicine and supply inventory.
6. Register patients and begin recording activity.

### 12.2 Consultation and prescription

1. Register or select a patient and select a doctor.
2. Create a prescription when medicines are needed.
3. Add prescription items with medicine and quantity.
4. Link the prescription to a consultation as appropriate.
5. Record diagnosis and notes through a medical record.
6. Create a bill with the relevant patient and supported related records.

Prescribing through the item form currently deducts inventory directly. A
separate prescribing-versus-dispensing lifecycle is not implemented.

### 12.3 Admission, payment, and discharge

```mermaid
flowchart TD
    A[Select patient, room, and doctor] --> B[Validate active admission and room use]
    B --> C[Save admission]
    C --> D[Update room occupancy]
    C --> E[Application view creates bill if needed]
    E --> F[Review bill and supported charges]
    F --> G[Enter discharge time and mark bill paid]
    G --> H[Billing form saves discharged admission and bill]
    H --> I[Room occupancy recalculated]
```

Admission editing rejects discharge if related unpaid or partially paid bills
exist. The billing form can record a discharge timestamp when marking an active
admission's bill paid. These related writes are not wrapped in a single
application transaction, and the billing route does not establish that every
other bill for the admission has been paid.

## 13. Business rules and calculations

| Rule | Current implementation |
| --- | --- |
| Patient age | Calculated from birth date when the patient is saved; stored age is not updated daily without another save. |
| Active room allocation | Validation rejects another active admission in the same room. |
| Active patient admission | Validation rejects a second active admission for the same patient. |
| Admission dates | Discharge must be later than admission; discharged records need a discharge timestamp. |
| Room occupancy | Admission saves recalculate occupancy for the previous and current rooms. |
| Stock quantities and prices | Inventory forms/models check nonnegative values; prescription quantity must be positive. |
| Low stock | Quantity from 1 through 9; quantity 0 or below is out of stock. |
| Expiry display | Past dates are expired; dates within 30 days are expiring soon. |
| Discount | Percentage constrained to the range 0–100 in bill validation. |
| Related bill records | Selected admission, consultation, and prescription are checked against the selected patient. |

The billing model uses these supported calculations:

```text
Doctor charge       = billable stay days × doctor daily rate
Room charge         = billable stay days × room daily rate
Prescription charge = sum of stored prescription item line prices
Subtotal            = doctor charge + room charge + prescription charge
Discount amount     = subtotal × discount percentage / 100
Total               = max(subtotal − discount amount, 0)
```

Stay duration is rounded upward for remaining seconds, with a minimum of one
day when an applicable end time exists. An active admission uses the current
time unless it has a discharge timestamp. For example, a two-day stay with
doctor rate 500, room rate 1,000, medicine line total 300, and discount 10%
produces a subtotal of 3,300 and a total of 2,970. These are illustrative
numeric units; the example does not establish a configured currency or tax rule.

The field named `PrescriptionItem.unit_price` stores a line total when saved
through its form: inventory unit price multiplied by quantity. Billing sums
that stored value and must not multiply it by quantity a second time.
Consultations can be linked to bills, but a separate consultation fee is not
included in the current subtotal calculation. Admission supply costs are also
not included.

## 14. Local installation and operation

The full guide is [Local setup](../project-setup/LOCAL_SETUP.md). For Windows
Git Bash, run these commands from the project folder:

```bash
py -3.12 -m venv .venv
./.venv/Scripts/python.exe -m pip install Django==4.2
./.venv/Scripts/python.exe manage.py check
./.venv/Scripts/python.exe manage.py migrate
./.venv/Scripts/python.exe manage.py createsuperuser
./.venv/Scripts/python.exe manage.py runserver 8080
```

Create the environment and administrator only when needed. In PowerShell,
replace `./.venv/Scripts/python.exe` with `.\.venv\Scripts\python.exe`.
Open `http://127.0.0.1:8080/`, sign in, and keep the server terminal open.
Use `Ctrl+C` to stop it.

The local database and virtual environment are excluded from Git. A Git push
does not back up patient records or local users. Stop database writers before
copying `db.sqlite3` for a simple local backup. The development server and
current settings are intended for development, not a completed hosting setup.

## 15. Testing and verification

### 15.1 Automated tests

Four tests in `accounts/tests.py` currently cover:

| Test | Behavior checked |
| --- | --- |
| Dashboard counts | A stored patient appears in the dashboard count; the initial active admission count is zero. |
| Missing departments | Both staff forms explain the prerequisite and disable an empty department selector. |
| Available departments | Both staff forms offer a newly created department and remove the setup warning. |
| Dashboard access/navigation | Ordinary users do not see staff/inventory links; anonymous dashboard requests redirect to login. |

These tests passed during the recent interface and branding changes. Other
main-app test files remain largely scaffold placeholders. The four tests do
not cover all access decisions, calculations, write operations, or concurrent
updates.

### 15.2 Additional local verification

- Existing migrations applied successfully to the local SQLite database.
- Migration checking reported no pending model changes after the age migration.
- Django's system check reported no issues.
- The login page returned HTTP 200.
- Anonymous patient-list access redirected to login.
- Shared branding appeared in titles, navigation, login, and footer.
- Changing branding values during a local check changed the rendered identity.
- The shared SVG parsed successfully and the static asset could be found.

No load test, production deployment test, external integration test, or complete
browser-based visual regression suite has been performed.

### 15.3 Suggested acceptance checks

The following are proposed manual checks, not a claim of completed testing:

| Scenario | Expected result |
| --- | --- |
| Create doctor without departments | Setup prompt explains the dependency and blocks saving. |
| Reuse an existing username | Server-side username validation rejects the duplicate. |
| Create a second active admission for one room | Admission validation rejects the allocation. |
| Select another patient's admission for a bill | Billing validation rejects the mismatch. |
| Prescribe more than available stock | Form validation reports insufficient stock. |
| Apply discount above 100% | Bill validation rejects the percentage. |
| Open forms on a narrow viewport | Form cards fit the viewport and staff fields stack. |

## 16. Current limitations

1. **Authorization is incomplete.** Several clinical and administrative modules
   require authentication without detailed role or record-level restrictions.
2. **Inventory consistency needs work.** Editing an item with the same medicine
   can overwrite its restored stock using a separate in-memory medicine
   instance. Related stock and item writes lack transaction and locking support.
3. **Supply usage is unfinished.** Its model and form exist, but application
   views/routes and stock/billing integration are incomplete.
4. **Related updates are not atomic.** Admission/billing and prescription/stock
   operations can partially persist if a later write fails.
5. **Occupancy validation is not a concurrency guarantee.** Checks occur before
   saving, and deletion paths do not provide equivalent occupancy recalculation.
6. **Billing has limited accounting scope.** Payment status is recorded manually;
   there is no payment ledger, online settlement, or comprehensive fee catalogue.
7. **Historical charges are not fully isolated.** Admission calculations use
   related rates and timestamps; saving bills later may change calculated totals.
8. **Testing is limited.** Four targeted tests and smoke checks do not establish
   correctness across every module or under simultaneous use.
9. **Configuration is for development.** Debug mode is enabled, the secret key is
   in source, and a production hosting configuration has not been completed.
10. **Presentation still has duplication.** Inline styles and overlapping
    templates remain alongside the shared stylesheet.

These limitations should be considered when demonstrating or evaluating the
system. They are not reported as completed fixes.

## 17. Future development

| Priority | Improvement | Intended outcome |
| --- | --- | --- |
| High | Explicit role and record-level authorization | Restrict each workflow to the correct staff and patient scope. |
| High | Correct stock editing and add atomic updates | Keep medicine counts consistent across create, edit, delete, and concurrent actions. |
| High | Expand workflow tests | Cover admissions, discharges, billing, inventory, and denial cases. |
| High | Separate environment-specific configuration | Prepare secure deployment settings without changing application logic. |
| Medium | Complete admission supply usage | Connect supply consumption to stock and appropriate billing rules. |
| Medium | Improve billing records | Support payment entries, fee categories, and stable historical charge snapshots. |
| Medium | Consolidate templates and styles | Reduce duplicate files and inconsistent form behavior. |
| Medium | Review timezone and date handling | Match displayed and stored dates to the operating location. |
| Later | Reporting, exports, and broader integrations | Add features after requirements and data-handling responsibilities are defined. |

## 18. Conclusion

CareDesk demonstrates an integrated administrative application built around a
shared patient and staff data model. Its server-rendered interface, SQLite
configuration, live dashboard counts, staff setup guidance, and centralized
branding support straightforward local demonstration and continued development.

The implemented modules provide a substantial foundation. The identified gaps
in permissions, stock updates, accounting behavior, and test coverage define
the work needed before considering broader operational use.

## 19. Source reference index

All paths below are relative to the repository root.

| Topic | Primary files |
| --- | --- |
| Runtime and database configuration | `hospital_project/settings.py` |
| Root routing | `hospital_project/urls.py` |
| Shared identity | `hospital_project/branding.py`, `hospital_project/context_processors.py` |
| Navigation, layout, and footer | `templates/base.html` |
| Brand rendering and asset | `templates/includes/brand.html`, `static/images/caredesk-v2-lockup-for-light-bg.svg`, `static/images/caredesk-v2-app-icon.svg` |
| Shared visual styles | `static/css/workspace.css` |
| Dashboard | `accounts/views.py`, `templates/index.html` |
| Staff accounts and validation | `accounts/models.py`, `accounts/forms.py`, `accounts/views.py` |
| Departments and rooms | `departments/models.py`, `departments/forms.py`, `departments/views.py` |
| Patient age behavior | `patients/models.py`, `patients/migrations/0002_alter_patient_age.py` |
| Clinical records and stock deduction | `consultations/models.py`, `consultations/forms.py`, `consultations/views.py` |
| Admission validation and room updates | `admissions/models.py`, `admissions/forms.py`, `admissions/views.py` |
| Charge calculation and discharge form | `billing/models.py`, `billing/forms.py`, `billing/views.py` |
| Inventory filtering and indicators | `inventory/models.py`, `inventory/forms.py`, `inventory/views.py` |
| Automated workspace tests | `accounts/tests.py` |
| Detailed local instructions | `docs/project-setup/LOCAL_SETUP.md` |
