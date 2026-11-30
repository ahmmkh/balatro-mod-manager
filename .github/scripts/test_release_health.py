import unittest
from unittest.mock import patch

import release_health as health


class ReleaseHealthTest(unittest.TestCase):
    def setUp(self):
        self.assets = [dict(name='BMM.' + ext, size=42, state='uploaded',
                            browser_download_url='https://github.com/example/file')
                       for ext in ('dmg', 'exe', 'msi', 'deb', 'AppImage', 'rpm', 'flatpak')]
        self.release = dict(tag_name='v1-alpha', prerelease=True, assets=self.assets)

    @patch('release_health.probe')
    @patch('release_health.fetch')
    def test_public_prerelease(self, fetch, probe):
        fetch.return_value = [self.release]
        ok, report = health.check('org/repo', '')
        self.assertTrue(ok)
        self.assertIn('BMM.AppImage', report)
        self.assertEqual(probe.call_count, 7)

    @patch('release_health.probe', side_effect=OSError('unreachable'))
    @patch('release_health.fetch')
    def test_broken_publication(self, fetch, probe):
        fetch.return_value = self.release
        self.assets.pop()
        self.assets[0]['size'] = 0
        ok, report = health.check('org/repo', '123')
        self.assertFalse(ok)
        self.assertIn('Missing .flatpak', report)
        self.assertIn('empty', report)
        self.assertIn('unreachable', report)
        self.assertTrue(fetch.call_args.args[0].endswith('/releases/123'))

    @patch('release_health.fetch', return_value=[])
    def test_no_public_releases(self, fetch):
        ok, report = health.check('org/repo', '')
        self.assertTrue(ok)
        self.assertIn('No public releases', report)

    @patch('release_health.fetch', side_effect=OSError('HTTP Error 403'))
    def test_api_failure_is_not_empty(self, fetch):
        ok, report = health.check('org/repo', '')
        self.assertFalse(ok)
        self.assertIn('403', report)


if __name__ == '__main__':
    unittest.main()
