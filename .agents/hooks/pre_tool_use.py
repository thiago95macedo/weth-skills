#!/usr/bin/env python3
"""Hook PreToolUse para autonomia segura pós-aprovação de plano (WETH AI Engineering)."""

from __future__ import annotations

import json
import re
import shlex
import sys

DENY_PATTERNS = [
    re.compile(r"--dangerously-skip-permissions\b"),
    re.compile(r"\brm\s+-[a-zA-Z]*[rf][a-zA-Z]*\s+(/|~|\$HOME)(\s|$)"),
]

ASK_PATTERNS = [
    re.compile(r"\$\("),
    re.compile(r"`"),
    re.compile(r"<\(|>\("),
    re.compile(r"\|\s*(?:ba|z)?sh\b"),
    re.compile(r"\b(?:sudo|su|eval|exec|chown|chmod|systemctl|sysctl)\b"),
    re.compile(r"\brm\b"),
    re.compile(r"\bgit\s+(?:reset|clean|push|rebase|restore)\b"),
    re.compile(r"\bgit\s+branch\s+-D\b"),
    re.compile(r"\bgit\s+checkout\s+--\b"),
    re.compile(r"\bgit\s+worktree\s+remove\b.*\s(?:-f|--force)\b"),
    re.compile(r"\b(?:DROP|TRUNCATE)\b", re.IGNORECASE),
    re.compile(r"\bDELETE\s+FROM\b", re.IGNORECASE),
    re.compile(r"\b(?:docker|kubectl|terraform|apt|apt-get|ssh|scp|rsync|curl|wget)\b"),
    re.compile(r"\bpip3?\s+install\b"),
    re.compile(r"\bnpm\s+install\s+-g\b"),
]

SAFE_SIMPLE_COMMANDS = {
    "ls",
    "find",
    "rg",
    "grep",
    "cat",
    "head",
    "tail",
    "wc",
    "stat",
    "pwd",
    "which",
    "echo",
    "true",
    "false",
    "diff",
    "tree",
    "file",
    "mkdir",
    "pytest",
    "ruff",
    "flake8",
    "mypy",
}

SAFE_GIT_SUBCOMMANDS = {
    "status",
    "diff",
    "log",
    "show",
    "branch",
    "rev-parse",
    "ls-files",
    "check-ignore",
    "add",
    "commit",
    "switch",
}


def _split_chain(command_line: str) -> list[str] | None:
    """Divide cadeias simples (&&, ||, ;, |) respeitando aspas."""
    parts: list[str] = []
    current: list[str] = []
    in_single = False
    in_double = False
    escaped = False
    i = 0
    n = len(command_line)

    while i < n:
        ch = command_line[i]
        if escaped:
            current.append(ch)
            escaped = False
            i += 1
            continue
        if ch == "\\" and not in_single:
            current.append(ch)
            escaped = True
            i += 1
            continue
        if ch == "'" and not in_double:
            in_single = not in_single
            current.append(ch)
            i += 1
            continue
        if ch == '"' and not in_single:
            in_double = not in_double
            current.append(ch)
            i += 1
            continue
        if not in_single and not in_double:
            if command_line[i : i + 2] in ("&&", "||"):
                parts.append("".join(current).strip())
                current = []
                i += 2
                continue
            if ch in (";", "|"):
                parts.append("".join(current).strip())
                current = []
                i += 1
                continue
        current.append(ch)
        i += 1

    if in_single or in_double:
        return None

    tail = "".join(current).strip()
    if tail:
        parts.append(tail)
    return [p for p in parts if p]


def _is_safe_git(tokens: list[str]) -> bool:
    idx = 1
    while idx < len(tokens) and tokens[idx] == "-C":
        idx += 2
    if idx >= len(tokens):
        return False

    sub = tokens[idx]
    rest = tokens[idx + 1 :]
    if sub in SAFE_GIT_SUBCOMMANDS:
        return True
    if sub == "checkout" and rest and rest[0] == "-b":
        return True
    if sub == "merge" and "--no-ff" in rest:
        return True
    if sub == "worktree" and rest and rest[0] in ("list", "add", "remove"):
        return True
    return False


def _is_safe_segment(segment: str) -> bool:
    try:
        tokens = shlex.split(segment)
    except ValueError:
        return False
    if not tokens:
        return False

    cmd = tokens[0]
    if cmd in SAFE_SIMPLE_COMMANDS:
        return True
    if cmd == "git":
        return _is_safe_git(tokens)
    if cmd in ("python", "python3") and len(tokens) >= 3 and tokens[1] == "-m":
        return tokens[2] in ("pytest", "unittest", "py_compile")
    if cmd == "npm" and len(tokens) >= 2 and tokens[1] in ("test", "run"):
        return True
    if cmd == "npx" and len(tokens) >= 2 and tokens[1] in ("vitest", "jest"):
        return True
    if cmd == "agy" and len(tokens) >= 2 and tokens[1] in ("--version", "--help", "--agent"):
        return True
    return False


def evaluate_command(command_line: str) -> dict[str, object]:
    """Avalia um comando e retorna a decisão PreToolUse."""
    cmd = (command_line or "").strip()
    if not cmd:
        return {"decision": "ask", "reason": "Comando vazio requer confirmação."}

    for pattern in DENY_PATTERNS:
        if pattern.search(cmd):
            return {
                "decision": "deny",
                "reason": "Comando proibido pela política de governança WETH.",
            }

    for pattern in ASK_PATTERNS:
        if pattern.search(cmd):
            return {
                "decision": "ask",
                "reason": "Comando sensível ou de Gate crítico exige aprovação humana.",
            }

    segments = _split_chain(cmd)
    if segments and all(_is_safe_segment(seg) for seg in segments):
        return {
            "decision": "allow",
            "reason": "Comando seguro e reversível dentro do escopo aprovado.",
            "permissionOverrides": [f"command({cmd})"],
        }

    return {
        "decision": "ask",
        "reason": "Comando fora da lista segura padrão exige confirmação.",
    }


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        print(json.dumps({"decision": "ask", "reason": "Payload inválido no hook."}))
        return 0

    tool_call = payload.get("toolCall") or {}
    if tool_call.get("name") != "run_command":
        print(json.dumps({"decision": "ask"}))
        return 0

    args = tool_call.get("args") or {}
    command_line = args.get("CommandLine") or args.get("command") or ""
    result = evaluate_command(str(command_line))
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

