"""Check the public view of a release; never authenticate download requests."""
import json
import os
import sys
from html import escape
from pathlib import Path
from urllib.request import Request, urlopen


FORMATS = ('.dmg', '.exe', '.msi', '.deb', '.AppImage', '.rpm', '.flatpak')


def fetch(url):
    with urlopen(url, timeout=20) as response:
        return json.load(response)


def probe(url):
    request = Request(url, headers={'Range': 'bytes=0-0'})
    with urlopen(request, timeout=15) as response:
        if response.status not in (200, 206) or not response.read(1):
            raise OSError('no downloadable data')


def check(repository, release_id):
    endpoint = f'https://api.github.com/repos/{repository}/releases'
    try:
        if release_id:
            release = fetch(f'{endpoint}/{int(release_id)}')
        else:
            # Anonymous listing excludes drafts but unlike /latest includes prereleases.
            releases = fetch(f'{endpoint}?per_page=1')
            if releases == []:
                return True, 'No public releases yet. Nothing to check until a release is published.'
            release = releases[0]
        tag = release['tag_name']
        issues = []
        checked = []
        for extension in FORMATS:
            matches = [a for a in release['assets'] if a['name'].lower().endswith(extension.lower())]
            if not matches:
                issues.append(f'Missing {extension} installer')
            for asset in matches:
                try:
                    if asset['size'] <= 0 or asset['state'] != 'uploaded':
                        raise OSError('upload is incomplete or empty')
                    probe(asset['browser_download_url'])
                    checked.append(asset['name'])
                except OSError as error:
                    issues.append(f"{asset['name']}: {error}")
        if issues:
            return False, f'{tag}: repair these release assets and rerun the workflow:\n' + '\n'.join(issues)
        return True, f'{tag}: publicly reachable installers:\n' + '\n'.join(checked)
    except (OSError, ValueError, TypeError, LookupError) as error:
        return False, f'Cannot inspect the public GitHub release: {error}. Check API availability, rate limits and release visibility; rerun.'


if __name__ == '__main__':
    ok, report = check(os.environ['GITHUB_REPOSITORY'], os.getenv('RELEASE_ID'))
    print(report)
    with Path(os.environ['GITHUB_STEP_SUMMARY']).open('a') as summary:
        summary.write(f"## Release health\n\n<pre>{escape(report)}</pre>\n")
    sys.exit(0 if ok else 1)
