import os
from unittest.mock import patch

from django.core.exceptions import ImproperlyConfigured
from django.test import SimpleTestCase

from hospital_project.settings import _postgres_database_config


class PostgresDatabaseConfigTests(SimpleTestCase):
    def test_parses_postgres_url_and_decodes_credentials(self):
        config = _postgres_database_config(
            'postgres://demo%40user:p%40ss%3Aword@db.example:5432/caredesk?sslmode=require'
        )

        self.assertEqual(config['ENGINE'], 'django.db.backends.postgresql')
        self.assertEqual(config['NAME'], 'caredesk')
        self.assertEqual(config['USER'], 'demo@user')
        self.assertEqual(config['PASSWORD'], 'p@ss:word')
        self.assertEqual(config['HOST'], 'db.example')
        self.assertEqual(config['PORT'], 5432)
        self.assertEqual(config['OPTIONS'], {'sslmode': 'require'})
        self.assertTrue(config['DISABLE_SERVER_SIDE_CURSORS'])

    def test_requires_ssl_for_vercel_when_url_does_not_specify_it(self):
        with patch.dict(os.environ, {'VERCEL': '1'}):
            config = _postgres_database_config(
                'postgresql://demo:password@db.example/caredesk'
            )

        self.assertEqual(config['OPTIONS'], {'sslmode': 'require'})

    def test_rejects_non_postgres_or_incomplete_urls(self):
        for database_url in ('sqlite:///db.sqlite3', 'postgres://'):
            with self.subTest(database_url=database_url):
                with self.assertRaises(ImproperlyConfigured):
                    _postgres_database_config(database_url)
