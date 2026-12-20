"""Build issues/draft.md from issues/draft.json (the record). Run: python3 issues/build.py"""
import json, os
h = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(f"{h}/draft.json"))
esc = lambda s: str(s).replace("|", "\\|")
L = ["# Send: first issues (filed as SovereignWebsite/Issues__Send #1 to #47)", "", d["about"], "", d.get("filed", ""), "",
     f"{len(d['issues'])} issues. Machine copy: [draft.json](draft.json). Fields as proposed in [proposal.md](proposal.md) section 3.", "",
     "| id | issue | type | title | parent | workstream | owner | state | blocked by | source |", "|---|---|---|---|---|---|---|---|---|---|"]
for i in d["issues"]:
    L.append("| " + " | ".join(esc(i.get(k, "")) if not isinstance(i.get(k), list) else esc(", ".join(i[k])) for k in
             ["id", "issue", "type", "title", "parent", "workstream", "owner", "state", "blocked_by", "source"]) + " |")
open(f"{h}/draft.md", "w").write("\n".join(L) + "\n")
