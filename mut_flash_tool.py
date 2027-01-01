#!/usr/bin/env python3
"""
Safe wrapper for the vendor MUT multicast upgrade tool.

This does NOT implement the multicast / flash protocol itself.
It only:
  1. checks that a .bin and its generated .ini agree (size + CRC32),
  2. checks the INI_CRC_SUM (CRC32 up to and including 'INI_CRC_SUM='),
  3. checks conf.dat exists,
  4. then launches the vendor MUT_eng.exe from this folder.

Run:  python mut_flash_tool.py [--launch]
Without --launch it only validates and exits.
"""
import argparse, os, subprocess, sys, zlib

HERE = os.path.dirname(os.path.abspath(__file__))

def crc32(data):
    return zlib.crc32(data) & 0xFFFFFFFF

def parse_ini(path):
    vals = {}
    for line in open(path, 'rb').read().decode(errors='replace').splitlines():
        if '=' in line and not line.startswith('#'):
            k, v = line.split('=', 1)
            vals[k.strip()] = v.strip()
    return vals

def validate(bin_path):
    ini_path = os.path.splitext(bin_path)[0] + '.ini'
    exe_path = os.path.join(HERE, 'MUT_eng.exe')
    conf_path = os.path.join(HERE, 'conf.dat')
    for p in (bin_path, ini_path, exe_path, conf_path):
        if not os.path.isfile(p):
            print(f'ERROR: missing {p}')
            return False
    data = open(bin_path, 'rb').read()
    raw = open(ini_path, 'rb').read()
    vals = parse_ini(ini_path)
    ok = True
    if vals.get('IMAGE_NAME') != os.path.basename(bin_path):
        print(f'ERROR: IMAGE_NAME={vals.get("IMAGE_NAME")} != {os.path.basename(bin_path)}'); ok = False
    if int(vals.get('IMAGE_SIZE', -1)) != len(data):
        print(f'ERROR: IMAGE_SIZE={vals.get("IMAGE_SIZE")} != actual {len(data)}'); ok = False
    if int(vals.get('FIRMWARE_CRC_SUM', -1)) != crc32(data):
        print(f'ERROR: FIRMWARE_CRC_SUM={vals.get("FIRMWARE_CRC_SUM")} != actual {crc32(data)}'); ok = False
    marker = b'INI_CRC_SUM='
    idx = raw.rfind(marker) + len(marker)
    if idx < len(marker) or int(vals.get('INI_CRC_SUM', -1)) != crc32(raw[:idx]):
        print('ERROR: INI_CRC_SUM mismatch'); ok = False
    if not ok:
        return False
    print(f'OK: {os.path.basename(bin_path)} ({len(data)} bytes, CRC32 {crc32(data)})')
    print(f'OK: {os.path.basename(ini_path)} INI_CRC_SUM {vals.get("INI_CRC_SUM")}')
    print(f'OK: conf.dat and MUT_eng.exe present')
    return True

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('bin', nargs='?', default=os.path.join(HERE, 'HG658V2-20V100R001C191B012SP01_main.bin'))
    ap.add_argument('--launch', action='store_true', help='launch vendor MUT_eng.exe after validation')
    args = ap.parse_args()
    if not validate(args.bin):
        sys.exit(1)
    if args.launch:
        print('Launching vendor MUT_eng.exe — select the .bin in its dialog.')
        subprocess.Popen([os.path.join(HERE, 'MUT_eng.exe')], cwd=HERE)
    else:
        print('Validation only. Re-run with --launch to start MUT_eng.exe.')

if __name__ == '__main__':
    main()
