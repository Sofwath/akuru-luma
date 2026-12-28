#!/usr/bin/env python3
"""Restore the pinned rule dataset before building or validating font sources.

Uses only the Python standard library. Installed fonts need no preparation.
The same helper works from the full repository or the standalone 0.6 bundle.
Existing data with different bytes is never overwritten.
"""
from pathlib import Path
import gzip
import hashlib

ROOT = Path(__file__).resolve().parent
EXPECTED_SIZE = 21_433_697
EXPECTED_SHA256 = 'e21bb64a7b5012a537abe6ef4d1e116830b08bdb908bad2598090a09684158b1'
ARCHIVES = (
    'source/data/smart-rules.json.gz',
    'handwriting_v05/source/data/smart-rules.json.gz',
    'research/0.6/handwriting_v05/source/data/smart-rules.json.gz',
)


def restore_sources():
    found = 0
    for relative in ARCHIVES:
        archive = ROOT / relative
        if not archive.is_file():
            continue
        found += 1
        target = archive.with_suffix('')
        if target.is_symlink():
            raise RuntimeError(f'Refusing to overwrite symlink: {target}')
        if target.exists():
            current = target.read_bytes()
            if len(current) != EXPECTED_SIZE or hashlib.sha256(current).hexdigest() != EXPECTED_SHA256:
                raise RuntimeError(f'Existing source differs; leaving it unchanged: {target}')
            print(f'Already verified: {target.relative_to(ROOT)}')
            continue
        with gzip.open(archive, 'rb') as stream:
            data = stream.read(EXPECTED_SIZE + 1)
        if len(data) != EXPECTED_SIZE or hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
            raise RuntimeError(f'Rule archive did not restore the pinned source: {archive}')
        with target.open('xb') as stream:
            stream.write(data)
        print(f'Restored and verified: {target.relative_to(ROOT)}')
    if not found:
        raise RuntimeError('No packaged rule archive found beside this helper.')


if __name__ == '__main__':
    restore_sources()
