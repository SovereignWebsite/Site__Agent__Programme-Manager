"""Render parity.md from parity.json (the record). Run: python3 render.py"""
import json, os
from collections import Counter
here = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(f"{here}/parity.json"))
esc = lambda s: s.replace("|", "\\|")
c = Counter(r["gap"] for r in d["rows"])
L = ["# Send parity: SG/Send and send.sgit.ai", "",
     f"By {d['by']}, {d['made']}. Machine copy: [parity.json](parity.json). One row per feature: SG/Send production (send.sgraph.ai), SG/Send dev (dev.send.sgraph.ai), send.sgit.ai, the source, the gap.",
     "", "## Sources (letters used in the table)"]
L += [f"- **{k}**: {v}" for k, v in d["sources"].items()]
L += ["", "## Notes"] + [f"- {n}" for n in d["notes"]]
L += ["", "## Summary", "", f"{len(d['rows'])} rows: " + ", ".join(f"{v} {k}" for k, v in c.most_common()) + ".", "",
      d.get("order", ""), "", "## The table", "",
      "| id | area | feature | SG/Send prod | SG/Send dev | send.sgit.ai | source | gap | note |", "|---|---|---|---|---|---|---|---|---|"]
for r in d["rows"]:
    L.append("| " + " | ".join(esc(r[k]) for k in ["id", "area", "feature", "sgsend_prod", "sgsend_dev", "send_sgit", "source", "gap", "gap_note"]) + " |")
open(f"{here}/parity.md", "w").write("\n".join(L) + "\n")
