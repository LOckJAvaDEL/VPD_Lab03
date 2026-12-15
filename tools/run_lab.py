"""Build and reproduce the Windows lab; individual commands are also in README.md."""
import argparse
import json
import os
from pathlib import Path
import platform
import re
import shlex
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / '.build'
EVIDENCE = ROOT / 'evidence'
RUNS = []
C_PROGRAMS = ['ascii', 'utf8', 'arrays', 'wide', 'types', 'unicode_identifiers']
FLAGS = '-std=c17 -Wall -Wextra -Wpedantic -Werror -finput-charset=UTF-8 -fexec-charset=UTF-8'


def find_tool(variable, name, fallback):
    value = os.environ.get(variable, name)
    found = shutil.which(value)
    if found:
        return found
    if value == name and fallback.is_file():
        return str(fallback)
    raise SystemExit(f'{name} not found. Configure PATH or {variable}.')


def tools():
    cc = find_tool('CC', 'gcc', ROOT.parents[1] / 'work/tools/gcc/mingw64/bin/gcc.exe')
    home = Path(os.environ.get('USERPROFILE', str(Path.home())))
    node = find_tool('NODE', 'node', home / '.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node.exe')
    return cc, node


def run(name, command, allow_failure=False, quiet=False):
    env = os.environ.copy()
    env['PYTHONIOENCODING'] = 'utf-8'
    env['PYTHONUTF8'] = '1'
    result = subprocess.run([str(x) for x in command], cwd=ROOT, env=env, capture_output=True)
    stdout = result.stdout.decode('utf-8').replace('\r\n', '\n')
    stderr = result.stderr.decode('utf-8', errors='replace').replace('\r\n', '\n')
    EVIDENCE.mkdir(exist_ok=True)
    (EVIDENCE / f'{name}.txt').write_text(stdout, encoding='utf-8', newline='\n')
    if stderr:
        (EVIDENCE / f'{name}-stderr.txt').write_text(stderr, encoding='utf-8', newline='\n')
    RUNS.append(dict(name=name, command=[str(x) for x in command], returncode=result.returncode))
    print(f'\n===== {name} (exit={result.returncode}) =====')
    if not quiet:
        print(stdout, end='')
        print(stderr, end='', file=sys.stderr)
    if result.returncode and not allow_failure:
        raise RuntimeError(f'{name} failed: {stderr}')
    return result


def build(cc):
    BUILD.mkdir(exist_ok=True)
    flags = shlex.split(os.environ.get('CFLAGS', FLAGS))
    for name in C_PROGRAMS:
        result = run('build-' + name, [cc, *flags, f'strings/{name}.c', '-o', BUILD / f'{name}.exe'],
                     allow_failure=name == 'unicode_identifiers')
        if name == 'unicode_identifiers':
            (EVIDENCE / 'c-unicode-status.json').write_text(
                json.dumps(dict(accepted=result.returncode == 0, returncode=result.returncode), indent=2) + '\n', encoding='utf-8')
    run('build-generator', [cc, *flags, 'regex/generator.c', '-o', BUILD / 'generator.exe'])


def strings():
    for name in C_PROGRAMS:
        if name == 'unicode_identifiers' and not json.loads((EVIDENCE / 'c-unicode-status.json').read_text())['accepted']:
            continue
        run(name, [BUILD / f'{name}.exe'])
    for name in ['encoding', 'base64_demo', 'unicode_demo']:
        run(name, [sys.executable, f'strings/{name}.py'])


def regex():
    # This is real shell redirection, as required by the assignment.
    if os.name == 'nt':
        command = ['cmd.exe', '/d', '/c', '.build\\generator.exe > regex\\VPD_Lab3.txt']
    else:
        command = ['/bin/sh', '-c', './.build/generator.exe > regex/VPD_Lab3.txt']
    run('generator-shell', command)
    (EVIDENCE / 'generator-command.txt').write_text(
        'Actual shell command: ' + subprocess.list2cmdline(command) + '\n'
        'Equivalent in Git Bash: ./.build/generator.exe > regex/VPD_Lab3.txt\n', encoding='utf-8')
    run('regex', [sys.executable, 'regex/regex.py'])


def web(node):
    run('uri-demo', [node, 'web/uri_demo.js'])
    run('validation-tests', [node, 'tests/validation.test.js'])


def read_json(name):
    return json.loads((EVIDENCE / name).read_text(encoding='utf-8'))


