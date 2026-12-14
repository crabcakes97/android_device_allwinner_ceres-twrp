#!/usr/bin/env python3
"""Audit a local Android boot v3/v4 image and optionally materialize safe CPIO fixtures."""
import argparse, ctypes, gzip, hashlib, json, os, stat, struct
from pathlib import Path, PurePosixPath

def u32(buf, n): return struct.unpack_from("<I", buf, n)[0]
def align(n, a): return (n+a-1)//a*a
def digest(b): return hashlib.sha256(b).hexdigest()
def inflate(b):
    if b.startswith(b'070701') or b.startswith(b'070702'): return b, 'newc'
    if b.startswith(b'\x1f\x8b'): return gzip.decompress(b), 'gzip'
    if b.startswith(bytes.fromhex('02214c18')):
        lib=ctypes.CDLL('liblz4.so.1')
        dec=lib.LZ4_decompress_safe
        dec.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_int,ctypes.c_int]
        dst=ctypes.create_string_buffer(8*1024*1024)
        p, chunks=4,[]
        while p<len(b):
            if not any(b[p:p+4]) and not any(b[p:]): break
            n=u32(b,p)
            if not 0<n<=8*1024*1024+65536 or p+4+n>len(b):
                raise ValueError(f'invalid LZ4 block at {p}: {n}')
            rb=dec(b[p+4:p+4+n],dst,n,len(dst))
            if rb<0: raise ValueError(f'LZ4 error at {p}: {rb}')
            chunks.append(dst.raw[:rb]); p+=4+n
        return b''.join(chunks),'lz4-legacy'
    raise ValueError('unsupported compression: '+b[:8].hex())

def cpio(b):
    out=[]; p=0; ended=False
    while p+110<=len(b):
        if b[p:p+6] not in (b'070701',b'070702'): raise ValueError(f'bad CPIO header at {p}')
        mode, size, n=(int(b[p+6+8*i:p+14+8*i],16) for i in (1,6,11))
        q=p+110+n; name=b[p+110:q-1].decode()
        pos=align(q,4); p=align(pos+size,4)
        if not n or q>len(b) or b[q-1] or pos+size>len(b): raise ValueError('truncated CPIO member')
        if name=='TRAILER!!!': ended=True; break
        pp=PurePosixPath(name)
        if pp.is_absolute() or '..' in pp.parts: raise ValueError(f'unsafe CPIO path {name}')
        out.append((str(pp),mode,b[pos:pos+size]))
    if not ended: raise ValueError('missing CPIO trailer')
    return out

def materialize(base, members):
    base.mkdir(parents=True,exist_ok=False)
    seen=set()
    for name,mode,data in sorted(members,key=lambda x:(x[0].count('/'),x[0])):
        f=base/name
        if name=='.': continue
        if name in seen or any(p.is_symlink() for p in f.parents if p!=base.parent):
            raise ValueError(f'duplicate member or symlink parent: {name}')
        seen.add(name)
        f.parent.mkdir(exist_ok=True,parents=True)
        if stat.S_ISDIR(mode): f.mkdir(exist_ok=True)
        elif stat.S_ISREG(mode): f.write_bytes(data); f.chmod(mode&0o777)
    for name,mode,data in members:
        if stat.S_ISLNK(mode):
            f=base/name
            f.symlink_to(os.fsdecode(data))

def audit(path, root=None, check=False, kernel=None, fstab=None, twrp_fstab=None):
    data=path.read_bytes()
    if data[:8]!=b'ANDROID!': raise ValueError('not an Android boot image')
    ks,rs,osv,hs=struct.unpack_from('<4I',data,8); v=u32(data,40)
    if v not in (3,4) or hs!=(1580 if v==3 else 1584): raise ValueError(f'unexpected header: {v}, {hs}')
    k=data[4096:4096+ks]; off=4096+align(ks,4096); r=data[off:off+rs]
    if not ks or not rs or len(r)!=rs or len(k)!=ks: raise ValueError('missing or truncated payload')
    raw, format=inflate(r); members=cpio(raw)
    if root:
        materialize(root, members)
        (root.parent/'kernel.payload').write_bytes(k)
    m={n: (mode,d) for n,mode,d in members}
    if check:
        required = {'init', 'system/bin/recovery', 'system/bin/adbd',
                    'system/bin/fastbootd', 'system/etc/recovery.fstab',
                    'init.recovery.sun50iw10p1.rc', 'init-input.ko', 'gslX680new.ko'}
        missing = required.difference(m)
        if missing:
            raise ValueError('missing Ceres ramdisk members: ' + ', '.join(sorted(missing)))
        if v != 3 or len(data) > 64*1024*1024 or format != 'lz4-legacy':
            raise ValueError('expected a v3 image, legacy LZ4 and at most 64 MiB')
        if len(k)<64 or k[56:60]!=b'ARMd':
            raise ValueError('expected a raw AArch64 kernel')
        if kernel and k != kernel.read_bytes():
            raise ValueError('kernel payload does not match the checked-in stock kernel')
        if fstab and m['system/etc/recovery.fstab'][1] != fstab.read_bytes():
            raise ValueError('packaged recovery.fstab does not match device tree')
        if twrp_fstab:
            entry = m.get('system/etc/twrp.fstab')
            if entry is None or entry[1] != twrp_fstab.read_bytes():
                raise ValueError('packaged twrp.fstab does not match device tree')
            rows = [line.split(b'#', 1)[0].split()
                    for line in m['system/etc/recovery.fstab'][1].splitlines()]
            rows = [row for row in rows if row]
            if (not all(len(row) == 5 for row in rows)
                    or sum(row[:3] == [b'/dev/block/by-name/misc', b'/misc', b'emmc']
                           for row in rows) != 1):
                raise ValueError('expected a five-column fs_mgr fstab with one un-slotted /misc')
    return dict(image=str(path),version=v,bytes=len(data),fits_64MiB=len(data)<=64*1024*1024,
                sha256=digest(data),kernel_bytes=ks,kernel_sha256=digest(k),kernel_magic=k[:8].hex(),
                ramdisk_bytes=rs,ramdisk_format=format,ramdisk_entries=len(m),
                markers=sorted(n for n in m if '/recovery' in n or n.rsplit('/',1)[-1] in ('init','toybox','adbd','lpdump','fastbootd','gslX680new.ko','init-input.ko'))[:110],
                recovery_fstabs={n:digest(d) for n,(mode,d) in m.items() if stat.S_ISREG(mode) and 'fstab' in n})

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('image',type=Path); p.add_argument('--root',type=Path)
    p.add_argument('--verify-ceres',action='store_true')
    p.add_argument('--kernel',type=Path); p.add_argument('--fstab',type=Path)
    p.add_argument('--twrp-fstab',type=Path)
    a=p.parse_args()
    print(json.dumps(audit(a.image,a.root,a.verify_ceres,a.kernel,a.fstab,a.twrp_fstab),indent=2))
