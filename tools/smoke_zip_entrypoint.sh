#!/usr/bin/env bash
# Does not run an updater or flash anything. Checks the recovery shell and the
# exact unzip invocation used by an Android ZIP updater's bootstrap.
set -eu
qemu=$(realpath "$1")
root=$(realpath "$2")
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 - "$tmp/fixture.zip" <<'PY'
import sys, zipfile
with zipfile.ZipFile(sys.argv[1], "w", compression=zipfile.ZIP_DEFLATED) as z:
    z.writestr("lib/armeabi-v7a/libbusybox.so", b"not a binary; safe ZIP extraction fixture\n")
    z.writestr("lib/arm64-v8a/libbusybox.so", b"must not extract this member\n")
PY
run() {
  env QEMU_LD_PREFIX="$root" LD_LIBRARY_PATH="$root/system/lib:$root/vendor/lib" "$qemu" "$@"
}
test "$(readlink "$root/sbin/sh")" = /system/bin/sh
test "$(run "$root/system/bin/sh" -c 'printf "%s" shell-ok')" = shell-ok
run "$root/system/bin/unzip" -o "$tmp/fixture.zip" lib/armeabi-v7a/libbusybox.so -d "$tmp/out"
printf 'not a binary; safe ZIP extraction fixture\n' | cmp - "$tmp/out/lib/armeabi-v7a/libbusybox.so"
test ! -e "$tmp/out/lib/arm64-v8a/libbusybox.so"
printf 'PASS: recovery shell and selected ZIP bootstrap member: %s\n' "$root"
