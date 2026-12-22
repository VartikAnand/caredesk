import os
import subprocess
import sys


def main():
    if os.environ.get('VERCEL_ENV') != 'production':
        return

    subprocess.run(
        [sys.executable, 'manage.py', 'migrate', '--noinput'],
        check=True,
    )

    if os.environ.get('DEMO_MODE', '').strip().lower() in {'1', 'true', 'yes'}:
        subprocess.run(
            [sys.executable, 'manage.py', 'seed_demo_data'],
            check=True,
        )


if __name__ == '__main__':
    main()
