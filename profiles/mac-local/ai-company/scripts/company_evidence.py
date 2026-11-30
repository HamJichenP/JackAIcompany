#!/usr/bin/env python3
"""Scoped evidence mechanics; no Git, network, subprocesses or batch-state writes."""

import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys
import uuid


def integer(value, name):
    if type(value) is not int or value < 0:
        raise ValueError(name + ' must be a nonnegative integer')
    return value


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate JSON key: ' + key)
        result[key] = value
    return result


def decode(data):
    return json.loads(data.decode('utf-8'), object_pairs_hook=unique_object)


def relative(name):
    if not isinstance(name, str) or not name or '\\' in name:
        raise ValueError('expected a relative POSIX path')
    parts = name.split('/')
    if any(p in ('', '.', '..') for p in parts):
        raise ValueError('absolute, empty or traversing path rejected: ' + name)
    return parts


@contextmanager
def parent(root, name):
    parts = relative(name)
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    fd = os.open(str(root), flags)
    try:
        for part in parts[:-1]:
            next_fd = os.open(part, flags, dir_fd=fd)
            os.close(fd)
            fd = next_fd
        yield fd, parts[-1]
    finally:
        os.close(fd)


def read(root, name):
    with parent(root, name) as (directory, leaf):
        fd = os.open(leaf, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK,
                     dir_fd=directory)
        with os.fdopen(fd, 'rb') as source:
            before = os.fstat(source.fileno())
            if not stat.S_ISREG(before.st_mode):
                raise ValueError('not a regular file: ' + name)
            data = source.read()
            after = os.fstat(source.fileno())
            if (before.st_size, before.st_mtime_ns, before.st_mode) != (
                    after.st_size, after.st_mtime_ns, after.st_mode):
                raise ValueError('file changed during read: ' + name)
    return data, stat.S_IMODE(after.st_mode)


def digest(root, name):
    data, mode = read(root, name)
    return {'path': name, 'sha256': hashlib.sha256(data).hexdigest(),
            'bytes': len(data), 'mode': mode}


def write_receipt(root, name, value):
    data = (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()
    with parent(root, name) as (directory, leaf):
        temporary = '.' + leaf + '.' + uuid.uuid4().hex + '.tmp'
        fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL |
                     os.O_NOFOLLOW, 0o600, dir_fd=directory)
        try:
            with os.fdopen(fd, 'wb') as output:
                output.write(data)
                output.flush()
                os.fsync(output.fileno())
            # link publishes the fully written file atomically and refuses
            # an existing destination, including a symlink.
            os.link(temporary, leaf, src_dir_fd=directory,
                    dst_dir_fd=directory, follow_symlinks=False)
        finally:
            os.unlink(temporary, dir_fd=directory)


def manifest(root, name):
    value = decode(read(root, name)[0])
    if not isinstance(value, dict) or value.get('schema') != 'company-evidence-v1':
        raise ValueError('unsupported snapshot schema')
    if value.get('root') != str(root) or not isinstance(value.get('files'), list):
        raise ValueError('snapshot root or file list mismatch')
    paths = set()
    for entry in value['files']:
        if not isinstance(entry, dict) or set(entry) != {'path', 'sha256', 'bytes', 'mode'}:
            raise ValueError('invalid snapshot entry')
        relative(entry['path'])
        if entry['path'] in paths:
            raise ValueError('duplicate snapshot path')
        paths.add(entry['path'])
        if not isinstance(entry['sha256'], str) or not re.fullmatch('[0-9a-f]{64}', entry['sha256']):
            raise ValueError('invalid SHA256')
        integer(entry['bytes'], 'bytes')
        if integer(entry['mode'], 'mode') > 0o7777:
            raise ValueError('invalid mode')
    return value


