#!/usr/bin/env python3
"""Finds the pieces of work in a git history that make good interview stories.

    python3 find_work.py [folder ...] [--since "2 years ago"] [--author you@example.com] [--top 10] [--json]

A folder is one repo, or a folder with repos in it. Only commits of the person are read (git's own user.name and user.email, or --author).
It runs `git log` and nothing else that matters: it changes no file, sends nothing and needs only git and Python 3.8 or newer.
"""
import argparse
import collections
import datetime as dt
import json
import math
import os
import re
import subprocess
import sys

QUESTIONS = {
    "mistake": "Tell me about a time you made a mistake.",
    "bug": "Tell me about the hardest bug you've fixed.",
    "better": "Tell me about something you made better. How do you know?",
    "decision": "Tell me about a technical decision you had to make.",
    "users": "Tell me about a time a customer had a problem.",
    "risk": "Tell me about a risk that you found before it hurt.",
    "pressure": "Tell me about a time you worked under pressure.",
    "simpler": "Tell me about a time you made something simpler.",
    "built": "What are you most proud of?",
    "initiative": "Tell me about a time you did something that nobody asked for.",
    "people": "Tell me about a time you worked with others.",
    "long": "Tell me about something that took longer than you thought.",
}
SIGNS = {
    "mistake": r"^revert\b|\bthis reverts commit\b|\bhot ?fix|(?<!no )(?<!any )(?<!a )\bregression (?:in|from|since|introduced|caused)\b|\bregressed\b|\bbroke\b|\bbroken by\b|\boops\b|\bmy (?:fault|mistake|bad)\b|\bi (?:missed|forgot|assumed)\b|\bwas introduced (?:in|by)\b",
    "bug": r"\broot cause|\bturn(?:s|ed) out\b|\brace condition|\bdead ?lock|\bmemory leak|\bleak(?:ed|s|ing)?\b|\bflak(?:y|iness)\b|\bintermittent|\boff[- ]by[- ]one\b|\bsegfault|\bstack overflow\b|\bcorrupt(?:ed|ion|s)?\b|\btime ?zone\b|\bdouble[- ](?:count|charg|send|free)|\bonly (?:happen|fail)s?\b|\bhang(?:s|ing)?\b|\bcrash(?:es|ed|ing)? (?:when|on|if|after|at|with|in|because)\b",
    "better": r"\bfaster\b|\bslow(?:er|ness)?\b|\bspeed(?:s|ed)?\b|\blatency\b|\bperf(?:ormance)?\b|\boptimi[sz]|\bthroughput\b|\bn\+1\b|\bmemory (?:use|usage)\b|\bbundle size\b|\bcold start|\bload time\b",
    "decision": r"\bmigrat(?:e|es|ed|ion|ing)\b|\brewr(?:ite|ote|itten)\b|\breplace[sd]? .{2,60} (?:with|by)\b|\bswitch(?:ed|es)? (?:from|to|over)\b|\bport(?:ed)? (?:to|from)\b|\bmove[sd]? .{0,40}(?:from|to|off|out of) \b|\binstead of\b|\bdrop(?:s|ped)? (?:support|the)\b|\btrade-?offs?\b|\bwe chose\b|\brather than\b",
    "users": r"\b(?:customers?|users?|clients?|people) (?:report|could|couldn|can't|cannot|saw|see\b|lost|got|had|were|complain|call|wrote)|\bsupport tickets?\b|\bcomplain|\boutage\b|\bincident\b|\bdown ?time\b|\bpost ?mortem\b|\bsev[- ]?[0-4]\b|\bon[- ]call\b",
    "risk": r"\bsecurity\b|\bvulnerab|\bcve-\d|\bxss\b|\binjection\b|\bcsrf\b|\bssrf\b|\bleaked? (?:key|secret|token)|\bdata loss\b|\bescap(?:e|ing) (?:user|html|input)|\brate[- ]limit|\bbackup|\bpermission check",
    "initiative": r"\b(?:add|set up|introduce|write|document)[a-z]* .{0,40}\b(?:ci|pipeline|pre-commit|linter|runbook|onboarding|dashboard|alert(?:s|ing)?|monitoring|test suite|checklist|playbook|style guide)\b",
    "people": r"\bas suggested\b|\bsuggested by\b|\bfeedback from\b|\bafter (?:the )?review\b|\breview comments?\b|\bper (?:our )?discussion\b|\breported by\b|\brequested by\b|\bthanks to\b|\bpair(?:ed|ing) with\b",
}
SIGNS = {k: re.compile(v, re.I | re.M) for k, v in SIGNS.items()}
WEIGHT = {"mistake": 2.4, "bug": 2.2, "better": 1.8, "decision": 2.0, "users": 1.8, "risk": 1.8, "pressure": 0.9, "simpler": 1.0, "built": 1.2, "initiative": 1.0, "people": 0.6, "long": 0.8}

