import os
import sys
from unittest.mock import call, patch

from django.test import SimpleTestCase

import build


class VercelBuildTests(SimpleTestCase):
    def test_skips_database_changes_outside_production(self):
        with patch.dict(
            os.environ,
            {'VERCEL_ENV': 'preview', 'DEMO_MODE': 'True'},
            clear=True,
        ), patch('build.subprocess.run') as run:
            build.main()

        run.assert_not_called()

    def test_migrates_and_seeds_on_production_build(self):
        with patch.dict(
            os.environ,
            {'VERCEL_ENV': 'production', 'DEMO_MODE': 'True'},
            clear=True,
        ), patch('build.subprocess.run') as run:
            build.main()

        self.assertEqual(
            run.call_args_list,
            [
                call([sys.executable, 'manage.py', 'migrate', '--noinput'], check=True),
                call([sys.executable, 'manage.py', 'seed_demo_data'], check=True),
            ],
        )

    def test_migrates_without_seeding_when_demo_mode_is_disabled(self):
        with patch.dict(
            os.environ,
            {'VERCEL_ENV': 'production', 'DEMO_MODE': 'False'},
            clear=True,
        ), patch('build.subprocess.run') as run:
            build.main()

        run.assert_called_once_with(
            [sys.executable, 'manage.py', 'migrate', '--noinput'],
            check=True,
        )