def metrics(root, name):
    seen = {}
    for line in read(root, name)[0].splitlines():
        if not line.strip():
            continue
        row = decode(line)
        if not isinstance(row, dict):
            raise ValueError('usage row must be an object')
        ids = tuple(row[k] for k in ('provider', 'native', 'response_id'))
        if any(not isinstance(x, str) or not x for x in ids):
            raise ValueError('usage identifiers are required')
        counts = {k: integer(row.get(k, 0), k) for k in
                  ('input', 'cached_input', 'output', 'reasoning', 'cache_creation')}
        if not {'input', 'cached_input', 'output'} <= row.keys():
            raise ValueError('usage counters are required')
        if counts['cached_input'] + counts['cache_creation'] > counts['input']:
            raise ValueError('cache counters exceed input')
        if counts['reasoning'] > counts['output']:
            raise ValueError('reasoning exceeds output')
        if ids in seen and seen[ids] != counts:
            raise ValueError('conflicting usage for the same request')
        seen[ids] = counts
    result = {k: sum(v[k] for v in seen.values()) for k in
              ('input', 'cached_input', 'output', 'reasoning', 'cache_creation')}
    result.update(requests=len(seen), noncached_input=result['input'] - result['cached_input'],
                  total=result['input'] + result['output'],
                  scope='normalized supplied ledger only; not a bill or subscription quota')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('policy', help='show the shared defaults; no batch mutation')
    for command in ('snapshot', 'verify', 'compare', 'metrics'):
        sub = commands.add_parser(command)
        sub.add_argument('--root', required=True)
        sub.add_argument('--output', required=True, help='new relative receipt; parent must exist')
        if command == 'snapshot':
            sub.add_argument('--files', nargs='+', required=True)
        elif command == 'compare':
            sub.add_argument('--before', required=True)
            sub.add_argument('--after', required=True)
        else:
            sub.add_argument('--manifest' if command == 'verify' else '--ledger', required=True)
    args = parser.parse_args()
    if args.command == 'policy':
        policy = decode((Path(__file__).resolve().parent.parent / 'policy.json').read_bytes())
        if policy.get('schema') != 'company-workflow-policy-v1':
            raise ValueError('unsupported policy schema')
        if integer(policy.get('max_repair_rounds'), 'max_repair_rounds') < 1:
            raise ValueError('repair limit must be positive')
        print(json.dumps(policy, ensure_ascii=False))
        return 0
    root = Path(args.root).resolve(strict=True)
    if not root.is_dir():
        raise ValueError('root must be a directory')
    relative(args.output)
    result = {'at': datetime.now(timezone.utc).isoformat(), 'command': args.command}
    ok = True
    if args.command == 'snapshot':
        if len(set(args.files)) != len(args.files):
            raise ValueError('duplicate input path')
        if args.output in args.files:
            raise ValueError('receipt cannot be one of its inputs')
        result.update(schema='company-evidence-v1', root=str(root),
                      files=[digest(root, p) for p in sorted(args.files)])
    elif args.command == 'verify':
        original = manifest(root, args.manifest)
        changes = []
        for entry in original['files']:
            try:
                actual = digest(root, entry['path'])
                if actual != entry:
                    changes.append({'path': entry['path'], 'expected': entry, 'actual': actual})
            except (OSError, ValueError) as error:
                changes.append({'path': entry['path'], 'error': str(error)})
        ok = not changes
        result.update(ok=ok, checked=len(original['files']), changes=changes,
                      manifest= digest(root, args.manifest), scope='listed files only')
    elif args.command == 'compare':
        before = {x['path']: x for x in manifest(root, args.before)['files']}
        after = {x['path']: x for x in manifest(root, args.after)['files']}
        result.update(added=sorted(after.keys() - before.keys()),
                      removed=sorted(before.keys() - after.keys()),
                      changed=sorted(p for p in before.keys() & after.keys() if before[p] != after[p]),
                      unchanged=sum(before[p] == after[p] for p in before.keys() & after.keys()),
                      scope='two supplied snapshots; no claim about current live files')
    else:
        result.update(metrics(root, args.ledger))
    write_receipt(root, args.output, result)
    summary = {'ok': ok, 'command': args.command, 'receipt': args.output}
    if 'files' in result:
        summary['files'] = len(result['files'])
    if args.command == 'verify':
        summary.update(checked=result['checked'], changed=len(result['changes']))
    if args.command == 'metrics':
        summary.update(requests=result['requests'], total=result['total'])
    print(json.dumps(summary, ensure_ascii=False))
    return 0 if ok else 1


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(json.dumps({'ok': False, 'error': str(error)}, ensure_ascii=False), file=sys.stderr)
        sys.exit(2)
