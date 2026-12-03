"""Stage public assets, excluding dependencies, functions and repository sources."""
from pathlib import Path
from shutil import copy2, copytree
from xml.etree import ElementTree
from urllib.parse import urlsplit

output = Path('public')
output.mkdir(exist_ok=True)
for name in ('styles.css', 'site.js', 'robots.txt', 'sitemap.xml', '404.html'):
    copy2(name, output / name)
pages = [urlsplit(loc.text).path for loc in ElementTree.parse('sitemap.xml').findall('./{*}url/{*}loc')]
for page in pages + ['/launch-thanks/']:
    path = Path(page.strip('/')) / 'index.html'
    (output / path).parent.mkdir(parents=True, exist_ok=True)
    copy2(path, output / path)
for directory in ('img', 'downloads'):
    copytree(directory, output / directory, dirs_exist_ok=True)
