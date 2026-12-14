#!/usr/bin/env python3
"""Ticket-hygiene hook for Claude Code (PreToolUse on Bash).

Part of the Agentic Product Definition kit. Rules: .claude/skills/ticket-hygiene/SKILL.md.

Blocks, before Claude runs them:
1. `gh issue close N` unless: a comment starting **Closing check** exists; the issue has no
   unticked box; every "Part of #N" PR is merged or closed and named in the latest closing
   check; and that closing check has no unticked box.
2. `gh pr create|edit` whose body says Closes/Fixes/Resolves #N (PRs say "Part of #N").
3. `gh pr create|edit` whose body lacks a required section: Follow-ups always; Assumptions and
   Docs too when the PR changes code (any file outside docs/ that isn't Markdown).

Everything else is allowed. If GitHub can't be reached, a close is allowed with a warning;
if this script itself fails, the command is allowed (it must never stall work).

Standard library only; runs on Python 3.9+ (no 3.10+ syntax).
"""

import collections
import json
import os
import re
import shlex
import subprocess
import sys

Verdict = collections.namedtuple("Verdict", ["action", "message"])  # action: allow | block | warn
# body: issue text; closing_comments: comments starting with the marker, oldest first;
# part_of_prs: (number, state) for PRs whose body says "Part of #N"; state OPEN | MERGED | CLOSED.
IssueFacts = collections.namedtuple("IssueFacts", ["body", "closing_comments", "part_of_prs"])

ALLOW = Verdict("allow", "")
SKILL = " (skill: .claude/skills/ticket-hygiene/SKILL.md)"
MSG_CLOSE = "Do the ticket-hygiene closing check first." + SKILL
MSG_AUTOCLOSE = "Use 'Part of #N'; tickets are closed by hand after the closing check." + SKILL
SECTION_HELP = {
    "Assumptions": "Assumptions: each product choice and the product definition section that now says it, or 'None'",
    "Docs": "Docs: one line each for the product definition, decisions and design spec, with a reason for every 'no'",
    "Follow-ups": "Add a Follow-ups section (each item → #N or 'no ticket because …', or 'None')",
}

MARKER = "**Closing check**"
AUTOCLOSE_RE = re.compile(
    r"\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\b:?\s+"
    r"(?:(?:[\w.-]+/[\w.-]+)?#\d+|https?://github\.com/[^\s/]+/[^\s/]+/issues/\d+)",
    re.IGNORECASE,
)
HEADING_RE = re.compile(r"^\s*#{1,6}\s")
UNTICKED_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+\[ \]\s*(.*)$", re.MULTILINE)
HEREDOC_RE = re.compile(r"<<-?\s*(['\"]?)([A-Za-z_]\w*)\1")
ISSUE_URL_RE = re.compile(r"https?://github\.com/([^/\s]+/[^/\s]+)/issues/(\d+)")
SEPARATOR_CHARS = set(";&|\n()")
PUNCTUATION = "();<>|&\n"

# Flags that take a value, so their value isn't the issue or PR number.
CLOSE_VALUE_FLAGS = {"-c", "--comment", "-r", "--reason", "-R", "--repo", "--duplicate-of"}
PR_EDIT_VALUE_FLAGS = {
    "-t", "--title", "-b", "--body", "-F", "--body-file", "-B", "--base", "-m", "--milestone",
    "-R", "--repo", "--add-label", "--remove-label", "--add-reviewer", "--remove-reviewer",
    "--add-assignee", "--remove-assignee", "--add-project", "--remove-project",
}


# --- reading the shell command ----------------------------------------------


def strip_heredocs(command):
    """Remove heredoc bodies (they'd confuse the tokenizer, e.g. an apostrophe in a PR body)."""
    lines = command.split("\n")
    kept = []
    i = 0
    while i < len(lines):
        line = lines[i]
        kept.append(line)
        i += 1
        if "<<<" in line:
            continue
        for match in HEREDOC_RE.finditer(line):
            delimiter = match.group(2)
            while i < len(lines) and lines[i].strip() != delimiter:
                i += 1
            i += 1  # skip the delimiter line itself
    return "\n".join(kept)


def simple_commands(command):
    """Split a shell command line into simple commands (lists of words). Raises ValueError if unparseable."""
    text = strip_heredocs(command).replace("\\\n", " ")
    lexer = shlex.shlex(text, posix=True, punctuation_chars=PUNCTUATION)
    lexer.whitespace = " \t\r"
    lexer.whitespace_split = True
    lexer.commenters = ""
    segments = [[]]
    for token in lexer:
        if token and set(token) <= set(PUNCTUATION) and set(token) & SEPARATOR_CHARS:
            segments.append([])
        else:
            segments[-1].append(token)
    return [segment for segment in segments if segment]


def gh_args(words):
    """If the words run gh, return its arguments (after env assignments and the gh path); else None."""
    i = 0
    while i < len(words) and re.match(r"^[A-Za-z_]\w*=", words[i]):
        i += 1
    if i < len(words) and os.path.basename(words[i]) == "gh":
        return words[i + 1:]
    return None


