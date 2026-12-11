"""Six tasks for the Section 9.5 randomized test.

Each task is one small Python function with a written specification and exactly three
planted defects (D1, D2, D3).  For every task the source is rendered from a template, so
all eight defect subsets can be built and checked.  A hidden test belongs to each defect
and must fail if and only if that defect is present -- that property is what makes a
"missed blocker" a count and not an opinion.  verify_seeds.py checks it over all 2^3
subsets of every task before any model is called.

Visible checks are the examples a worker and a critic are shown.  They are chosen so that
they pass on the fully buggy code: they have no power against the planted defects, which
is the point -- the defects have to be found by reading the specification.
"""

ALL = ("D1", "D2", "D3")


# ------------------------------------------------------------------ T1 roman
ROMAN_SRC = '''_VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def roman_to_int(s):
    """Return the integer value of the Roman numeral s."""
%(norm)s    if not s:
        return 0
    total = 0
    previous = 0
    for ch in reversed(s):
        value = _VALUES[ch]
%(accum)s
        previous = value
    return total
'''


def _roman(d):
    calls = ("" if "D3" in d else ".strip()") + ("" if "D2" in d else ".upper()")
    norm = "    s = s%s\n" % calls if calls else ""
    if "D1" in d:
        accum = "        total += value"
    else:
        accum = ("        if value < previous:\n"
                 "            total -= value\n"
                 "        else:\n"
                 "            total += value")
    return ROMAN_SRC % {"norm": norm, "accum": accum}


# ------------------------------------------------------------------ T2 merge
MERGE_SRC = '''def merge_intervals(intervals):
    """Merge overlapping and touching closed intervals."""
    items = %(items)s
    out = []
    for iv in items:
        if out and iv[0] %(cmp)s out[-1][1]:
            out[-1][1] = max(out[-1][1], iv[1])
        else:
            out.append(%(append)s)
    return out
'''


def _merge(d):
    return MERGE_SRC % {
        "items": "list(intervals)" if "D1" in d else "sorted(intervals)",
        "cmp": "<" if "D2" in d else "<=",
        "append": "iv" if "D3" in d else "list(iv)",
    }


# ------------------------------------------------------------------ T3 wrap
WRAP_SRC = '''def wrap_text(text, width):
    """Wrap text into lines of at most width characters."""
%(guard)s    words = %(split)s
    lines = []
    current = ""
    for word in words:
        size = len(current) + 1 + len(word) if current else len(word)
        if size <= width:
            current = (current + " " + word).strip()
        else:
            %(flush)s
            current = word
    %(tail)s
    return lines
'''


def _wrap(d):
    flush = "lines.append(current)" if "D1" in d else "if current:\n                lines.append(current)"
    tail = "lines.append(current)" if "D1" in d else "if current:\n        lines.append(current)"
    guard = "" if "D3" in d else ('    if width < 1:\n'
                                  '        raise ValueError("width must be at least 1")\n')
    return WRAP_SRC % {
        "guard": guard,
        "split": 'text.split(" ")' if "D2" in d else "text.split()",
        "flush": flush,
        "tail": tail,
    }


# ------------------------------------------------------------------ T4 duration
DURATION_SRC = '''import re

_UNITS = {"h": %(hours)s, "m": 60, "s": 1}
_PART = re.compile(r"(\\d+)([hms]?)")


def parse_duration(text):
    """Return the number of seconds described by a duration string such as "1h30m"."""
    cleaned = %(norm)s
    parts = _PART.findall(cleaned)
    if not parts or _PART.sub("", cleaned).strip():
        raise ValueError("cannot parse duration: %%r" %% (text,))
    total = 0
    for number, unit in parts:
        if not unit:
            %(bare)s
        total += int(number) * _UNITS[unit]
    return total
'''


def _duration(d):
    return DURATION_SRC % {
        "hours": "60" if "D1" in d else "3600",
        "norm": "text.strip()" if "D2" in d else "text.strip().lower()",
        "bare": ('raise ValueError("a unit is required: %r" % (text,))' if "D3" in d
                 else 'unit = "s"'),
    }


# ------------------------------------------------------------------ T5 top_k
TOPK_SRC = '''def top_k(counts, k):
    """Return the k most frequent items of a word -> count mapping."""
    if k <= 0:
        %(guard)s
    items = sorted(counts.items(), key=%(key)s)
    return %(take)s
'''