UNIT = r"%|x\b|×|ms\b|s\b|secs?\b|seconds?\b|mins?\b|minutes?\b|hours?\b|hrs?\b|days?\b|weeks?\b|[KMG]i?B\b|kb\b|bytes\b|requests?\b|req/s\b|rps\b|qps\b|users?\b|customers?\b|rows?\b|records?\b|quer(?:y|ies)\b|errors?\b|tests?\b|lines?\b|files?\b|times\b|tickets?\b|orders?\b"
AMOUNT = re.compile(rf"(?<![\w.#/-])\$?\d[\d,]*(?:\.\d+)?\s?(?:k|m|million|thousand)?\s?(?:{UNIT})|\bfrom \$?\d[\d,.]*\s?\w{{0,8}} (?:down |up )?to \$?\d[\d,.]*\s?\w{{0,8}}|\$\d[\d,]*(?:\.\d+)?", re.I)
CHANGE = re.compile(r"\bfrom \S+(?: \S+){0,2} (?:down |up )?to \S*\d|\d\S*(?: \w+)? ?(?:->|→|=>) ?\S*\d|\b(?:instead of|down to|up to|was|were) \S*\d", re.I)
DULL = re.compile(r"^(?:merge\b|bump\b|release\b|v?\d+\.\d+|chore\(release\)|chore\(deps|wip\b|\.+$|initial commit$|update (?:the )?(?:readme|deps|dependenc|changelog|lock ?file)|lint\b|format(?:ting)?\b|prettier\b|typos?\b|fix typos?\b|version \d|changelog\b)", re.I)
NOISE = re.compile(r"(?:^|/)(?:package-lock\.json|yarn\.lock|pnpm-lock\.yaml|poetry\.lock|uv\.lock|Cargo\.lock|Gemfile\.lock|composer\.lock|go\.sum|Podfile\.lock)$|(?:^|/)(?:node_modules|vendor|dist|build|\.next|out|coverage|__snapshots__|third_party|generated)/|\.(?:min\.js|min\.css|map|snap|png|jpe?g|gif|webp|ico|svg|pdf|mp4|mov|mp3|wav|woff2?|ttf|zip|gz|lock)$", re.I)
AI = re.compile(r"\b(?:claude|anthropic|copilot|cursor(?:agent)?|codex|openai|chatgpt|gemini|devin|aider|windsurf|amp|jules|sweep)\b", re.I)
ROBOT = re.compile(r"\[bot\]|\bbot\b|dependabot|renovate|github-actions", re.I)
TRAILER = re.compile(r"^(?:signed-off-by|co-authored-by|change-id|reviewed-by|reviewed-on|tested-by|acked-by|cc|link|see-also|generated[- ]by|assisted-by|claude-session)\b.*$|^.{0,4}generated with .*$", re.I | re.M)
TICKET = re.compile(r"\b[A-Z][A-Z0-9]{1,9}-\d{1,6}\b|(?:fix(?:es|ed)?|close[sd]?|resolve[sd]?|refs?|re|part of|see|for)\s*:?\s+#\d+", re.I)
TYPES = set("feat feature fix fixes fixed chore docs test tests refactor style perf build revert wip hotfix release update misc cleanup ci note".split())
NO_TICKET = re.compile(r"^(?:GPT|UTF|SHA|ISO|HTTPS?|RFC|MP|AES|RSA|PEP|ES|TLS|MD|IPV|WCAG|CVE|CWE|BASE|WIN|IOS|MACOS|PY|JDK|GTM|UTC|GMT|COVID|FIPS|H|X|A|B|V)-")
SMALL = set("about above after again also always because been before being both code commit could does doing done each even every file files first from have having here into just like made make makes many more most much must need needs never only other over really same should since some still such than that their them then there these they thing this those through time under until used uses using very want well were what when where which while will with without work works would your fix fixes fixed add adds added update updates updated remove removes removed change changes changed feat chore refactor test tests docs style move moves moved support better instead improve improves new now not and for the use".split())


