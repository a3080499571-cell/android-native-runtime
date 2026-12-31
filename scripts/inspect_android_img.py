#!/usr/bin/env python3
"""Inspect Android system/vendor disk images and extract raw ext4 partitions."""
import sys, os, struct, uuid, json, subprocess

def gpt_partitions(path):
    with open(path, 'rb') as f:
        f.seek(512)
        hdr = f.read(92)
        if hdr[:8] != b'EFI PART':
            return []
        part_lba, num, entsz, crc = struct.unpack_from('<QII', hdr, 72)
        f.seek(part_lba * 512)
        out = []
        for i in range(min(num, 128)):
            e = f.read(entsz)
            if not e or e[:16] == b'\x00' * 16:
                continue
            type_guid = uuid.UUID(bytes_le=e[:16])
            first, last = struct.unpack_from('<QQ', e, 32)
            name = e[56:128].decode('utf-16le', 'ignore').rstrip('\x00')
            out.append({'index': i, 'type': str(type_guid), 'first_lba': first, 'last_lba': last, 'name': name})
        return out

def extract(path, out, first_lba, last_lba):
    size = (last_lba - first_lba + 1) * 512
    with open(path, 'rb') as src, open(out, 'wb') as dst:
        src.seek(first_lba * 512)
        left = size
        while left:
            b = src.read(min(8 * 1024 * 1024, left))
            if not b:
                break
            dst.write(b); left -= len(b)
    return path, size

report = {}
for img in sys.argv[1:]:
    parts = gpt_partitions(img)
    report[img] = {'gpt': parts}
    for p in parts:
        # extract all partitions; typical Android GPT has 1 data partition
        out = f"{img}.part{p['index']}.img"
        extract(img, out, p['first_lba'], p['last_lba'])
        with open(out, 'rb') as f:
            f.seek(1080)
            magic = f.read(2)
        p['ext4'] = magic == b'\x53\xef'
        p['out'] = out
    # if no GPT, test direct ext4
    if not parts:
        with open(img, 'rb') as f:
            f.seek(1080); magic = f.read(2)
        report[img]['direct_ext4'] = magic == b'\x53\xef'
print(json.dumps(report, indent=2, ensure_ascii=False))
