#!/usr/bin/env python3
"""Time every tool call that Claude Code and Codex made in one repo.

Reads the local transcripts, pairs each call with its result, and prints the
commands that cost the most total waiting time, with their failure counts.

  tool-calls.py [repo-dir]                 table, slowest total first
  tool-calls.py [repo-dir] --calls PATTERN  each matching call with its transcript

A session belongs to the repo when its working directory contains the repo's
folder name, which also catches worktrees kept elsewhere. Durations are wall
time between call and result, so they include any wait for an approval, and a
quick call sent beside a slow one can show the slow one's time. Codex hands back
long commands early and waits on them in separate calls.
"""

import argparse
import json
import re
import time
from collections import defaultdict
from datetime import datetime
from functools import partial
from multiprocessing import Pool
from pathlib import Path

HOME = Path.home()
SOURCES = [
    HOME / ".claude/projects",
    HOME / ".codex/sessions",
    HOME / ".codex/archived_sessions",
]
WORKERS = 4  # leaves the machine usable while transcripts are read
# Skips the JSON parse for the bulk of each transcript.
MARKERS = ('"tool_use"', '"tool_result"', '_call"', '_call_output"', '"session_meta"')
CODEX_COMMAND = re.compile(r"""(?:cmd["']?\s*:\s*|\)\s*\(\s*)(["'`])(.+?)(?<!\\)\1""", re.S)
CODEX_FAILED = re.compile(r"(?:exited with code|exit code:?|exit_code\W+) ?[1-9]", re.I)
PREFIX = re.compile(r"^\s*(?:[({]\s*|cd\s+\S+\s*(?:&&|;|\n)\s*|(?:export\s+)?\w+=[^\s;&]*\s*(?:&&|;|\s)\s*|(?:sudo|time|command)\s+|timeout\s+\S+\s+)")


def seconds(stamp):
    return datetime.fromisoformat(stamp.replace("Z", "+00:00")).timestamp()


def text(value):
    return value if isinstance(value, str) else json.dumps(value)


def claude_events(row):
    content = (row.get("message") or {}).get("content")
    for block in content if isinstance(content, list) else []:
        if block.get("type") == "tool_use":
            arguments = block.get("input") or {}
            yield "call", block["id"], block["name"], arguments.get("command", "")
        elif block.get("type") == "tool_result":
            yield "result", block["tool_use_id"], bool(block.get("is_error")), None


def codex_events(row):
    item = row.get("payload") or {}
    kind = item.get("type", "")
    if kind in ("function_call", "custom_tool_call"):
        raw = text(item.get("arguments") or item.get("input") or "")
        found = CODEX_COMMAND.search(raw)
        yield "call", item["call_id"], item["name"], found.group(2) if found else ""
    elif kind in ("function_call_output", "custom_tool_call_output"):
        failed = bool(CODEX_FAILED.search(text(item.get("output") or "")[:2000]))
        yield "result", item["call_id"], failed, None


def group(tool, command):
    """`cd x && FOO=1 pnpm test --run a` becomes `pnpm test`."""
    while (trimmed := PREFIX.sub("", command, count=1)) != command:
        command = trimmed
    words = command.split()
    if not words:
        return tool
    plain = [w for w in words[1:3] if re.fullmatch(r"[\w:.-]+", w) and not w.startswith("-")]
    return " ".join([Path(words[0]).name, *plain])


def calls(path, repo):
    """Finished calls in one transcript, as (tool, command, start, seconds, failed)."""
    in_repo, pending, finished = False, {}, []
    with path.open(errors="replace") as lines:
        for line in lines:
            if not any(marker in line for marker in MARKERS):
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                continue  # the last line of a session that is still being written
            cwd = row.get("cwd") or (row.get("payload") or {}).get("cwd")
            if cwd:
                in_repo = repo in Path(cwd).parts
            if not in_repo or "timestamp" not in row:
                continue
            events = codex_events(row) if "payload" in row else claude_events(row)
            for kind, call_id, detail, command in events:
                if kind == "call":
                    pending[call_id] = (seconds(row["timestamp"]), detail, command)
                elif call_id in pending:
                    start, tool, command = pending.pop(call_id)
                    finished.append((tool, command, start, seconds(row["timestamp"]) - start, detail))
    return path, finished


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("repo", nargs="?", default=".", type=Path)
    parser.add_argument("--days", type=int, default=30)
    parser.add_argument("--top", type=int, default=40)
    parser.add_argument("--calls", metavar="PATTERN", help="regex matched against the command or tool name")
    args = parser.parse_args()

    repo, oldest = args.repo.resolve().name, time.time() - args.days * 86400
    groups, sessions = defaultdict(list), 0
    paths = [p for root in SOURCES for p in root.rglob("*.jsonl") if p.stat().st_mtime > oldest]
    with Pool(WORKERS) as pool:
        transcripts = pool.map(partial(calls, repo=repo), paths, chunksize=1)
    for path, finished in transcripts:
        found = [c for c in finished if c[2] > oldest]
        sessions += bool(found)
        for tool, command, start, took, failed in found:
            if args.calls and re.search(args.calls, command or tool):
                when = datetime.fromtimestamp(start).strftime("%m-%d %H:%M")
                print(f"{took:8.1f}s {'FAIL' if failed else 'ok  '} {when} {(command or tool)[:100]!r} {path}")
            groups[group(tool, command)].append((took, failed))
    if args.calls:
        return

    total = sum(took for rows in groups.values() for took, _ in rows)
    print(f"{repo}: {sum(map(len, groups.values()))} calls, {sessions} sessions, {args.days} days, {total / 3600:.1f}h waiting\n")
    print(f"{'total':>8} {'calls':>6} {'p50':>7} {'p95':>7} {'max':>7} {'fail':>5}  command")
    for name, rows in sorted(groups.items(), key=lambda g: -sum(t for t, _ in g[1]))[: args.top]:
        took = sorted(t for t, _ in rows)
        at = lambda q: took[min(int(len(took) * q), len(took) - 1)]
        print(f"{sum(took) / 60:7.1f}m {len(rows):6} {at(0.5):6.1f}s {at(0.95):6.1f}s {took[-1]:6.0f}s {sum(f for _, f in rows):5}  {name[:70]}")


if __name__ == "__main__":
    main()
