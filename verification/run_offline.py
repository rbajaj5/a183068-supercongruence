"""Run the five marked-position study checks from a local copy.

    python3 -I -S -B -X utf8 verification/run_offline.py

This is an accidental-dependency check for trusted local code. Python audit
hooks are not a security sandbox. No account or network setup is required.
"""

import runpy
import sys
from pathlib import Path

CHECKS = (
    "verify_a183068.py",
    "related/verify_marked_a183068.py",
    "related/verify_ace_incentives.py",
    "related/verify_collatz_example.py",
    "related/verify_rectangular_boxes_at_3.py",
)


def main():
    if not __debug__:
        raise SystemExit("Assertions must be enabled. Run without -O.")
    root = Path(__file__).resolve().parent
    missing = [name for name in CHECKS if not (root/name).is_file()]
    if missing:
        raise SystemExit("Local checkout is incomplete. Missing " + ", ".join(missing))

    blocked = []

    def audit(event, args):
        if event.startswith(("socket.", "subprocess.", "os.exec", "os.spawn",
                             "os.posix_spawn", "os.system", "os.fork")):
            blocked.append(event)
            raise PermissionError("Offline check blocked " + event)

    sys.addaudithook(audit)
    # Exercise the hook without invoking a resolver or opening a socket.
    try:
        sys.audit("socket.getaddrinfo", None, None, 0, 0, 0)
    except PermissionError:
        pass
    if blocked != ["socket.getaddrinfo"]:
        raise SystemExit("Required audit hook is unavailable.")
    blocked.clear()
    for name in CHECKS:
        print("Checking", name, flush=True)
        runpy.run_path(str(root/name), run_name="__main__")
        if blocked:
            raise SystemExit("Unexpected audited event in " + name)
    print("PASS  All five local checks completed without audited network or child-process calls.")


if __name__ == "__main__":
    main()
