#!/usr/bin/env python3
import subprocess
import sys

BASE_ADDR = 0x40000000
SIZE = 4096   # 4KB

def read_byte(addr):
    # 调用 busybox devmem 读 1 字节
    cmd = ["busybox", "devmem", hex(addr), "b"]
    out = subprocess.check_output(cmd, stderr=subprocess.DEVNULL)
    # 输出类似： b'0x41\n'
    s = out.decode().strip()
    return int(s, 16)

def main():
    buf = bytearray()

    for i in range(SIZE):
        addr = BASE_ADDR + i
        try:
            v = read_byte(addr)
            buf.append(v)
        except Exception as e:
            print(f"\nRead failed at 0x{addr:X}: {e}", file=sys.stderr)
            break

    # 以 ASCII 打印，不可打印用 '.'
    for b in buf:
        if 32 <= b <= 126:
            sys.stdout.write(chr(b))
        else:
            sys.stdout.write('.')

    sys.stdout.write("\n")

if __name__ == "__main__":
    main()
