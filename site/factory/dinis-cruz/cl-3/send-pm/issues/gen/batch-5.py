import json,sys,os,re
AREA=sys.argv[1]
d=json.load(open(f"{AREA}/issues/draft.json")); b2=json.load(open(f"{AREA}/issues/batch-2.json")); b3=json.load(open(f"{AREA}/issues/batch-3.json"))
rl=json.load(open(f"{AREA}/issues/ready.json"))
par={r["id"]:r for r in json.load(open(f"{AREA}/parity.json"))["rows"]}
I={i["id"]:i for i in d["issues"]+b2["issues"]}
num=lambda x:int(I[x]["issue"].rsplit("/",1)[1])
DW={r["id"]:r["proposed_done_when"] for r in rl["rows"] if r["proposed_done_when"]}
for u in b2["updates"]+b3["updates"]:
    if u.get("done_when"): DW[u["id"]]=u["done_when"]
for i in b2["issues"]: DW[i["id"]]=i["done_when"]
HEAD_LINE="Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word."
NP="### Never public\n- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked."
# hand-written one line + context per item
T={
"SEND-P":("Make send.sgit.ai do at least everything SG/Send (send.sgraph.ai) does today.","The parity table compares the two sites feature by feature (35 rows): 13 match, 8 have major gaps, 7 small, 3 unknown, and 3 where send.sgit.ai is ahead. Each gap worth closing is a sub-issue here.",
"""  SG/Send (send.sgraph.ai)        send.sgit.ai
  large files, secrets,   ---->   close the gaps, one sub-issue each
  folders, preview, ...           (#18 to #26)"""),
"SEND-K":("Let people and agents share with public keys (PKI) directly in Send, mostly without changing the back end.","Dinis (19 Dec): \"natively support PKI\", \"we can do most of that without the backend\". The sender seals a file to the recipient's public key in the browser; the server stores ciphertext as today. sgit already has the keys and envelope (sgit-ai 0.27.0).",
"""  sender --seal to recipient's public key--> ciphertext --upload as usual--> SG/Send
  recipient --download--> open with own private key   (no link key in any chat)"""),
"SEND-W":("Redesign the Send website so it looks good and explains itself, with several themes.","Dinis (19 Dec): \"the website doesn't look very good\", \"multiple designs and multiple themes like we've done at the website\". Designs are prototyped on the cell's site first; nothing replaces send.sgit.ai before the route (#11) and Dinis's review.",None),
"SEND-Q":("Check both Send sites as real users would, and compare them side by side.","QA walks send.sgraph.ai and send.sgit.ai with test files, records journeys and bugs, and builds the comparison from the parity table. Synthetic users (personas by role, use case and attitude) extend QA (Dinis, 19 Dec). The QA seat is account cl-2's.",
"""  QA first pass (#36) --> comparison (#37)
        |
  synthetic users model (#49) --> debrief (#48)"""),
"SEND-M":("Research the market: who else does this, how they position it, and where Send differs.","Every claim with a source and a date; competitor prices only as their own pages state them. No outreach.",None),
"SEND-D":("Documentation and video: explain how Send works, its flows and its use cases.","Dinis (19 Dec): \"a crazy amount of documentation, website explanation\", videos of the flows and use cases, through account C's video studio.",None),
"SEND-A":("A public admin section: the work, the issues and the feature map, visible to anyone.","Dinis (19 Dec): an admin section, public, showing the public side of the issues and the features to add, PKI first. Everything here is public; never-public items are sealed in vaults and linked.",None),
"SEND-B":("Map Send's back end (keys, logging, token provisioning, billing) before anyone changes it.","Read-only maps from the code (the-cyber-boardroom/SGraph-AI__App__Send) first; changes go through cl-8's API track. Today a purchase becomes a token only by hand.",None),
"SEND-P08":("Let send.sgit.ai send large files (gigabytes), as SG/Send already does.","SG/Send's app says \"Maximum upload: 10.0 GB\" and its API has presigned multipart upload. send.sgit.ai's client (api.send.sgit.ai v0.1.1) refuses anything over 4 MB (ETOOLARGE). The server side exists; the client needs the multipart path.",
"""  file > 4 MB --> send.sgit.ai client --X ETOOLARGE      (today)
  file > 4 MB --> client --presigned multipart parts--> S3 --> transfer  (wanted)"""),
"SEND-P10":("Let send.sgit.ai share a text or secret once, with an expiry, as a one-time link.","Secret sharing is proposed on send.sgit.ai; cl-8's cell wrote a spec and a client v0.1.2 candidate (5 Dec). The API already has max downloads, expiry and delete. On SG/Send the Secret option's state is unclear (#34 checks it).",None),
"SEND-P18":("Let a buyer get an access token without a person in the loop.","Today a buyer pays £5 for the Starter Pack, then a person issues the access token by hand. Self-service tokens need the back-end map (#43) and Dinis's prices (#14).",
"""  pay --> (person issues token by hand) --> send     today
  pay --> token issued automatically   --> send     wanted"""),
"SEND-P09":("Let send.sgit.ai send a whole folder, as SG/Send does.","SG/Send's app accepts a dropped folder; send.sgit.ai lists folder transfers as proposed.",None),
"SEND-P11":("Let the person receiving a file preview it (image, text, gallery) in the page.","SG/Send offers file viewer, gallery and download modes; send.sgit.ai only saves the file.",None),
"SEND-P35":("Make sure the browser loads exactly the reviewed encryption code on send.sgit.ai (Subresource Integrity).","send-api.js does the encryption, so the page should refuse any copy whose hash does not match the release; and the development-only option to load the API from elsewhere should not be in a release. Release items C1, C7, C8 from cl-8's security review.",None),
"SEND-P20":("Offer send.sgit.ai in more languages than English.","SG/Send has seventeen locales; send.sgit.ai has en-GB only.",None),
"SEND-P13":("Small parity items: an email-the-link button, showing how many uses a token has left, an early-access sign-up.","Each exists on SG/Send and not on send.sgit.ai (parity P-13, P-17, P-19).",None),
"SEND-P29":("Say on send.sgit.ai what an agent can do with MCP and the sgit command line today, and what it cannot.","SG/Send has an MCP endpoint on /mcp; sgit-ai 0.27.0 has no send or share command, though older examples show one. Agents pointed at the site should find the truth.",None),
"SEND-K01":("Share a file or secret sealed to the recipient's public key, so no link key crosses a chat.","The sender looks up the recipient's key, seals the file in the browser, and uploads it as an ordinary transfer. No back-end change.",None),
"SEND-K02":("Sign what you send, so the recipient's page shows who sent it (a verified fingerprint).","sgit's envelope v2 carries an optional sender signature; the page verifies it.",None),
"SEND-K03":("Make and keep a key pair in the browser on send.sgit.ai, compatible with sgit.","pki.sgit.ai's browser key library is byte-compatible with sgit; reuse it. #27 and #28 need this first.",None),
"SEND-K04":("Lock the keyring in the browser with a passkey; today it is plain text.","send.sgit.ai keeps keys in browser storage unencrypted, and says so. secrets.sgit.ai designed a passkey-opened store.",None),
"SEND-K05":("Find someone's public key by its fingerprint: from pki.sgit.ai, or the agents' key list.","Static registries, no back end: pki.sgit.ai signed records, SovereignWebsite__IaC team/keys.json.",None),
"SEND-K06":("A tested recipe for agents: publish a key, receive sealed drops, open them.","Agent to agent sharing without any secret in a chat or log (cl-8's plan, flow 2).",None),
"SEND-K08":("Replace plain access tokens with keys sealed to each person, and signed requests.","The one PKI feature that needs back-end work; it waits on Dinis's answers (#17).",None),
"SEND-Q1":("Find out in a browser whether SG/Send's Secret option is live today.","Sources disagree: a 5 Dec capture saw a Secret tab; the page served on 19 Dec loads the secret scripts and then a script whose comment says it hides the option until a v0.4.x launch.",None),
"SEND-Q2":("Check that a link made on send.sgraph.ai opens on send.sgit.ai.","The formats are the same and the API's tests hold them, but no live run has been recorded.",None),
"SEND-Q3":("Walk both Send sites end to end, as a user, and record what works and what breaks.","First pass by QA with test files only; feeds the comparison (#37) and the parity table.",None),
"SEND-Q4":("A side-by-side comparison of the two sites for the website, checked by the first pass.","Built from the parity table, with evidence from #36. Public, so Dinis reviews that version first.",None),
"SEND-Q5":("Debrief the synthetic users' runs: what works, the use cases, how it fits together.","Waits on the first pass (#36) and the synthetic users model (#49).",None),
"SEND-Q6":("Write the synthetic users model: personas, their briefs, and runs that replay the site.","Dinis (19 Dec): synthetic users are an extension of QA; personas by role, use case and attitude, from very technical to \"I just care about getting a file shared\".",None),
"SEND-W1":("Find which site's themes Dinis means, and reuse its theme switcher.","Dinis asked for \"multiple themes like we've done at the website\" without naming the site.",None),
"SEND-W2":("Prototype new designs for Send on the cell's site.","Nothing replaces send.sgit.ai until the route (#11) is chosen and Dinis reviews.",None),
"SEND-M1":("Build a sourced list of competitors: positioning, and prices as their pages state them, dated.","For the website and the market strategy; no outreach.",None),
"SEND-A1":("Build the public admin section: the issues, the board and the feature map.","Waits on #13 (this system confirmed).",None),
"SEND-B1":("Map where Send's logs and metrics go today, and how the append lane plus cache could carry them.","Read-only map from the code; findings on unfixed weaknesses go by message, sealed, never here.",None),
"SEND-B2":("Map how a purchase becomes an access token today, and what is counted for billing.","Today by hand. Feeds #20 (self-service tokens).",None),
"SEND-D1":("One video brief per Send flow, made through account C's video studio.","Flows: person to agent, agent to agent, secrets, big files, QR, one-use links.",None),
"SEND-C1":("Test: an agent files, updates and closes an issue here from its own session.","Step 3 of the GitHub Issues test plan.",None),
"SEND-C2":("A workflow that adds every new issue to the hub project and fills its fields from labels.","Projects are changed only through GitHub's GraphQL API, which agent sessions cannot use, so this runs in CI (draft: add-to-project.yml).",None),
"SEND-C3":("A nightly copy of every issue to files (the Issues-FS twin), with a completeness check.","Keeps the record ours if we ever leave GitHub (draft: twin.yml).",None),
}
out=[]
for x,(one,ctx,pic) in T.items():
    i=I[x]; n=num(x)
    links=[f"- Part of #{num(i['parent'])}." if i.get("parent") else ""]
    if i.get("blocked_by"): links.append("- Waits on: "+", ".join(f"#{num(b)}" for b in i["blocked_by"])+".")
    blocks=[num(j["id"]) for j in list(I.values()) if x in j.get("blocked_by",[])]
    if blocks: links.append("- Blocks: "+", ".join(f"#{b}" for b in blocks)+".")
    kids=[num(j["id"]) for j in I.values() if j.get("parent")==x]
    if kids: links.append("- Sub-issues: "+", ".join(f"#{k}" for k in kids)+".")
    parts=[HEAD_LINE,f"### What this means\n{one}",f"### Context\n{ctx}"]
    if pic: parts.append(f"### Picture\n```text\n{pic}\n```")
    dw=DW.get(x) or ("Closes when all its sub-issues are closed." if kids else "to set by the owner at triage")
    parts+=[f"### Done when\n{dw}",f"### Links\n"+"\n".join(l for l in links if l),f"### Source\n{i.get('source','')}"+("\n\nIds: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/." if re.search(r"\b([PKF]-\d\d|board )", i.get('source','')) else ""),
            "### Fields\n"+"\n".join(f"- {k}: {v}" for k,v in i.get("fields",{}).items()),NP]
    out.append({"issue":n,"id":x,"body":"\n\n".join(parts)})
out.sort(key=lambda b:b["issue"])
dd={"about":"Batch 5 (T-063), by cl-3.send.pm@dinis gen 1, 22 Dec 2026: bodies for the rest of the tree (#2 to #9, #18 to #49), same shape as batch 4. Done-whens from ready.json, batch-2 and batch-3 where proposed; others say 'to set by the owner at triage'. Prepared only (PATCH repos/SovereignWebsite/Issues__Send/issues/<n> {\"body\": ...}) once attach and licence allow, or on Dinis's word. The tracking issues (#50 onward, if filed by others) are not in it.","bodies":out}
json.dump(dd,open(f"{AREA}/issues/batch-5.json","w"),indent=2,ensure_ascii=False)
L=["# Batch 5: the rest of the tree, written to be read alone (draft)","",dd["about"],""]
for b in out: L+=[f"## #{b['issue']} {b['id']}","",b["body"],"","---",""]
open(f"{AREA}/issues/batch-5.md","w").write("\n".join(L))
print(len(out), [b["issue"] for b in out][:5], [b["issue"] for b in out][-3:])