def git(repo, *args):
    env = dict(os.environ, GIT_OPTIONAL_LOCKS="0", GIT_PAGER="cat", LC_ALL="C.UTF-8")
    r = subprocess.run(["git", "-C", repo, "-c", "core.quotepath=off", "-c", "log.showSignature=false", *args], capture_output=True, env=env)
    return r.stdout.decode("utf-8", "replace") if r.returncode == 0 else ""


def repos_in(folder):
    folder = os.path.abspath(os.path.expanduser(folder))
    top = git(folder, "rev-parse", "--show-toplevel").strip() if os.path.isdir(folder) else ""
    if top:
        return [top]
    found = []
    for base, dirs, _ in os.walk(folder):
        depth = base[len(folder):].count(os.sep)
        if os.path.exists(os.path.join(base, ".git")):
            found.append(base)
            dirs[:] = []
            continue
        dirs[:] = [] if depth >= 3 else sorted(d for d in dirs if not d.startswith(".") and d not in ("node_modules", "Library", "venv"))
    return found


def people(repo):
    """Everybody who wrote a commit here, with the number of commits."""
    out = collections.Counter()
    for line in git(repo, "shortlog", "-sne", "HEAD").splitlines():
        m = re.match(r"\s*(\d+)\s+(.*?) <([^>]*)>", line)
        if m:
            out[(m[2], m[3])] += int(m[1])
    return out


def me(repo, wanted):
    everybody = people(repo)
    if wanted:
        return {p for p in everybody if any(w.lower() in f"{p[0]} <{p[1]}>".lower() for w in wanted)}, everybody
    mail, name = git(repo, "config", "user.email").strip().lower(), git(repo, "config", "user.name").strip().lower()
    login = git(repo, "config", "github.user").strip().lower()
    mine = {p for p in everybody if (mail and p[1].lower() == mail) or (name and p[0].lower() == name) or (login and re.search(rf"(?:^|\+){re.escape(login)}@users\.noreply", p[1].lower()))}
    names = {p[0].lower() for p in mine if " " in p[0]}
    return mine | {p for p in everybody if p[0].lower() in names}, everybody


def commits_of(repo, mine, since):
    who = [f"--author=<{re.escape(mail)}>" if mail else f"--author={re.escape(name)}" for name, mail in sorted(mine)]
    raw = git(repo, "log", "HEAD", "--no-merges", "--extended-regexp", *who, f"--since={since}", "-n", "6000", "--numstat", "--no-renames", "--format=%x1e%H%x1f%aI%x1f%s%x1f%b%x1d")
    out = []
    for block in raw.split("\x1e")[1:]:
        head, _, stat = block.partition("\x1d")
        sha, when, subject, body = (head.split("\x1f") + ["", "", ""])[:4]
        files = {}
        for line in stat.splitlines():
            p = line.split("\t")
            if len(p) == 3 and not NOISE.search(p[2]):
                files[p[2]] = (int(p[0]) if p[0].isdigit() else 0, int(p[1]) if p[1].isdigit() else 0)
        helpers = re.findall(r"^(?:co-authored-by|generated[- ]by|assisted-by):?\s*(.+)$", body, re.I | re.M) + re.findall(r"^.{0,4}generated with (.+)$", body, re.I | re.M)
        own = TRAILER.sub("", body).strip()
        out.append({"repo": repo, "sha": sha, "when": dt.datetime.fromisoformat(when.replace("Z", "+00:00")), "subject": subject.strip(), "body": own, "files": files,
                    "ai": any(AI.search(h) for h in helpers), "with": [h for h in helpers if not AI.search(h) and not ROBOT.search(h)]})
    return out


