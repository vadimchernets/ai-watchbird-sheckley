"""One model call = one `claude -p` subprocess with a fixed system prompt.

The system prompt is the same string for every role, so the whole experiment shares one
prompt cache entry; the role is given in the user message.  Every call is logged with its
cost.  Replies must be one JSON object; a reply that is not parseable is retried twice with
the parse error appended, and after that the call is reported as failed.
"""
import json
import os
import re
import subprocess
import threading
import time

MODEL = "claude-haiku-4-5-20251001"
# Extended thinking is off: with it on, a single critic call spent ~11k thinking tokens and
# 60 seconds, which is 10x the cost of the whole experiment and not a small model in any
# useful sense. Recorded here because it is a parameter of the system under test.
ENV = dict(os.environ, MAX_THINKING_TOKENS="0")
SYSTEM = ("You are one role in an automated software review pipeline. "
          "Reply with exactly one JSON object and nothing else: no prose, no explanation, "
          "no markdown fence. Be brief.")

_lock = threading.Lock()
_totals = {"calls": 0, "cost_usd": 0.0, "failures": 0, "input": 0, "output": 0}

BASE_ARGS = [
    "claude", "-p",
    "--model", MODEL,
    "--output-format", "json",
    "--strict-mcp-config", "--mcp-config", '{"mcpServers":{}}',
    "--setting-sources", "",
    "--system-prompt", SYSTEM,
    "--exclude-dynamic-system-prompt-sections",
    "--system-prompt-snapshot", "off",
    "--max-turns", "1",
    "--disallowed-tools", "Bash", "Read", "Write", "Edit", "Glob", "Grep", "WebFetch",
    "WebSearch", "Task", "TodoWrite", "NotebookEdit", "BashOutput", "KillShell",
    "SlashCommand", "Skill", "ExitPlanMode",
]

FENCE = re.compile(r"^\s*```(?:json)?\s*|\s*```\s*$")


def _extract(text):
    body = FENCE.sub("", text.strip())
    try:
        return json.loads(body)
    except ValueError:
        pass
    start = body.find("{")
    if start < 0:
        raise ValueError("no JSON object in reply")
    depth, in_str, esc = 0, False, False
    for i in range(start, len(body)):
        ch = body[i]
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return json.loads(body[start:i + 1])
    raise ValueError("unterminated JSON object")


def call(prompt, role, attempts=3, timeout=180):
    """-> (parsed_dict_or_None, meta)"""
    meta = {"role": role, "attempts": 0, "cost_usd": 0.0, "error": None, "seconds": 0.0}
    text = prompt
    started = time.time()
    for attempt in range(attempts):
        meta["attempts"] = attempt + 1
        try:
            proc = subprocess.run(BASE_ARGS, input=text, capture_output=True,
                                  text=True, timeout=timeout, env=ENV)
        except subprocess.TimeoutExpired:
            meta["error"] = "cli timeout"
            continue
        try:
            envelope = json.loads(proc.stdout.strip().splitlines()[-1])
        except (ValueError, IndexError):
            meta["error"] = "cli gave no JSON envelope: %s" % (proc.stderr or proc.stdout)[-200:]
            continue
        cost = float(envelope.get("total_cost_usd") or 0.0)
        usage = envelope.get("usage") or {}
        meta["cost_usd"] += cost
        with _lock:
            _totals["calls"] += 1
            _totals["cost_usd"] += cost
            _totals["input"] += int(usage.get("input_tokens") or 0)
            _totals["output"] += int(usage.get("output_tokens") or 0)
        if envelope.get("is_error"):
            meta["error"] = "api error: %s" % str(envelope.get("result"))[:200]
            continue
        try:
            parsed = _extract(envelope.get("result") or "")
        except ValueError as exc:
            meta["error"] = "unparseable reply: %s" % exc
            text = (prompt + "\n\nYour previous reply could not be parsed as JSON (%s). "
                             "Reply with one JSON object and nothing else." % exc)
            continue
        meta["error"] = None
        meta["seconds"] = time.time() - started
        return parsed, meta
    meta["seconds"] = time.time() - started
    with _lock:
        _totals["failures"] += 1
    return None, meta


def totals():
    with _lock:
        return dict(_totals)