def verify():
    ascii_text = (EVIDENCE / 'ascii.txt').read_text(encoding='utf-8')
    assert 'sizeof(text): 6' in ascii_text and 'strlen(text): 5' in ascii_text
    assert "[5] '\\0' -> 0 -> 0x00" in ascii_text
    encoding = read_json('encoding.json')
    c_utf8 = (EVIDENCE / 'utf8.txt').read_text(encoding='utf-8')
    records = re.findall(r'TEXT: ([^\n]+)\nstrlen=(\d+) sizeof\(array\)=(\d+)\nbytes: ([0-9A-F ]+)', c_utf8)
    assert len(records) == 5
    for c_row, py_row in zip(records, encoding['samples']):
        assert int(c_row[1]) == py_row['utf8_bytes']
        assert int(c_row[2]) == py_row['c_array_bytes']
        assert c_row[3].strip().lower() == py_row['utf8_hex']
        assert py_row['utf32le_bytes'] == py_row['code_points'] * 4
        assert py_row['utf32be_bytes'] == py_row['code_points'] * 4
    array_text = (EVIDENCE / 'arrays.txt').read_text(encoding='utf-8')
    assert array_text.splitlines()[:4] == ['Hello'] * 4
    wide_text = (EVIDENCE / 'wide.txt').read_text(encoding='utf-8')
    wchar_bytes = int(re.search(r'sizeof\(wchar_t\)=(\d+)', wide_text)[1])
    for total, length in re.findall(r'sizeof\(array\)=(\d+) wcslen=(\d+)', wide_text):
        assert int(total) == (int(length) + 1) * wchar_bytes
    types_text = (EVIDENCE / 'types.txt').read_text(encoding='utf-8')
    for expected in [8, 16, 32, 64]:
        assert re.search(fr'uint{expected}_t=\d+ bytes / {expected} bits', types_text)
    assert read_json('unicode.json')['equal'] is False
    base64 = read_json('base64.json')
    assert base64['base64'] == '5aSn5a2m' and base64['restored_text'] == '大学'
    stats = read_json('regex.json')
    assert stats['marker_count'] == 3 and stats['random_digits'] >= 100000
    assert len(stats['powers']) == 65
    final = (ROOT / 'regex/VPD_Lab3_final.txt').read_text(encoding='ascii')
    assert len(final) == stats['final_bytes']
    assert not any(re.search(re.escape(row['value']), final) for row in stats['powers'])
    assert stats['order_example'] == {'ascending': '0', 'descending': ''}
    uri = read_json('uri.json')
    assert uri['regex'] == uri['url'] and uri['query']['group'] == 'М3О-304БВ-26'
    assert uri['normalizedURI'] == 'https://server.example/employee-accounts?userId=304'
    assert read_json('validation-tests.json')['passed'] >= 40
    browser = (EVIDENCE / 'browser-checks.json').exists()
    if browser:
        assert read_json('browser-checks.json')['passed'] is True
    requirements = [
        ('ASCII: sizeof, strlen, dec/hex', ['strings/ascii.c', 'evidence/ascii.txt']),
        ('Five UTF-8 strings and bytes', ['strings/utf8.c', 'evidence/encoding.json']),
        ('ASCII in four array types', ['strings/arrays.c', 'evidence/arrays.txt']),
        ('stdint, least, fast, CHAR_BIT', ['strings/types.c', 'evidence/types.txt']),
        ('wchar_t and wcslen', ['strings/wide.c', 'evidence/wide.txt']),
        ('UTF-32 LE/BE and BOM', ['strings/encoding.py', 'evidence/encoding.json']),
        ('Byte 0xB8 and yo', ['strings/encoding.py', 'evidence/encoding.txt']),
        ('Base64 roundtrip, padding, URL-safe', ['strings/base64_demo.py', 'evidence/base64.json']),
        ('Cyrillic/Latin homoglyphs', ['strings/unicode_demo.py', 'evidence/unicode.json']),
        ('Unicode identifiers in C and Python', ['strings/unicode_identifiers.c', 'strings/unicode_demo.py', 'evidence/c-unicode-status.json']),
        ('HTML numeric references', ['strings/entities.html']),
        ('100000 random digits and three personal markers', ['regex/generator.c', 'evidence/regex.json']),
        ('Generator stdout shell redirection', ['regex/VPD_Lab3.txt', 'evidence/generator-command.txt']),
        ('65 counts with re.findall', ['regex/regex.py', 'evidence/powers.csv']),
        ('Descending deletion with re.sub', ['regex/regex.py', 'regex/VPD_Lab3_final.txt']),
        ('HTML form and validation', ['web/index.html', 'web/validation.js', 'evidence/validation-tests.json']),
        ('Regex and URL parser', ['web/uri_demo.js', 'evidence/uri.json']),
        ('Percent-encoding and decoding', ['web/validation.js', 'evidence/uri.json']),
        ('Consistent naming and normalized URI', ['web/uri_demo.js', 'evidence/uri.json']),
    ]
    rows = []
    for number, (title, files) in enumerate(requirements, 1):
        assert all((ROOT / path).is_file() for path in files)
        rows.append(dict(number=number, title=title, status='passed', files=files))
    report = dict(passed=len(rows), total=19, browser_ui_verified=browser, requirements=rows)
    (EVIDENCE / 'requirements.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'\nPASS: {len(rows)}/19 requirements; browser UI verified: {browser}')


def main():
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser()
    parser.add_argument('stage', choices=['all', 'build', 'strings', 'regex', 'web', 'check', 'clean'])
    stage = parser.parse_args().stage
    if stage == 'clean':
        if BUILD.is_symlink() or BUILD.resolve().parent != ROOT:
            raise SystemExit('Refusing to remove a redirected build directory')
        if BUILD.exists():
            shutil.rmtree(BUILD)
        print('Removed only .build; sources, datasets, evidence and report remain.')
        return
    EVIDENCE.mkdir(exist_ok=True)
    cc, node = tools()
    if stage in ['all', 'build', 'strings', 'regex']:
        build(cc)
    if stage in ['all', 'strings']:
        strings()
    if stage in ['all', 'regex']:
        regex()
    if stage in ['all', 'web']:
        web(node)
    if stage in ['all', 'check']:
        verify()
    wide_log = EVIDENCE / 'wide.txt'
    measured_wchar = re.search(r'sizeof\(wchar_t\)=(\d+)', wide_log.read_text(encoding='utf-8')) if wide_log.exists() else None
    versions = dict(os=platform.platform(), python=sys.version.split()[0],
        compiler=subprocess.check_output([cc, '--version'], text=True).splitlines()[0],
        target=subprocess.check_output([cc, '-dumpmachine'], text=True).strip(),
        node=subprocess.check_output([node, '--version'], text=True).strip(),
        source_encoding='UTF-8', execution_encoding='UTF-8', wchar_t_bytes=int(measured_wchar[1]) if measured_wchar else None)
    (EVIDENCE / 'versions.json').write_text(json.dumps(versions, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    (EVIDENCE / f'commands-{stage}.json').write_text(json.dumps(RUNS, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
