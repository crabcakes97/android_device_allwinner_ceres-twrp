"""Small non-booting image fixtures for the host-side Ceres validator."""
import ctypes
import struct
import tempfile
import unittest
from pathlib import Path

from inspect_boot import align, audit

MISC = b"/dev/block/by-name/misc /misc emmc defaults defaults\n"
TWRP = b"/misc emmc /dev/block/by-name/misc flags=backup=0\n"

def archive(entries):
    result = bytearray()
    for name, data in entries.items():
        name = name.encode() + b'\0'
        fields = (1, 0o100644, 0, 0, 1, 0, len(data), 0, 0, 0, 0, len(name), 0)
        result.extend(b'070701' + b''.join(f'{value:08x}'.encode() for value in fields) + name)
        result.extend(b'\0' * (-len(result) % 4))
        result.extend(data)
        result.extend(b'\0' * (-len(result) % 4))
    return bytes(result)

def fixture(fs_mgr=MISC, twrp=TWRP):
    files = {path: b'' for path in ('init', 'system/bin/recovery', 'system/bin/adbd',
        'system/bin/fastbootd', 'init.recovery.sun50iw10p1.rc', 'init-input.ko', 'gslX680new.ko')}
    files['system/etc/recovery.fstab'] = fs_mgr
    files['system/etc/twrp.fstab'] = twrp
    files['TRAILER!!!'] = b''
    raw = archive(files)
    lib = ctypes.CDLL('liblz4.so.1')
    dst = ctypes.create_string_buffer(lib.LZ4_compressBound(len(raw)))
    size = lib.LZ4_compress_default(raw, dst, len(raw), len(dst))
    assert size > 0
    ramdisk = bytes.fromhex('02214c18') + struct.pack('<I', size) + dst.raw[:size]
    kernel = b'\0' * 56 + b'ARMd' + b'\0' * 4
    header = b'ANDROID!' + struct.pack('<9I', len(kernel), len(ramdisk), 0, 1580, 0, 0, 0, 0, 3)
    return header.ljust(4096, b'\0') + kernel.ljust(align(len(kernel),4096), b'\0') + ramdisk

class ImageCheck(unittest.TestCase):
    def test_baseline_candidates(self):
        with tempfile.TemporaryDirectory() as d:
            image = Path(d) / 'boot.img'
            table = Path(d) / 'twrp.fstab'
            table.write_bytes(TWRP)
            image.write_bytes(fixture())
            self.assertEqual(audit(image, check=True, twrp_fstab=table)['version'], 3)
            image.write_bytes(fixture(fs_mgr=TWRP))
            with self.assertRaisesRegex(ValueError, 'five-column'):
                audit(image, check=True, twrp_fstab=table)
            image.write_bytes(fixture(twrp=b'wrong'))
            with self.assertRaisesRegex(ValueError, 'packaged twrp.fstab'):
                audit(image, check=True, twrp_fstab=table)
            image.write_bytes(fixture()[:-3])
            with self.assertRaisesRegex(ValueError, 'missing or truncated'):
                audit(image, check=True, twrp_fstab=table)

if __name__ == '__main__':
    unittest.main()
