# Send parity: SG/Send and send.sgit.ai

By cl-3.send.pm@dinis gen 1, 2026-12-19T12:10Z. Machine copy: [parity.json](parity.json). One row per feature: SG/Send production (send.sgraph.ai), SG/Send dev (dev.send.sgraph.ai), send.sgit.ai, the source, the gap.

## Sources (letters used in the table)
- **A**: the-cyber-boardroom/SGraph-AI__App__Send dev 522192c (25 Nov 2026)
- **S**: SGit-AI/SGit-AI__Website__Send dev 063bef9 (20 Oct 2026), website/data/features.json
- **P**: SGit-AI/SGit-AI__Website__Send__API dev 1c9056b (20 Oct 2026)
- **F**: SovereignWeb-Site/Site__Delivery__F-0015__SG-Send 2cf7af8, result/feature-list.md and buy-today.md (live pages fetched 5 Dec 2026 11:24Z to 11:27Z)
- **L**: live GET by cl-3.send.pm, 19 Dec 2026 11:54Z (public pages and /api/info/versions only; no upload, no token)
- **M**: cl-1.send.conductor's product map, SovereignWebsite/Site__Agent__Conductor 47365e5, site/factory/dinis-cruz/cl-1/send/product-map.md
- **R**: cl-8.send.conductor's research, Site__Agent__Conductor 47365e5, site/factory/dinis-cruz/cl-8/send/research.md
- **C**: cl-8.send.conductor's cell, Site__Agent__Conductor 47365e5, site/factory/dinis-cruz/cl-8/send/cell/

## Notes
- States are as each source says; nothing beyond them. A 'conflict' row says which sources disagree.
- Disclosure hold: no new detail of an unfixed weakness in live SG/Send is written here; such findings go to cl-3.send.conductor by message.
- Prices only as the live pages stated them on 5 Dec (F); no price is set here.

## Summary

35 rows: 13 none, 8 major, 7 small, 3 unknown, to check, 3 send.sgit.ai ahead, 1 by design.

Major gaps, in the order I would close them: P-08 large files, P-10 secrets, P-18 buying (the revenue gap), P-09 folders, P-11 preview and gallery, P-33 share to a public key, P-35 integrity of the client, P-20 languages.

## The table

