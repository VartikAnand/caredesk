# Run CareDesk locally: step-by-step guide

This guide uses Windows PowerShell and SQLite. Run the commands from the folder
containing `manage.py`. The existing workspace is `C:\Work\HospitalManagement`.

## 1. Check the prerequisites

Use Python 3.12 for the current Django 4.2 project. The local setup was checked
with this combination; the default Python on this machine is 3.14, so use
`py -3.12` when creating the environment.

```powershell
py -0p
py -3.12 --version
git --version
```

If Python 3.12 is missing, install it and reopen PowerShell before continuing.
Git is needed for cloning or syncing the repository. SQLite comes with Python;
you do not need MySQL, a database password, or a separate database service.

## 2. Open the project folder

For the existing local workspace:

```powershell
Set-Location C:\Work\HospitalManagement
Get-Item manage.py
```

For another computer, clone the repository **after the project has been pushed**:

```powershell
git clone https://github.com/VartikAnand/caredesk.git
Set-Location caredesk
Get-Item manage.py
```

If the repository is still empty, use the existing workspace or copy the project
files first. Cloning an empty repository will not download the application.

## 3. Create a virtual environment

Skip creation if this project already has a working `.venv` folder.

```powershell
py -3.12 -m venv .venv
```

The remaining commands use the environment's Python directly, so activating the
environment is optional. This also avoids PowerShell script execution issues.

Verify the selected interpreter:

```powershell
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe -m pip --version
```

## 4. Install the application dependencies

For the current application code, Django is the only directly imported external
runtime dependency. The minimal setup below was used for the local verification:

```powershell
.\.venv\Scripts\python.exe -m pip install Django==4.2
```

The root `requirements.txt` contains a much broader package list, including
notebook and data tools. If you need that full recorded environment, install it
instead with:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

The full package list was not installed during the SQLite verification.

## 5. Confirm the SQLite configuration

`hospital_project/settings.py` already contains:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

No configuration change is needed for local setup. Django creates the database
file in the project root when you run migrations. An existing database keeps
its records when you apply pending migrations.

## 6. Check the project and create the database tables

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py showmigrations
```

Expected results:

- `check` reports no issues.
- `migrate` applies migrations successfully, or reports none pending.
- Applied migrations have `[X]` beside them.

Use the committed migrations for setup. You do not need to generate new ones
for each app just to start the project.

The previous `Patient.age` migration mismatch has been resolved by
`patients.0002_alter_patient_age`. Running `migrate` applies this correction.
Do not delete existing migration files during setup.

## 7. Create an administrator login

```powershell
.\.venv\Scripts\python.exe manage.py createsuperuser
```

Enter a username, an email if desired, and a password when prompted. Password
characters do not appear while typing. Remember these credentials for both the
application login and Django admin. No default administrator password is supplied.

If you already created a superuser in this local database, use that account.

## 8. Start the server

```powershell
.\.venv\Scripts\python.exe manage.py runserver 8080
```

Keep this terminal open while using the application. Open:

| Page | Address |
| --- | --- |
| Application | http://127.0.0.1:8080/ |
| Login | http://127.0.0.1:8080/login/ |
| Django admin | http://127.0.0.1:8080/admin/ |

Sign in using the superuser from step 7. Stop the server with `Ctrl+C`.
The development server is intended for local development.

## 9. Add your first records

A fresh database has no hospital sample data. Use your superuser account to
create records through the application or Django admin in this order:

1. Departments and rooms.
2. Doctor and nurse accounts, selecting departments where required.
3. Patients.
4. Inventory medicines and supplies.
5. Consultations, prescriptions, and prescription items as needed.
6. Admissions and billing records as needed.

Creating an admission through the application also creates its bill. Check the
billing list before adding another bill manually. The application checks unpaid
admission bills before allowing discharge through the admission edit form.

## 10. Start again on another day

You do not need to recreate the environment, database, or administrator each time.

```powershell
Set-Location C:\Work\HospitalManagement
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver 8080
```

Change the first path if your project is in a different folder.

## 11. Keep a local database backup

Stop the development server and other processes writing to the database first.
Then copy the database outside the repository:

```powershell
$backupFolder = Join-Path $env:USERPROFILE 'HospitalManagementBackups'
New-Item -ItemType Directory -Path $backupFolder -Force | Out-Null
$backupFile = Join-Path $backupFolder ('db-' + (Get-Date -Format 'yyyyMMdd-HHmmss-fff') + '.sqlite3')
Copy-Item -LiteralPath .\db.sqlite3 -Destination $backupFile
```

`db.sqlite3` and `.venv` are ignored by Git. Pushing the code to GitHub does not
back up your local database. Existing MySQL data requires a separate export and
import; changing database settings does not transfer it.

## Troubleshooting

| Problem | What to do |
| --- | --- |
| `No module named django` | Install Django using the `.venv` Python in step 4, then run commands with that same interpreter. |
| `manage.py` cannot be found | Open the project root containing `manage.py` before running commands. |
| `py -3.12` is unavailable | Install Python 3.12, reopen PowerShell, and run `py -0p` again. |
| Activation script is blocked | Use `.\.venv\Scripts\python.exe` directly as shown throughout this guide. |
| `no such table` | Stop the server, run `manage.py migrate` with the environment's Python, and restart. |
| Port 8080 is busy | Use `manage.py runserver 8081` and open `http://127.0.0.1:8081/`. |
| Login fails | Use the account created in this SQLite database; old MySQL accounts were not transferred. |
| Forgotten password | Run `.\.venv\Scripts\python.exe manage.py changepassword YOUR_USERNAME`, replacing `YOUR_USERNAME`. |
| `database is locked` | Close database editors and extra server processes, then retry after other writes finish. |
| Full dependency installation fails | Use the minimal Django installation in step 4 to run the current application. |

## macOS or Linux command equivalents

Use an installed Python 3.12 interpreter and replace the Windows environment
commands with:

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install Django==4.2
.venv/bin/python manage.py check
.venv/bin/python manage.py migrate
.venv/bin/python manage.py createsuperuser
.venv/bin/python manage.py runserver 8080
```

These are platform equivalents; local verification was performed on Windows.
