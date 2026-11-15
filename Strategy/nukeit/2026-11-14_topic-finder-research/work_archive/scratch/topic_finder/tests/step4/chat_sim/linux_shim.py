# Simulates the claude.ai Linux sandbox on this Windows PC: platform.system() says Linux. Usage: python linux_shim.py <script> [args]
import platform, runpy, sys
platform.system = lambda: "Linux"
script = sys.argv[1]
sys.argv = sys.argv[1:]
runpy.run_path(script, run_name="__main__")
