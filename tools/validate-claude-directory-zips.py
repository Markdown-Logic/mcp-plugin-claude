"""Deterministically build and verify the two Claude directory candidates."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

PACKAGES = {
    'claude-main': ('markdown-logic', 'https://mcp.markdownlogic.com'),
    'claude-express': ('markdown-logic-express', 'https://markdownlogic.com/mcp'),
}
ROOT = Path(__file__).resolve().parent.parent
VERSION = '0.3.14'

def check(package, archive, expected):
    name, url = PACKAGES[package]
    with ZipFile(archive) as zip:
        assert zip.testzip() is None
        assert sorted(zip.namelist()) == sorted(expected)
        manifest = json.loads(zip.read('.claude-plugin/plugin.json'))
        config = json.loads(zip.read('.mcp.json'))
        assert (manifest['name'], manifest['version']) == (name, VERSION)
        assert manifest['mcpServers'] == config['mcpServers'] == {name: {'type':'http','url':url}}
        assert manifest['icon'][2:] in expected
        assert len([p for p in expected if p.startswith('help/') and p.endswith('.md')]) == 14
        for member in zip.namelist():
            path = PurePosixPath(member)
            assert not path.is_absolute() and '..' not in path.parts and '__MACOSX' not in path.parts
            assert zip.read(member) == expected[member]
            if path.suffix in {'.md','.json'}:
                text = zip.read(member).decode()
                targets = re.findall(r'https://(?:mcp\.markdownlogic\.com[\w./-]*|markdownlogic\.com/mcp[\w./-]*)',text)
                assert all(target == url for target in targets), (member,targets)
                assert not re.search(r'(?im)^\s*(?:add\b.*\b(?:mcp server|connector)|claude mcp add\b)',text), member
                assert not re.search(r'(?i)https?://(?:[^/\s]+\.staging\.markdownlogic\.com|staging\.markdownlogic\.com|localhost|127\.0\.0\.1)',text),member
    return len(expected)

def main():
    build = sys.argv[1:] == ['--build']
    assert build or not sys.argv[1:], 'use --build or no arguments for verification'
    output=[]
    for package in PACKAGES:
        tracked = subprocess.check_output(['git','ls-files','-z',package],cwd=ROOT).decode().split('\0')
        expected = {str(Path(path).relative_to(package)):(ROOT/path).read_bytes() for path in tracked if path}
        archive = ROOT/'dist'/f'{package}-{VERSION}.zip'
        if build:
            with ZipFile(archive,'w',compression=ZIP_DEFLATED,compresslevel=9) as zip:
                for name in sorted(expected):
                    entry=ZipInfo(name,date_time=(2026,11,25,0,0,0))
                    entry.external_attr=0o100644 << 16
                    zip.writestr(entry,expected[name],compress_type=ZIP_DEFLATED,compresslevel=9)
        total = check(package,archive,expected)
        output.append(f'{hashlib.sha256(archive.read_bytes()).hexdigest()}  {archive.name}')
        print(f'{total} files: {output[-1]}')
    sums=ROOT/'dist'/'SHA256SUMS'
    if build:
        prior='\n'.join(line for line in sums.read_text().splitlines() if not line.endswith(f'-{VERSION}.zip'))
        sums.write_text(prior+'\n'+'\n'.join(output)+'\n')
    else:
        assert all(item in sums.read_text().splitlines() for item in output)

if __name__=='__main__':
    main()