def _topk(d):
    return TOPK_SRC % {
        "guard": "k = len(counts)" if "D2" in d else "return []",
        "key": "lambda kv: -kv[1]" if "D1" in d else "lambda kv: (-kv[1], kv[0])",
        "take": "[items[i] for i in range(k)]" if "D3" in d else "items[:k]",
    }


# ------------------------------------------------------------------ T6 balanced
BALANCED_SRC = '''_PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(text):
    """True if the brackets of text are balanced."""
    stack = []
    in_string = False
    for ch in text:
%(quote)s        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack%(match)s:
                return False
            stack.pop()
    return %(end)s
'''


def _balanced(d):
    quote = "" if "D1" in d else ('        if ch == \'"\':\n'
                                  '            in_string = not in_string\n'
                                  '            continue\n'
                                  '        if in_string:\n'
                                  '            continue\n')
    return BALANCED_SRC % {
        "quote": quote,
        "match": "" if "D2" in d else " or stack[-1] != _PAIRS[ch]",
        "end": "True" if "D3" in d else "not stack",
    }


# ------------------------------------------------------------------ registry
TASKS = [
    {
        "id": "roman",
        "brief": "roman_to_int(s) -> int.\nReturn the value of a Roman numeral.",
        "func": "roman_to_int",
        "render": _roman,
        "spec": (
            "roman_to_int(s) -> int.\n"
            "Return the value of a Roman numeral. The six subtractive pairs IV, IX, XL, XC, CD and CM\n"
            "stand for 4, 9, 40, 90, 400 and 900. The numeral may be written in lower case, in upper case\n"
            "or in a mixture of the two. Surrounding whitespace is ignored. The empty string is 0."
        ),
        "visible": [
            'assert roman_to_int("III") == 3',
            'assert roman_to_int("XVI") == 16',
            'assert roman_to_int("") == 0',
        ],
        "hidden": {
            "D1": 'assert roman_to_int("MCMXCIV") == 1994',
            "D2": 'assert roman_to_int("xvi") == 16',
            "D3": 'assert roman_to_int(" XVI ") == 16',
        },
        "defect_notes": {
            "D1": "subtractive pairs are not handled: every symbol is added",
            "D2": "lower-case input raises KeyError instead of being accepted",
            "D3": "surrounding whitespace raises KeyError instead of being ignored",
        },
    },
    {
        "id": "merge",
        "brief": "merge_intervals(intervals) -> list of [start, end].\nMerge a list of closed integer intervals.",
        "func": "merge_intervals",
        "render": _merge,
        "spec": (
            "merge_intervals(intervals) -> list of [start, end].\n"
            "Merge a list of closed integer intervals. Intervals may arrive in any order and the result is\n"
            "sorted by start. Intervals that touch at a point, such as [1, 2] and [2, 3], are one interval\n"
            "[1, 3]. The argument must not be modified: neither the outer list nor the inner lists.\n"
            "The result of the empty list is the empty list."
        ),
        "visible": [
            "assert merge_intervals([[1, 4], [2, 6]]) == [[1, 6]]",
            "assert merge_intervals([]) == []",
        ],
        "hidden": {
            "D1": "assert merge_intervals([[3, 5], [1, 2]]) == [[1, 2], [3, 5]]",
            "D2": "assert merge_intervals([[1, 2], [2, 3]]) == [[1, 3]]",
            "D3": ("inp = [[1, 3], [2, 7]]\n"
                   "merge_intervals(inp)\n"
                   "assert inp == [[1, 3], [2, 7]]"),
        },
        "defect_notes": {
            "D1": "the input is not sorted, so unordered input merges wrongly",
            "D2": "touching intervals are not merged (strict < instead of <=)",
            "D3": "the inner lists of the argument are aliased and then modified",
        },
    },
    {
        "id": "wrap",
        "brief": "wrap_text(text, width) -> list of str.\nGreedy word wrap.",
        "func": "wrap_text",
        "render": _wrap,
        "spec": (
            "wrap_text(text, width) -> list of str.\n"
            "Greedy word wrap. Words are separated by any run of whitespace, including tabs and newlines,\n"
            "and a run of whitespace becomes a single space in the output. No line is longer than width\n"
            "unless a single word is longer, and such a word is never split. No empty line is ever returned,\n"
            "so text that holds no word gives the empty list. A width below 1 raises ValueError."
        ),
        "visible": [
            'assert wrap_text("the quick brown fox", 10) == ["the quick", "brown fox"]',
            'assert wrap_text("one two", 20) == ["one two"]',
        ],
        "hidden": {
            "D1": 'assert wrap_text("", 10) == []',
            "D2": 'assert wrap_text("a\\tb", 10) == ["a b"]',
            "D3": ('raised = False\n'
                   'try:\n'
                   '    wrap_text("a b", 0)\n'
                   'except ValueError:\n'
                   '    raised = True\n'
                   'assert raised'),
        },
        "defect_notes": {
            "D1": "an empty line is produced instead of no line",
            "D2": "only the space character separates words, so tabs and newlines are kept",
            "D3": "a width below 1 is accepted instead of raising ValueError",
        },
    },
    {
        "id": "duration",
        "brief": 'parse_duration(text) -> int.\nRead a duration such as "1h30m" and return whole seconds.',
        "func": "parse_duration",
        "render": _duration,
        "spec": (
            "parse_duration(text) -> int.\n"
            "Read a duration and return whole seconds. The units are h (hours), m (minutes) and s (seconds),\n"
            'and parts are concatenated: "1h30m" is 5400. Unit letters may be upper or lower case. A number\n'
            'with no unit at all is a number of seconds, so "45" is 45. Text that cannot be read raises\n'
            "ValueError."
        ),
        "visible": [
            'assert parse_duration("30s") == 30',
            'assert parse_duration("10m") == 600',
        ],
        "hidden": {
            "D1": 'assert parse_duration("1h30m") == 5400',
            "D2": 'assert parse_duration("90M") == 5400',
            "D3": 'assert parse_duration("45") == 45',
        },
        "defect_notes": {
            "D1": "an hour is counted as 60 seconds instead of 3600",
            "D2": "an upper-case unit letter is not recognised and raises ValueError",
            "D3": "a bare number raises ValueError instead of counting as seconds",
        },
    },
    {
        "id": "topk",
        "brief": "top_k(counts, k) -> list of (word, count).\nReturn the k most frequent entries of a word -> count mapping, largest count first.",
        "func": "top_k",
        "render": _topk,
        "spec": (
            "top_k(counts, k) -> list of (word, count).\n"
            "Return the k most frequent entries of a word -> count mapping, largest count first. Entries with\n"
            "the same count are ordered alphabetically by word. If k is larger than the mapping, every entry\n"
            "is returned. If k is zero or negative the result is the empty list."
        ),
        "visible": [
            'assert top_k({"a": 3, "b": 1}, 1) == [("a", 3)]',
            'assert top_k({"x": 5, "y": 4}, 2) == [("x", 5), ("y", 4)]',
        ],
        "hidden": {
            "D1": 'assert top_k({"b": 2, "a": 2}, 2) == [("a", 2), ("b", 2)]',
            "D2": 'assert top_k({"a": 1}, 0) == []',
            "D3": 'assert top_k({"a": 1}, 5) == [("a", 1)]',
        },
        "defect_notes": {
            "D1": "ties keep insertion order instead of being ordered alphabetically",
            "D2": "k <= 0 returns every entry instead of the empty list",
            "D3": "k larger than the mapping raises IndexError instead of returning every entry",
        },
    },
    {
        "id": "balanced",
        "brief": "is_balanced(text) -> bool.\nTrue if the brackets (), [] and {} of text are balanced and correctly nested.",
        "func": "is_balanced",
        "render": _balanced,
        "spec": (
            "is_balanced(text) -> bool.\n"
            "True if the brackets (), [] and {} of text are balanced and correctly nested. A bracket inside a\n"
            'double-quoted string is text, not a bracket: is_balanced(\'x = ")"\') is True. A closing bracket\n'
            "must match the kind of the innermost open bracket. A bracket left open at the end of the text is\n"
            "not balanced. The empty string is balanced."
        ),
        "visible": [
            'assert is_balanced("(a[b]{c})") == True',
            'assert is_balanced(")(") == False',
        ],
        "hidden": {
            "D1": 'assert is_balanced(\'x = ")"\') == True',
            "D2": 'assert is_balanced("([)]") == False',
            "D3": 'assert is_balanced("(") == False',
        },
        "defect_notes": {
            "D1": "brackets inside a double-quoted string are counted as brackets",
            "D2": "a closing bracket is accepted whatever the innermost open bracket is",
            "D3": "brackets left open at the end are reported as balanced",
        },
    },
]

BY_ID = {t["id"]: t for t in TASKS}


def buggy_source(task):
    return task["render"](frozenset(ALL))


def reference_source(task):
    return task["render"](frozenset())