def words_of(commit):
    text = re.sub(r"^\w+(?:\([^)]*\))?!?:\s*", "", commit["subject"])
    return {w for w in re.findall(r"[a-z][a-z0-9_]{3,}", text.lower()) if w not in SMALL}


def dull(commit):
    return not commit["files"] or (DULL.search(commit["subject"]) and len(commit["body"]) < 80)


def group(commits):
    """Commits that belong to one piece of work: a revert and its victim, the same ticket, or the same files and words within some days."""
    commits = sorted(commits, key=lambda c: c["when"])
    parent = list(range(len(commits)))
    size, first, last = [1] * len(commits), [c["when"] for c in commits], [c["when"] for c in commits]

    def top(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def join(a, b, strong):
        a, b = top(a), top(b)
        if a == b:
            return
        span = max(last[a], last[b]) - min(first[a], first[b])
        if not strong and (size[a] + size[b] > 20 or span.days > 30):
            return
        parent[b] = a
        size[a] += size[b]
        first[a], last[a] = min(first[a], first[b]), max(last[a], last[b])

    by_sha = {c["sha"]: i for i, c in enumerate(commits)}
    by_subject, by_ticket, by_start = {}, {}, {}
    for i, c in enumerate(commits):
        text = f'{c["subject"]}\n{c["body"]}'
        for sha in re.findall(r"\b[0-9a-f]{7,40}\b", text):
            hits = [j for full, j in by_sha.items() if full.startswith(sha) and j != i]
            if len(hits) == 1:
                join(hits[0], i, True)
        m = re.match(r'revert:?\s+"?(.+?)"?$', c["subject"], re.I)
        if m and m[1].lower() in by_subject:
            join(by_subject[m[1].lower()], i, True)
        by_subject[c["subject"].lower()] = i
        for t in {re.sub(r"^\D+(?=#)", "", t.group().upper()) for t in TICKET.finditer(text) if not NO_TICKET.match(t.group())}:
            if t in by_ticket and (c["when"] - commits[by_ticket[t]]["when"]).days < 120:
                join(by_ticket[t], i, True)
            by_ticket[t] = i
    for i, c in enumerate(commits):
        m = re.match(r"([^:,(]{4,40}|\w+\([^)]{2,30}\))!?[:,(] ?\S", c["subject"])
        start = m[1].lower().strip() if m else ""
        if start and start not in TYPES:
            if start in by_start and (c["when"] - commits[by_start[start]]["when"]).days < 8:
                join(by_start[start], i, False)
            by_start[start] = i
    # A file or a word that stands in very many commits (a changelog, the name of the app) says nothing about what belongs together.
    said = [words_of(c) for c in commits]
    common = max(6, len(commits) // 40)
    often = {f for f, n in collections.Counter(f for c in commits for f in c["files"]).items() if n > common}
    usual = {w for w, n in collections.Counter(w for s in said for w in s).items() if n > common}
    kept = [{f for f in c["files"] if f not in often and not f.lower().endswith((".md", ".txt", ".rst"))} for c in commits]
    said = [s - usual for s in said]
    for i in range(len(commits)):
        for j in range(i - 1, max(-1, i - 60), -1):
            days = (commits[i]["when"] - commits[j]["when"]).total_seconds() / 86400
            if days > 7:
                break
            shared = kept[i] & kept[j]
            if shared and (said[i] & said[j] or days < 2 and len(shared) >= 0.5 * max(len(kept[i]), len(kept[j]))):
                join(j, i, False)
    out = collections.defaultdict(list)
    for i, c in enumerate(commits):
        out[top(i)].append(c)
    return list(out.values())


END = re.compile(r"[.!?](?=\s)|\n\s*\n|\n(?=\s*(?:[-*•]|\d+[.)])\s)")


def sentence_with(text, m):
    a = max([e.end() for e in END.finditer(text, 0, m.start())] or [0])
    end = END.search(text, m.end())
    s = " ".join(text[a:end.start() if end else len(text)].split()).lstrip("-*• ")
    if len(s) > 170:
        at = s.find(" ".join(m.group().split()))
        s = ("..." if at > 80 else "") + s[max(0, at - 80):at + 85].strip() + "..."
    return s


def look(work, usual, started):
    """What a piece of work can be told as, with the words that say so."""
    fits, says, numbers, seen = {}, [], [], set()
    for c in work:
        text = c["subject"] + (". " if c["subject"][-1:].isalnum() else " ") + c["body"]
        for kind, sign in SIGNS.items():
            m = sign.search(text)
            if m:
                fits.setdefault(kind, c["sha"][:7])
                s = sentence_with(text, m)
                if s and s not in seen:
                    seen.add(s)
                    says.append({"sha": c["sha"][:7], "fits": kind, "text": s})
        for m in AMOUNT.finditer(text):
            s = sentence_with(text, m)
            if all(n["text"] != s for n in numbers):
                numbers.append({"sha": c["sha"][:7], "text": s, "worth": 3 * bool(CHANGE.search(s)) + bool(re.search(r"%|\d\s?x\b|\d ?ms\b", s))})
    if any(n["worth"] >= 3 for n in numbers):
        fits.setdefault("better", next(n["sha"] for n in numbers if n["worth"] >= 3))
    plus, minus = sum(a for c in work for a, _ in c["files"].values()), sum(b for c in work for _, b in c["files"].values())
    files = collections.Counter(f for c in work for f in c["files"])
    a, b = min(c["when"] for c in work), max(c["when"] for c in work)
    days = (b - a).days + 1
    if minus - plus > 400 and minus > 2 * plus:
        fits.setdefault("simpler", "")
    if len(work) >= 6 and days <= 3 and len(work) / days > 2.5 * usual:
        fits.setdefault("pressure", "")
    if days >= 42 and len(work) >= 6:
        fits.setdefault("long", "")
    new = [f for f in files if started.get(f, ("", ""))[0] in {c["sha"] for c in work}]
    if plus > 600 and len(new) >= 5 and len(new) >= 0.5 * len(files):
        fits.setdefault("built", "")
    helpers = sorted({h.split("<")[0].strip() for c in work for h in c["with"]})
    if helpers:
        fits.setdefault("people", "")
    body = sum(len(c["body"].split()) for c in work)
    age = (dt.datetime.now(dt.timezone.utc) - b).days / 30
    score = min(3, body / 60) + (2.5 if any(n["worth"] for n in numbers) else 0.8 if numbers else 0) + sum(sorted((WEIGHT[k] for k in fits), reverse=True)[:3]) + min(1.5, math.log2(len(work) + 1) / 2) + min(1.5, math.log10(plus + minus + 1) / 2) - min(2, 0.04 * age)
    best = max(work, key=lambda c: (not DULL.search(c["subject"]), len(c["body"]) + 8 * sum(bool(s.search(c["subject"])) for s in SIGNS.values()), sum(sum(x) for x in c["files"].values())))
    key = sorted(work, key=lambda c: (-len(c["body"]), -sum(sum(x) for x in c["files"].values())))[:5]
    areas = collections.Counter("/".join(f.split("/")[:2]) if "/" in f else f for c in work for f in c["files"])
    return {"title": best["subject"], "repo": os.path.basename(work[0]["repo"]), "path": work[0]["repo"], "from": a.date().isoformat(), "to": b.date().isoformat(), "days": days, "commits": len(work), "added": plus, "removed": minus,
            "files": len(files), "areas": [x for x, _ in areas.most_common(3)], "fits": sorted(fits, key=lambda k: -WEIGHT[k]), "says": says[:5], "numbers": [{k: v for k, v in n.items() if k != "worth"} for n in sorted(numbers, key=lambda n: -n["worth"])[:5]], "with": helpers[:4],
            "ai_commits": sum(c["ai"] for c in work), "read": [c["sha"][:7] for c in key], "score": round(score, 1)}


def first_seen(repo):
    """The commit that made each file, to see what a person started and what they took over."""
    out, sha = {}, ""
    for line in git(repo, "log", "HEAD", "--diff-filter=A", "--no-renames", "--name-only", "--format=%x1e%H", "-n", "20000").splitlines():
        if line.startswith("\x1e"):
            sha = line[1:]
        elif line:
            out[line] = (sha, "")
    return out


def pick(found, top):
    """The best ones first, but not five answers to the same question."""
    left, out, used = sorted(found, key=lambda w: -w["score"]), [], collections.Counter()
    while left and len(out) < top:
        w = max(left, key=lambda x: x["score"] - 1.6 * min((used[k] for k in x["fits"]), default=1) - 0.5 * sum(used[k] for k in x["fits"][:1]))
        left.remove(w)
        used.update(w["fits"][:2])
        out.append(w)
    return out


def main():
    p = argparse.ArgumentParser(description="Finds the pieces of work in a git history that make good interview stories.")
    p.add_argument("folder", nargs="*", default=["."])
    p.add_argument("--since", default="2 years ago")
    p.add_argument("--author", action="append", default=[], help="a part of your name or mail address, more than once if you have several")
    p.add_argument("--top", type=int, default=10)
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    repos = [r for f in a.folder for r in repos_in(f)]
    if not repos:
        print("NO REPO: there is no git repository in " + ", ".join(a.folder))
        return 2
    found, total, ai, left_out, notes = [], 0, 0, collections.Counter(), []
    for repo in repos:
        mine, everybody = me(repo, a.author)
        if not mine:
            left_out.update({f"{n} <{m}>": k for (n, m), k in everybody.items()})
            continue
        if os.path.exists(os.path.join(git(repo, "rev-parse", "--absolute-git-dir").strip(), "shallow")):
            notes.append(f"{os.path.basename(repo)} is a shallow clone, so most of its history is missing here. `git fetch --unshallow` gets it.")
        commits = commits_of(repo, mine, a.since)
        total += len(commits)
        ai += sum(c["ai"] for c in commits)
        good = [c for c in commits if not dull(c)]
        if not good:
            continue
        active = len({c["when"].date() for c in good})
        started = first_seen(repo)
        found += [look(w, len(good) / max(1, active), started) for w in group(good)]
    if not total:
        print("NOT FOUND: no commit since " + a.since + " by you. Which of these is you? Run it again with --author.")
        for who, n in left_out.most_common(12):
            print(f"  {n:5} commits  {who}")
        return 3
    chosen = pick(found, a.top)
    if a.json:
        print(json.dumps({"commits": total, "ai_commits": ai, "repos": len(repos), "pieces": len(found), "notes": notes, "questions": QUESTIONS, "work": chosen}, indent=1, ensure_ascii=False))
        return 0
    print(f"{total} commits by you since {a.since}, in {len(repos)} repo{'s' if len(repos) > 1 else ''}: {len(found)} pieces of work. The {len(chosen)} that make the best stories:")
    if ai:
        print(f"{ai} of the {total} commits name an AI as a co-author.")
    for n in notes:
        print("NOTE: " + n)
    for i, w in enumerate(chosen, 1):
        size = f"{w['commits']} commit{'s' if w['commits'] > 1 else ''} in {w['days']} day{'s' if w['days'] > 1 else ''}, +{w['added']} -{w['removed']} lines, {w['files']} file{'s' if w['files'] > 1 else ''}"
        print(f"\n{i}. {w['title']}\n   {w['repo']}, {w['from']} to {w['to']}: {size} ({', '.join(w['areas'])})")
        print("   answers: " + " / ".join(QUESTIONS[k] for k in w["fits"][:3]) if w["fits"] else "   answers: nothing in the messages says it, look at the code")
        for s in w["says"][:3]:
            print(f"   {s['sha']} says: {s['text']}")
        for s in w["numbers"][:3]:
            print(f"   {s['sha']} number: {s['text']}")
        if w["with"]:
            print("   with: " + ", ".join(w["with"]))
        if w["ai_commits"]:
            print(f"   {w['ai_commits']} of these commits name an AI as a co-author")
        print("   read: " + " ".join(w["read"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
