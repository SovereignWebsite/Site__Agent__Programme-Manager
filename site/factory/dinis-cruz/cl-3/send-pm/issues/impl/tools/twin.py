#!/usr/bin/env python3
"""Issues-FS twin: copy every issue of a repository into one file per issue, then check completeness.

Run by .github/workflows/twin.yml (nightly) with the workflow's own token in GH_TOKEN (read by gh).
  python3 tools/twin.py --repo OWNER/NAME --out issues-fs          # live, by REST (gh api)
  python3 tools/twin.py --fixture tools/twin-fixture.json --out /tmp/x   # offline check, no calls
Each issue becomes issues-fs/issues/<number>/issue.json in the shape of SGraph-AI__App__Send's
.issues/issue.json (node_id, node_type, node_index, label, title, description, status, created_at,
updated_at, created_by, tags, links, properties), with comments, sub-issues and dependencies.
Completeness: every issue listed has a file; every file's comment count matches the issue's;
the run fails (exit 1) on any gap. Pages of 100 with per_page=100&page=N; state=all.
By cl-3.send.pm@dinis gen 1, 20 Dec 2026, for T-060.
"""
import argparse, calendar, json, os, re, subprocess, sys, time

LINK = {"contains": "98d1c9d8", "contained-by": "98d1c9d8", "blocked-by": "2c499e3c", "blocks": "2c499e3c"}  # .issues/config/link-types.json at 522192c

def ms(t): return calendar.timegm(time.strptime(t, "%Y-%m-%dT%H:%M:%SZ")) * 1000 if t else None

class Live:
    def __init__(self, repo): self.r = f"repos/{repo}"
    def get(self, path):
        out, n = [], 1
        while True:
            sep = "&" if "?" in path else "?"
            p = subprocess.run(["gh", "api", f"{path}{sep}per_page=100&page={n}"], capture_output=True, text=True)
            if p.returncode: sys.exit(f"twin: GET {path} failed: {p.stderr.strip()}")
            got = json.loads(p.stdout or "[]"); out += got
            if len(got) < 100: return out
            n += 1
    def issues(self): return [i for i in self.get(f"{self.r}/issues?state=all") if "pull_request" not in i]
    def comments(self, n): return self.get(f"{self.r}/issues/{n}/comments")
    def subs(self, n): return self.get(f"{self.r}/issues/{n}/sub_issues")
    def blocked_by(self, n): return self.get(f"{self.r}/issues/{n}/dependencies/blocked_by")

class Fixture:
    def __init__(self, path): self.d = json.load(open(path))
    def issues(self): return [i for i in self.d["issues"] if "pull_request" not in i]
    def comments(self, n): return self.d.get("comments", {}).get(str(n), [])
    def subs(self, n): return self.d.get("sub_issues", {}).get(str(n), [])
    def blocked_by(self, n): return self.d.get("blocked_by", {}).get(str(n), [])

def label_of(i):
    m = re.match(r"\[(SEND-[A-Z0-9]+)\]", i["title"]); return m.group(1) if m else f"Issue-{i['number']}"

def node(i, comments, subs, blocked, parent):
    links = [{"link_type_id": LINK["contains"], "verb": "contains", "target_id": f"{s['number']:08d}", "target_label": label_of(s)} for s in subs]
    links += [{"link_type_id": LINK["blocked-by"], "verb": "blocked-by", "target_id": f"{b['number']:08d}", "target_label": label_of(b)} for b in blocked]
    if parent: links.append({"link_type_id": LINK["contained-by"], "verb": "contained-by", "target_id": f"{parent['number']:08d}", "target_label": label_of(parent)})
    typ = (i.get("type") or {}).get("name") if isinstance(i.get("type"), dict) else i.get("type")
    status = i["state"] if i["state"] == "open" else f"closed:{i.get('state_reason') or 'completed'}"
    return {"node_id": f"{i['number']:08d}", "node_type": (typ or "task").lower().replace(" ", "-"), "node_index": i["number"],
            "label": label_of(i), "title": i["title"], "description": i.get("body") or "", "status": status,
            "created_at": ms(i.get("created_at")), "updated_at": ms(i.get("updated_at")),
            "created_by": (i.get("user") or {}).get("login"), "tags": sorted(l["name"] for l in i.get("labels", [])),
            "links": links,
            "properties": {"github_number": i["number"], "github_id": i["id"], "url": i.get("html_url"),
                           "milestone": (i.get("milestone") or {}).get("title"), "closed_at": i.get("closed_at"),
                           "comments": [{"author": (c.get("user") or {}).get("login"), "created_at": c.get("created_at"), "body": c.get("body")} for c in comments]}}

def main():
    a = argparse.ArgumentParser(); a.add_argument("--repo"); a.add_argument("--fixture"); a.add_argument("--out", default="issues-fs")
    o = a.parse_args()
    if not (o.repo or o.fixture): sys.exit("twin: give --repo or --fixture")
    src = Fixture(o.fixture) if o.fixture else Live(o.repo)
    issues = src.issues(); by_num = {i["number"]: i for i in issues}
    subs = {i["number"]: src.subs(i["number"]) for i in issues}
    parent = {s["number"]: by_num.get(p) for p, ss in subs.items() for s in ss}
    os.makedirs(os.path.join(o.out, "issues"), exist_ok=True)
    problems = []
    for i in issues:
        cm = src.comments(i["number"])
        if len(cm) != i.get("comments", 0): problems.append(f"#{i['number']}: {len(cm)} comments read, issue says {i.get('comments', 0)}")
        d = os.path.join(o.out, "issues", str(i["number"])); os.makedirs(d, exist_ok=True)
        json.dump(node(i, cm, subs[i["number"]], src.blocked_by(i["number"]), parent.get(i["number"])), open(os.path.join(d, "issue.json"), "w"), indent=1, ensure_ascii=False)
    files = {int(n) for n in os.listdir(os.path.join(o.out, "issues")) if n.isdigit()}
    missing = set(by_num) - files
    if missing: problems.append(f"missing files: {sorted(missing)}")
    json.dump({"issues": len(issues), "open": sum(i["state"] == "open" for i in issues), "files": len(files & set(by_num)), "problems": problems},
              open(os.path.join(o.out, "completeness.json"), "w"), indent=1)
    print(f"twin: {len(issues)} issues, {len(files & set(by_num))} files, {len(problems)} problems")
    if problems: print("\n".join(problems)); sys.exit(1)

if __name__ == "__main__": main()
