"""Run a script with all network blocked in-process. usage: python -I netblock.py <script> [args...]"""
import os
import runpy
import socket
import sys

class _Blocked(OSError):
    pass

def _deny(*a, **k):
    raise _Blocked("network blocked by verify3 netblock")

socket.socket.connect = _deny
socket.socket.connect_ex = _deny
socket.create_connection = _deny
socket.getaddrinfo = _deny
script = os.path.abspath(sys.argv[1])
sys.argv = [script] + sys.argv[2:]
sys.path.insert(0, os.path.dirname(script))
runpy.run_path(script, run_name="__main__")
