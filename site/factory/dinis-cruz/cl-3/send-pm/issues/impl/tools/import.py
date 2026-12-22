#!/usr/bin/env python3
"""Import the Send draft issues into a GitHub repository, by REST (gh api) only.

Default is a dry run: it reads ../draft.json, labels.json, milestones.json and ../../parity.json,
prints every call it would make, and calls nothing. With --apply it makes the calls with `gh api`,
using the session's own GitHub access (no token is read or written by this script).

  python3 tools/import.py                                  # dry run (default)
  python3 tools/import.py --apply --repo OWNER/NAME        # file for real (on Dinis's yes only)
  python3 tools/import.py --apply --repo OWNER/NAME --no-types   # if the organisation has no issue types

Order: labels, milestones, issues top down (parents before children), then sub-issues, then
dependencies (blocked by). Idempotent: an issue whose title already holds "[SEND-...]" is reused,
not filed again; a label or milestone of the same name is reused; existing sub-issue and
dependency links are skipped. Pages of 100 with per_page=100&page=N.
By cl-3.send.pm@dinis gen 1, 20 Dec 2026, for T-060. Endpoints for sub-issues and dependencies
are GitHub's REST ones as documented; check them against GitHub's docs on the first --apply.
"""
import argparse, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
IMPL = os.path.dirname(HERE)
ISSUES = os.path.dirname(IMPL)
AREA = os.path.dirname(ISSUES)

def load(p): return json.load(open(p))

def plan(draft_file="draft.json"):
    draft = load(os.path.join(ISSUES, draft_file))["issues"]
    labels = load(os.path.join(IMPL, "labels.json"))
    milestones = load(os.path.join(IMPL, "milestones.json"))["milestones"]
    parity = {r["id"]: r for r in load(os.path.join(AREA, "parity.json"))["rows"]}
    ms_by_ws = {ws: m["title"] for m in milestones for ws in m["workstreams"]}
    label_names = {l["name"] for l in labels}
    long = [l["name"] for l in labels if len(l.get("description", "")) > 100]
    if long: sys.exit(f"label descriptions over GitHub's 100 characters: {long}")
    out = []
    for i in draft:
        f = i.get("fields", {})
        lab = {"platform:claude"}
        if f.get("focus"): lab.add("focus:" + f["focus"])
        if f.get("parity_gap"): lab.add("gap:" + f["parity_gap"].replace(" ", "-"))
        if f.get("backend"): lab.add("backend:" + f["backend"])
        if i["workstream"] == "pki": lab.add("area:pki")
        for pid in [s.strip().split(",")[0] for s in i.get("source", "").replace(";", ",").split(",")]:
            if pid in parity:
                lab.add("area:" + parity[pid]["area"].lower()); lab.add("site:send.sgit.ai")
        if "SEND-R1" in i.get("blocked_by", []): lab.add("upstream")
        unknown = lab - label_names
        if unknown: sys.exit(f"{i['id']}: labels not in labels.json: {sorted(unknown)}")
        body = "\n".join([
            "Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.", "",
            f"Draft id: {i['id']} (from cl-3.send.pm's {draft_file}).", "",
            *([f"### What this means", i["one_line"], ""] if i.get("one_line") else []),
            *([f"### Context", i["context"], ""] if i.get("context") else []),
            *([f"### Picture", "```text", i["picture"], "```", ""] if i.get("picture") else []),
            "### Source", i.get("source") or "to add at triage", "",
            "### Owner agent", i["owner"], "",
            "### Done when", i.get("done_when") or "to set by the owner at triage", "",
            "### Fields", *[f"- {k}: {v}" for k, v in f.items()], "",
            "### Never public", "- [x] No secret, no private person's details and no unfixed weakness detail is in this issue.",
        ])
        out.append({"id": i["id"], "title": f"[{i['id']}] {i['title']}", "type": i["type"], "body": body,
                    "labels": sorted(lab), "milestone": None if (i["workstream"] == "pki" and f.get("backend") == "yes") else ms_by_ws.get(i["workstream"]),
                    "parent": i["parent"] or None, "blocked_by": i.get("blocked_by", [])})
    ids = {x["id"] for x in out}
    known = ids | {i["id"] for i in load(os.path.join(ISSUES, "draft.json"))["issues"]}  # filed in batch 1
    for x in out:
        for ref in ([x["parent"]] if x["parent"] else []) + x["blocked_by"]:
            if ref not in known: sys.exit(f"{x['id']}: refers to unknown {ref}")
    # top down: parents before children
    ordered, seen = [], set()
    def visit(x):
        if x["id"] in seen: return
        par = next((y for y in out if y["id"] == x["parent"]), None)
        if par: visit(par)
        seen.add(x["id"]); ordered.append(x)
    for x in out: visit(x)
    return labels, milestones, ordered

