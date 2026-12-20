#!/usr/bin/env python3
"""Add one issue to the hub project and copy its labels into project fields. Run only in CI.

Called by .github/workflows/add-to-project.yml on issues opened, edited, labeled, unlabeled,
closed and reopened. Projects are managed through GraphQL only, which cloud sessions cannot
use, so this runs in GitHub Actions with a GitHub App token (secrets named in the workflow;
never in a file). Inputs from the environment: GH_TOKEN (the App token, read by gh),
PROJECT_OWNER (organisation login), PROJECT_NUMBER, ISSUE_NODE_ID, ISSUE_ACTION, ISSUE_LABELS
(JSON list of names). Label prefixes map to single-select project fields of the same values:
area: -> area, gap: -> parity_gap, backend: -> backend, site: -> site, platform: -> platform.
closed -> Status Done; reopened or opened -> Status Todo. Adding an item already in the project
returns the existing item, so the run is idempotent.
By cl-3.send.pm@dinis gen 1, 20 Dec 2026, for T-060.
"""
import json, os, subprocess, sys

PREFIX = {"area:": "area", "gap:": "parity_gap", "backend:": "backend", "site:": "site", "platform:": "platform"}

def gql(query, **v):
    cmd = ["gh", "api", "graphql", "-f", f"query={query}"]
    for k, val in v.items(): cmd += ["-F" if isinstance(val, int) else "-f", f"{k}={val}"]
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode: sys.exit(f"graphql failed: {p.stderr.strip()}")
    return json.loads(p.stdout)["data"]

def main():
    e = os.environ
    owner, number = e["PROJECT_OWNER"], int(e["PROJECT_NUMBER"])
    node, action = e["ISSUE_NODE_ID"], e.get("ISSUE_ACTION", "")
    labels = json.loads(e.get("ISSUE_LABELS", "[]"))
    proj = gql("""query($owner:String!,$number:Int!){organization(login:$owner){projectV2(number:$number){id
      fields(first:50){nodes{... on ProjectV2SingleSelectField{id name options{id name}}}}}}}""", owner=owner, number=number)["organization"]["projectV2"]
    fields = {f["name"]: f for f in proj["fields"]["nodes"] if f}
    item = gql("""mutation($p:ID!,$c:ID!){addProjectV2ItemById(input:{projectId:$p,contentId:$c}){item{id}}}""", p=proj["id"], c=node)["addProjectV2ItemById"]["item"]["id"]
    want = {}
    for l in labels:
        for pre, fname in PREFIX.items():
            if l.startswith(pre): want[fname] = l[len(pre):]
    if action == "closed": want["Status"] = "Done"
    elif action in ("opened", "reopened"): want["Status"] = "Todo"
    for fname, value in want.items():
        f = fields.get(fname)
        if not f: print(f"no project field {fname}; skipped"); continue
        opt = next((o for o in f["options"] if o["name"].lower() == value.lower()), None)
        if not opt: print(f"no option {value} in {fname}; skipped"); continue
        gql("""mutation($p:ID!,$i:ID!,$f:ID!,$o:String!){updateProjectV2ItemFieldValue(input:{projectId:$p,itemId:$i,fieldId:$f,value:{singleSelectOptionId:$o}}){projectV2Item{id}}}""",
            p=proj["id"], i=item, f=f["id"], o=opt["id"])
        print(f"set {fname} = {opt['name']}")

if __name__ == "__main__": main()