def flag_value(args, i, names):
    """If args[i] is one of the flags `names` (as `--x v` or `--x=v`), return (value, next index)."""
    word = args[i]
    for name in names:
        if word == name:
            return (args[i + 1] if i + 1 < len(args) else ""), i + 2
        if name.startswith("--") and word.startswith(name + "="):
            return word[len(name) + 1:], i + 1
    return None


def find_flag(args, names):
    """The value of the first of `names` in args, or None."""
    for i in range(len(args)):
        found = flag_value(args, i, names)
        if found:
            return found[0]
    return None


def first_positional(args, value_flags):
    """The first argument that is neither a flag nor a flag's value, or None."""
    i = 0
    while i < len(args):
        word = args[i]
        if word.startswith("-"):
            i += 2 if (word in value_flags and "=" not in word) else 1
            continue
        return word
    return None


def subcommand(args):
    """Return (pair, rest) where pair is e.g. ('issue', 'close'); skips a leading -R/--repo."""
    words = list(args)
    leading = []
    while words and words[0].startswith("-"):
        found = flag_value(words, 0, ["-R", "--repo"])
        if not found:
            break
        leading += words[: found[1]]
        words = words[found[1]:]
    if len(words) < 2:
        return None, []
    return (words[0], words[1]), leading + words[2:]


# --- the rules -----------------------------------------------------------------


def unticked(text):
    """The texts of unticked task-list items (`- [ ] x`, `* [ ] x`, `1. [ ] x`)."""
    return [match.group(1).strip() for match in UNTICKED_RE.finditer(text or "")]


def is_code_change(files):
    """True if any changed file is outside docs/ and not Markdown; unknown (None) counts as code."""
    if files is None:
        return True
    return any(not (path.startswith("docs/") or path.lower().endswith(".md")) for path in files)


def has_section(body, name):
    """True if the body has a `## name` heading with at least one non-blank line before the next heading.
    HTML comments (a template's hints) don't count as content."""
    lines = re.sub(r"<!--.*?-->", "", body, flags=re.DOTALL).split("\n")
    heading = re.compile(r"^\s*##\s+" + re.escape(name) + r"\s*$", re.IGNORECASE)
    for i, line in enumerate(lines):
        if heading.match(line):
            for following in lines[i + 1:]:
                if HEADING_RE.match(following):
                    break
                if following.strip():
                    return True
    return False


def short(items):
    shown = "; ".join("'%s'" % item[:60] for item in items[:3])
    return shown + ("; …" if len(items) > 3 else "")


def check_close(rest, cwd, github):
    issue, repo, comment = None, None, None
    i = 0
    while i < len(rest):
        word = rest[i]
        if word.startswith("-"):
            for names, slot in ((["-R", "--repo"], "repo"), (["-c", "--comment"], "comment")):
                found = flag_value(rest, i, names)
                if found:
                    if slot == "repo":
                        repo = found[0]
                    else:
                        comment = found[0]
                    i = found[1]
                    break
            else:
                i += 2 if word in CLOSE_VALUE_FLAGS else 1
            continue
        if issue is None:
            issue = word
        i += 1
    if issue is None:
        return ALLOW  # gh will ask or complain
    url = ISSUE_URL_RE.search(issue)
    if url:
        repo, issue = url.group(1), url.group(2)
    issue = issue.lstrip("#")

    facts = github.issue_facts(issue, repo, cwd)
    if facts is None:
        return Verdict(
            "warn",
            "ticket-hygiene: couldn't reach GitHub to check #%s before closing, so the close was "
            "allowed. Check it in the end-of-session sweep." % issue,
        )
    checks = list(facts.closing_comments)
    if comment is not None and comment.lstrip().startswith(MARKER):
        checks.append(comment)  # posted with the close, so it is the latest
    if not checks:
        return Verdict("block", MSG_CLOSE)
    latest = checks[-1]

    open_boxes = unticked(facts.body)
    if open_boxes:
        return Verdict("block", "#%s still has unticked boxes: %s. Tick each, or move it to another "
                       "ticket and tick it with '→ moved to #N'.%s" % (issue, short(open_boxes), SKILL))
    still_open = ["#%d" % number for number, state in facts.part_of_prs if state == "OPEN"]
    if still_open:
        return Verdict("block", "PRs that are part of #%s are still open: %s. Merge or close them first.%s"
                       % (issue, ", ".join(still_open), SKILL))
    unnamed = ["#%d" % number for number, _ in facts.part_of_prs
               if not re.search(r"#%d(?!\d)" % number, latest)]
    if unnamed:
        return Verdict("block", "The closing check doesn't mention %s (part of #%s). Name every PR in "
                       "it, with a line on its Docs section.%s" % (", ".join(unnamed), issue, SKILL))
    check_boxes = unticked(latest)
    if check_boxes:
        return Verdict("block", "The closing check still has unticked boxes: %s. Finish them first.%s"
                       % (short(check_boxes), SKILL))
    return ALLOW