| id | area | feature | SG/Send prod | SG/Send dev | send.sgit.ai | source | gap | note |
|---|---|---|---|---|---|---|---|---|
| P-01 | Versions | Running version | API v0.32.4 (/api/info/versions); UI v0.3.x | API v0.34.6; main.send.sgraph.ai v0.34.0 | site v0.1.4 on client api.send.sgit.ai v0.1.1; no server of its own, calls send.sgraph.ai or dev.send.sgraph.ai | L; A sgraph_ai_app_send/version; S tools/version.json, tools/api.json | none | send.sgit.ai is a face on SG/Send's API, so server features reach it only through the client release |
| P-02 | Transfers | Encrypt in the browser (AES-256-GCM); server holds ciphertext only | available | available | shipped v0.1.0 (envelope with the name inside the ciphertext) | F sgraph.ai/en-gb/security/; S Sending | none |  |
| P-03 | Transfers | Send one file as a transfer with a link | available | available | shipped v0.1.0 | F; S Sending | none |  |
| P-04 | Transfers | Friendly token (two words and four digits) instead of a random key | available | available | shipped v0.1.0, same format byte for byte | F 'friendly key'; P releases/v0.1.1/send/send-friendly.js:10 | none |  |
| P-05 | Transfers | QR code of the link | available | available | shipped v0.1.0 (every link form drawn as a QR code) | F; S Sending | none |  |
| P-06 | Transfers | Expiry and download caps (one-use links) | available (API max_downloads, expires_at) | available | shipped v0.1.0: expiry 1, 7, 30 days or never; caps unlimited, 1 or 5 | F; R section 4; S Sending | small | compare the option sets side by side once a token is available |
| P-07 | Transfers | Revoke a transfer (delete by the sender) | available (delete_auth_hash) | available | shipped v0.1.0 from Keys, for transfers sent from this device | F; R section 4; S Keys | none |  |
| P-08 | Transfers | Large files: presigned multipart upload; the app states 'Maximum upload: 10.0 GB' | available (/presigned/*; 10.0 GB stated by the app 5 Dec) | available | proposed: over 4 MB the client refuses (ETOOLARGE); the server route exists | A team/roles/librarian/reality/send-api/index.md; F 'Seen in the product'; S Sending | major | Dinis's multi-gigabyte uploads: which build he means is open (DINIS, board D-02) |
| P-09 | Transfers | Folder upload | available (dev.send.sgraph.ai offers a test folder) | available | proposed | F; S Sending | major |  |
| P-10 | Transfers | Text and secret sharing (one-time secret link) | conflict: the 5 Dec capture saw a Secret tab; the page served 19 Dec 11:54Z (identical on prod and dev) loads the secret scripts, then a script whose comment says it locks the selector to File until a v0.4.x launch | same page as prod | proposed; cl-8's cell has a spec and a client v0.1.2 candidate (5 Dec), waiting on push to the site repository | F 'Left out'; L send.sgraph.ai/en-gb/ lines 141-160; R section 4; C specs/2026-12-05__secret-sharing.md; S Sending | major | verify the SG/Send state in a browser with a token (QA item); send.sgit.ai needs the v0.1.2 work released |
| P-11 | Receiving | Recipient views: file viewer, gallery, download; preview in the page | available | available | proposed: files are saved, not shown | F 'Seen in the product'; S Opening | major |  |
| P-12 | Receiving | Share forms: token, combined link, link and key separate | available | available | shipped v0.1.0: link with key, link only with the key shown apart, friendly token | F; S Sending | none |  |
| P-13 | Receiving | Email the link (button) | available | available | not listed | F 'Email Link button'; S | small |  |
| P-14 | Receiving | Open needs no account and no token | available | available | shipped v0.1.0 | F; S Opening | none |  |
| P-15 | Receiving | Links made on send.sgraph.ai open on send.sgit.ai | n/a | n/a | proposed: same formats in the API's tests, no live run recorded | S Opening | unknown, to check | a live interop test (QA item) |
| P-16 | Access | Upload gated by a hand-issued, use-limited access token | available ('Beta Access. Enter your access token') | available | shipped: the token per server in Settings | F; S Settings, The commercial model; M section 5 | none | both hand-issued: the gap is P-18 |
| P-17 | Access | The token's remaining uses shown to the sender | available (token panel) | available | not listed | F 'Seen in the product'; S | unknown, to check |  |
| P-18 | Buying | Buy credits: Starter Pack £5 one-time, 500 transfers, valid 3 months (as the live pages state it, 5 Dec) | on sale at sgraph.ai/en-gb/pricing/ and its checkout; purchase to token is by hand | same | proposed: self-service tokens, usage meter, no prices (/use/pricing/) | F buy-today.md; M section 5; S The commercial model | major | the revenue gap: a buyer cannot get a token without a person; prices only from Dinis or the source |
| P-19 | Access | Early Access Programme sign-up | available (/early-access) | available | absent | F; A lambda__user/fast_api/routes/Routes__Early_Access.py | small |  |
| P-20 | Site | Languages | seventeen locales | seventeen | en-GB only | S Sending ('send.sgraph.ai has seventeen') | major | for market reach; later than P-08 to P-11 |
| P-21 | Site | Themes and designs | not stated in sources | not stated | two themes | S The site and the pipeline | unknown, to check | Dinis asks for several designs and themes (board W-items) |
| P-22 | Vaults | Create, open, commit, history | available (vault.sgraph.ai) | available (dev.vault.sgraph.ai) | shipped v0.1.0: create, open, add as one commit, publish with compare-and-swap, history | F Vaults; S Vaults | none |  |
| P-23 | Vaults | Share read-only (read key, QR, sgit clone line) | available | available | shipped v0.1.0 | F; S Vaults | none |  |
| P-24 | Vaults | Folders, rename, delete, move inside a vault | available (vault app Files view) | available | proposed (the library has them; the page writes to the root only) | F 'Seen in the product'; S Vaults | small |  |
| P-25 | Vaults | Browse with gallery, markdown, _page.json layouts | available | available | absent by choice: links to sgit and vault.sgraph.ai | F Vaults; S Vaults | by design |  |
| P-26 | Vaults | Append lanes v2 (account-less append, lanes, budgets) | none ('Production has none of this yet') | available since 25 Nov | proposed (send a vault key over an append lane) | M section 7 (debrief 11/25); A reality/send-api/index.md; S Keys | small | dev only upstream; not needed for parity |
| P-27 | Keys | Keyring on the device (vault keys, read keys, sent transfers, tokens; export, import) | not in the sources read | not in sources | shipped v0.1.0, plaintext in the browser; passkey encryption proposed | S Keys | send.sgit.ai ahead |  |
| P-28 | Agents | HTTP API (Swagger at /api/docs) | available | available | uses it through the client release api.send.sgit.ai | R section 1; P | none |  |
| P-29 | Agents | MCP on /mcp | endpoint present (GET answers 406, an MCP client is needed) | present | none of its own; not documented on the site | L; M section 1 (fastapi-mcp) | small | document the MCP path on send.sgit.ai |
| P-30 | Agents | CLI | sgit-ai 0.27.0 for vaults; no send or share command in its help (5 Dec) though sgraph.ai examples show them | same | links to sgit for vaults | F 'Seen in the product' | small | a CLI transfer command, or docs that say there is none |
| P-31 | Agents | llms.txt and markdown twins for agents | send.sgraph.ai/llms.txt answered 403 at 11:54Z | not checked | shipped: llms.txt, llms-full.txt, a markdown twin per page, /use/agents/ | L; S The site and the pipeline | send.sgit.ai ahead |  |
| P-32 | Agents | Agent hand-over patterns (human to human, agent to human, agent to agent) | stated on sgraph.ai | same | /use/agents/ and the storyboard 'An agent hands over' | F Agents; L send.sgit.ai/llms.txt | none |  |
| P-33 | PKI | Share to a public key (seal to the recipient's key, sign as sender) | not in either UI; admin /keys registry with a transparency log exists | same | not built; sgit pki (sgit-ai 0.27.0) and pki.sgit.ai have the crypto | R section 6; C plan | major | first item of feature-map.md |
| P-34 | Site | Storyboards explaining the flows | none | none | shipped v0.1.4: eight boards | S Storyboards | send.sgit.ai ahead |  |
| P-35 | Security | Client code loaded with Subresource Integrity, no api-base override in the release | n/a | n/a | release items C1, C7, C8 open (cl-8 plan.md section 2) | Site__Agent__Conductor cl-8/send/plan.md section 2 | major | in the next site release, with Dinis's route |
