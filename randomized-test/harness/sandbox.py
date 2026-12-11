"""Run candidate code and a set of named checks in a separate process.

Every check is a short snippet of Python executed in the module namespace of the candidate.
A check passes when it raises nothing.  The checks of one call share one process, and the
process is killed at a timeout, so an infinite loop in generated code costs one timeout and
not the run.  Nothing here judges quality: a check either raised or it did not.
"""
import json
import subprocess
import sys
import tempfile
import os

RUNNER = r'''
import json, sys, traceback
payload = json.loads(sys.stdin.read())
ns = {"__name__": "candidate"}
out = {"loaded": True, "load_error": None, "checks": {}}
try:
    exec(compile(payload["code"], "candidate.py", "exec"), ns)
except BaseException:
    out["loaded"] = False
    out["load_error"] = traceback.format_exc(limit=2).strip().splitlines()[-1][:300]
    print(json.dumps(out)); sys.exit(0)
for name, snippet in payload["checks"].items():
    local = dict(ns)
    try:
        exec(compile(snippet, "check_%s.py" % name, "exec"), local)
        out["checks"][name] = {"passed": True, "error": None}
    except BaseException:
        err = traceback.format_exc(limit=2).strip().splitlines()[-1][:300]
        out["checks"][name] = {"passed": False, "error": err}
print(json.dumps(out))
'''


def run_checks(code, checks, timeout=10):
    """-> {"loaded": bool, "load_error": str|None, "checks": {name: {"passed", "error"}}}"""
    if not checks:
        checks = {}
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as fh:
        fh.write(RUNNER)
        runner_path = fh.name
    try:
        proc = subprocess.run(
            [sys.executable, "-I", runner_path],
            input=json.dumps({"code": code, "checks": checks}),
            capture_output=True, text=True, timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        return {"loaded": False, "load_error": "timeout after %ss" % timeout,
                "checks": {n: {"passed": False, "error": "timeout"} for n in checks}}
    finally:
        os.unlink(runner_path)
    try:
        return json.loads(proc.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        return {"loaded": False, "load_error": ("no output: " + (proc.stderr or "")[-200:]),
                "checks": {n: {"passed": False, "error": "no output"} for n in checks}}


def evaluate(code, expr, timeout=10):
    """Evaluate one expression against candidate code.
    -> {"ok": bool, "value": repr or None, "error": str|None}"""
    snippet = "import json\n__out = repr(%s)\nprint('<<<' + json.dumps(__out) + '>>>')" % expr
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as fh:
        fh.write("import sys, json, traceback\n"
                 "payload = json.loads(sys.stdin.read())\n"
                 "ns = {'__name__': 'candidate'}\n"
                 "try:\n"
                 "    exec(compile(payload['code'], 'candidate.py', 'exec'), ns)\n"
                 "    value = repr(eval(compile(payload['expr'], 'expr.py', 'eval'), ns))\n"
                 "    print(json.dumps({'ok': True, 'value': value, 'error': None}))\n"
                 "except BaseException:\n"
                 "    err = traceback.format_exc(limit=2).strip().splitlines()[-1][:200]\n"
                 "    print(json.dumps({'ok': False, 'value': None, 'error': err}))\n")
        runner_path = fh.name
    try:
        proc = subprocess.run([sys.executable, "-I", runner_path],
                              input=json.dumps({"code": code, "expr": expr}),
                              capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return {"ok": False, "value": None, "error": "timeout"}
    finally:
        os.unlink(runner_path)
    try:
        return json.loads(proc.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        return {"ok": False, "value": None, "error": "no output"}