def pr_body(rest, command, cwd):
    """The PR body text the command supplies, or None if it supplies none ("" means allow)."""
    i = 0
    while i < len(rest):
        found = flag_value(rest, i, ["-b", "--body"])
        if found:
            return command if "$(" in found[0] or "`" in found[0] else found[0]
        found = flag_value(rest, i, ["-F", "--body-file"])
        if found:
            if found[0] == "-":
                return command
            path = os.path.join(cwd, os.path.expanduser(found[0]))
            try:
                with open(path, encoding="utf-8") as handle:
                    return handle.read()
            except OSError:
                return ""  # gh reports the missing file itself
        i += 1
    return None


def check_pr(verb, rest, command, cwd, github):
    body = pr_body(rest, command, cwd)
    if body is None and verb == "edit":
        return ALLOW  # not changing the description
    if body == "":
        return ALLOW
    if body and AUTOCLOSE_RE.search(body):
        return Verdict("block", MSG_AUTOCLOSE)
    pr_ref = first_positional(rest, PR_EDIT_VALUE_FLAGS) if verb == "edit" else None
    files = github.changed_files(verb, pr_ref, find_flag(rest, ["-B", "--base"]),
                                 find_flag(rest, ["-H", "--head"]), cwd)
    required = ["Assumptions", "Docs", "Follow-ups"] if is_code_change(files) else ["Follow-ups"]
    missing = [name for name in required if not has_section(body or "", name)]
    if missing:
        kind = "changes code, so it needs" if len(required) == 3 else "needs"
        return Verdict("block", "This PR %s these sections, each with content; missing: %s. %s.%s"
                       % (kind, ", ".join(missing), "; ".join(SECTION_HELP[name] for name in missing), SKILL))
    return ALLOW


def decide(command, cwd, github):
    """Decide what to do with a Bash command. `github` answers issue_facts() and changed_files()."""
    if "gh" not in command:
        return ALLOW
    try:
        commands = simple_commands(command)
    except ValueError:
        return ALLOW  # unbalanced quotes etc.: the shell will complain itself
    warning = None
    for words in commands:
        args = gh_args(words)
        if args is None:
            continue
        pair, rest = subcommand(args)
        if pair == ("issue", "close"):
            verdict = check_close(rest, cwd, github)
        elif pair in (("pr", "create"), ("pr", "edit")):
            verdict = check_pr(pair[1], rest, command, cwd, github)
        else:
            continue
        if verdict.action == "block":
            return verdict
        if verdict.action == "warn":
            warning = verdict
    return warning or ALLOW


# --- talking to GitHub and git ------------------------------------------------


def run(args, cwd):
    """stdout of a command, or None if it can't run or fails."""
    try:
        result = subprocess.run(args, cwd=cwd or None, capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.SubprocessError):
        return None
    return result.stdout if result.returncode == 0 else None


class GitHub:
    def issue_facts(self, issue, repo, cwd):
        base = "repos/%s/issues/%s" % (repo or "{owner}/{repo}", issue)
        body = run(["gh", "api", base, "--jq", ".body // \"\""], cwd)
        marker = r'^\\s*\\*\\*Closing check\\*\\*'  # jq string: regex backslashes doubled
        comments = run(["gh", "api", base + "/comments", "--paginate", "--jq",
                        '.[] | select(.body | test("%s")) | .body | @json' % marker], cwd)
        search = ["gh", "pr", "list", "--state", "all", "--limit", "100",
                  "--search", '"Part of #%s" in:body' % issue, "--json", "number,state,body"]
        if repo:
            search += ["-R", repo]
        prs = run(search, cwd)
        if body is None or comments is None or prs is None:
            return None
        part_of = re.compile(r"Part of #%s(?!\d)" % re.escape(issue), re.IGNORECASE)
        return IssueFacts(
            body=body,
            closing_comments=[json.loads(line) for line in comments.splitlines() if line.strip()],
            part_of_prs=[(pr["number"], pr["state"]) for pr in json.loads(prs or "[]")
                         if part_of.search(pr.get("body") or "")],
        )

    def changed_files(self, verb, pr_ref, base, head, cwd):
        if verb == "create":
            out = run(["git", "diff", "--name-only", "%s...%s" % (base or "origin/main", head or "HEAD")], cwd)
        else:
            out = run(["gh", "pr", "view"] + ([pr_ref] if pr_ref else []) +
                      ["--json", "files", "--jq", ".files[].path"], cwd)
        if out is None:
            return None
        return [line for line in out.splitlines() if line.strip()]


def main():
    try:
        payload = json.load(sys.stdin)
        if payload.get("tool_name") != "Bash":
            return 0
        command = (payload.get("tool_input") or {}).get("command") or ""
        cwd = payload.get("cwd") or os.getcwd()
        verdict = decide(command, cwd, GitHub())
    except Exception as error:  # never stall work because of this hook
        print(json.dumps({"systemMessage": "ticket-hygiene hook skipped: %s" % error}))
        return 0
    if verdict.action == "block":
        print(verdict.message, file=sys.stderr)
        return 2
    if verdict.action == "warn":
        print(json.dumps({"systemMessage": verdict.message}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