class GH:
    def __init__(self, repo, apply): self.repo, self.apply = repo, apply
    def call(self, method, path, body=None):
        line = f"{method} {path}" + (f" {json.dumps(body, ensure_ascii=False)[:160]}" if body else "")
        if not self.apply:
            print("would:", line); return None
        cmd = ["gh", "api", "-X", method, path, "-H", "Accept: application/vnd.github+json"]
        if body is not None: cmd += ["--input", "-"]
        r = subprocess.run(cmd, input=json.dumps(body) if body is not None else None, capture_output=True, text=True)
        if r.returncode: sys.exit(f"failed: {line}\n{r.stderr.strip()}")
        return json.loads(r.stdout) if r.stdout.strip() else None
    def pages(self, path):
        if not self.apply: return []
        res, n = [], 1
        while True:
            sep = "&" if "?" in path else "?"
            got = self.call("GET", f"{path}{sep}per_page=100&page={n}") or []
            res += got
            if len(got) < 100: return res
            n += 1

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--apply", action="store_true", help="make the calls (default: dry run)")
    a.add_argument("--repo", default="SovereignWebsite/Issues__Send", help="OWNER/NAME (name proposed)")
    a.add_argument("--no-types", action="store_true", help="do not send issue types")
    a.add_argument("--draft", default="draft.json", help="issues file next to draft.json (e.g. batch-2.json)")
    o = a.parse_args()
    labels, milestones, issues = plan(o.draft)
    gh, r = GH(o.repo, o.apply), f"repos/{o.repo}"
    print(f"{'APPLY' if o.apply else 'DRY RUN'}: {len(labels)} labels, {len(milestones)} milestones, {len(issues)} issues into {o.repo}")
    have = {l["name"] for l in gh.pages(f"{r}/labels")}
    for l in labels:
        if l["name"] not in have: gh.call("POST", f"{r}/labels", l)
    ms = {m["title"]: m["number"] for m in gh.pages(f"{r}/milestones?state=all")}
    for m in milestones:
        if m["title"] not in ms:
            got = gh.call("POST", f"{r}/milestones", {"title": m["title"], "description": m["description"]})
            ms[m["title"]] = got["number"] if got else f"<{m['key']}>"
    existing, import_re = {}, __import__("re")
    for it in gh.pages(f"{r}/issues?state=all"):
        if "pull_request" in it: continue
        m = import_re.match(r"\[(SEND-[A-Z0-9]+)\]", it["title"])
        if m: existing[m.group(1)] = it
    num = {k: v for k, v in existing.items()}
    for ref in {x["parent"] for x in issues if x["parent"]} | {b for x in issues for b in x["blocked_by"]}:
        num.setdefault(ref, {"number": f"<existing {ref}>", "id": f"<id {ref}>"})
    for x in issues:
        if x["id"] in existing:
            num[x["id"]] = existing[x["id"]]; print(f"skip {x['id']}: already #{existing[x['id']]['number']}"); continue
        body = {"title": x["title"], "body": x["body"], "labels": x["labels"]}
        if x["milestone"]: body["milestone"] = ms.get(x["milestone"])
        if not o.no_types: body["type"] = x["type"]
        got = gh.call("POST", f"{r}/issues", body)
        num[x["id"]] = got or {"number": f"<{x['id']}>", "id": f"<id {x['id']}>"}
    for x in issues:
        if not x["parent"]: continue
        p, c = num[x["parent"]], num[x["id"]]
        subs = {s["id"] for s in gh.pages(f"{r}/issues/{p['number']}/sub_issues")}
        if c["id"] not in subs: gh.call("POST", f"{r}/issues/{p['number']}/sub_issues", {"sub_issue_id": c["id"]})
    for x in issues:
        if not x["blocked_by"]: continue
        c = num[x["id"]]
        have_b = {s["id"] for s in gh.pages(f"{r}/issues/{c['number']}/dependencies/blocked_by")}
        for b in x["blocked_by"]:
            if num[b]["id"] not in have_b:
                gh.call("POST", f"{r}/issues/{c['number']}/dependencies/blocked_by", {"issue_id": num[b]["id"]})
    print("done" if o.apply else "dry run done: nothing was called")

if __name__ == "__main__":
    main()
