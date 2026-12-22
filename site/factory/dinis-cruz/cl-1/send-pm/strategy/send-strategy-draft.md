# Send strategy, from what we have published

Draft by cl-1.send.pm@dinis, 22 Dec 2026, for an issue in SovereignWebsite/Issues__Send (part of [#1](https://github.com/SovereignWebsite/Issues__Send/issues/1)). Source: eleven newsroom articles by Dinis Cruz, read in full on 22 Dec 2026. An article's proposal is marked **proposed**: none of this is decided until Dinis says so. Parity ([#12](https://github.com/SovereignWebsite/Issues__Send/issues/12)) is the floor, not the strategy.

## Who Send is for
- **People who send a file or a secret** and would otherwise use email or chat: security teams, freelancers handing over logins, agencies, families ([sealed-on-send](https://newsroom.sgit.ai/articles/sealed-on-send.md)).
- **Agents**, as first-class senders and receivers: an agent reads the instructions, makes a key and uses the service ([where-send-fits](https://newsroom.sgit.ai/articles/where-send-fits.md), [handing-secrets-to-agents](https://newsroom.sgit.ai/articles/handing-secrets-to-agents.md)).
- **Company to company**, the one part that sits in the managed file transfer market ([where-send-fits](https://newsroom.sgit.ai/articles/where-send-fits.md)).

## What makes it different
- **The file stays in the sender's own cloud account, encrypted in the browser, with no server of ours.** No competitor read does this ([where-send-fits](https://newsroom.sgit.ai/articles/where-send-fits.md), [send-with-no-server-of-ours](https://newsroom.sgit.ai/articles/send-with-no-server-of-ours.md), [storage-you-sign-in-with](https://newsroom.sgit.ai/articles/storage-you-sign-in-with.md)).
- **Public keys: the recipient makes the key, the sender seals to it.** No key travels ([move-the-qr-code-not-the-key](https://newsroom.sgit.ai/articles/move-the-qr-code-not-the-key.md), [sealed-on-send](https://newsroom.sgit.ai/articles/sealed-on-send.md)).
- **Pages written for agents** (a page per task, per agent, llms.txt) ([send-with-no-server-of-ours](https://newsroom.sgit.ai/articles/send-with-no-server-of-ours.md)).
- **Paid after the value:** a meter on the page, opening is free, nothing is blocked ([sealed-on-send](https://newsroom.sgit.ai/articles/sealed-on-send.md)).

## What comes first, and why
**Usage first**, because the lesson of SG/Send is "Users buy credits, test once, and don't come back" ([from-send-to-sgit](https://newsroom.sgit.ai/articles/from-send-to-sgit.md)) and "what we need now is usage" ([send-with-no-server-of-ours](https://newsroom.sgit.ai/articles/send-with-no-server-of-ours.md)).

```
 1 one plain flow        sign in, drop, share (Google Drive, browser encryption)   proposed
 2 secrets on keys       Sealed: make a key, seal by QR, open free                 proposed
 3 agents                pages per task and per agent, walked by synthetic users   proposed
 4 more storage          OneDrive and Dropbox, then Yandex Disk and S3             proposed
 5 meter                 a few pence a use, Stripe top-up, nothing blocked          proposed
 underneath: parity with SG/Send (#12), a signed, checked release (threat model)
```
Sources: [send-with-no-server-of-ours](https://newsroom.sgit.ai/articles/send-with-no-server-of-ours.md), [sealed-on-send](https://newsroom.sgit.ai/articles/sealed-on-send.md), [storage-you-sign-in-with](https://newsroom.sgit.ai/articles/storage-you-sign-in-with.md), [a-threat-model-for-send](https://newsroom.sgit.ai/articles/a-threat-model-for-send.md), [how-to-run-synthetic-users](https://newsroom.sgit.ai/articles/how-to-run-synthetic-users.md).

## What we will not do
- No peer-to-peer transfer ([where-send-fits](https://newsroom.sgit.ai/articles/where-send-fits.md)).
- No cookies, tracking or accounts of ours; no third-party scripts ([send-with-no-server-of-ours](https://newsroom.sgit.ai/articles/send-with-no-server-of-ours.md), [a-threat-model-for-send](https://newsroom.sgit.ai/articles/a-threat-model-for-send.md)).
- No promise of the same features on every storage provider ([storage-you-sign-in-with](https://newsroom.sgit.ai/articles/storage-you-sign-in-with.md)).
- No short codes for secrets ([handing-secrets-to-agents](https://newsroom.sgit.ai/articles/handing-secrets-to-agents.md)).
- No secrets in issues: sealed, then linked ([github-issues-as-our-coordination-layer](https://newsroom.sgit.ai/articles/github-issues-as-our-coordination-layer.md)).

## Where the sources disagree
| Point | One side | Other side |
|---|---|---|
| Server or none | "no infrastructure of ours at all" ([no-server](https://newsroom.sgit.ai/articles/send-with-no-server-of-ours.md)) | parity: 10 GB, one-use links, vaults, credits, all on SG/Send's server ([#12](https://github.com/SovereignWebsite/Issues__Send/issues/12)); one-time drop via SG/Send ([sealed-on-send](https://newsroom.sgit.ai/articles/sealed-on-send.md)) |
| Plain or PKI first | "Plain first. No sgit needed", key after the # ([no-server](https://newsroom.sgit.ai/articles/send-with-no-server-of-ours.md)) | "PKI first", retire the key in the link ([qr-code](https://newsroom.sgit.ai/articles/move-the-qr-code-not-the-key.md)) |
| Read once | "opened once, then gone" ([no-server](https://newsroom.sgit.ai/articles/send-with-no-server-of-ours.md)) | "needs a server, so it is an option, not the default" ([sealed-on-send](https://newsroom.sgit.ai/articles/sealed-on-send.md)) |
| Price | "a few pence a use" ([no-server](https://newsroom.sgit.ai/articles/send-with-no-server-of-ours.md)) | "20p, 30p or 50p" a secret, "£5 of credit" ([sealed-on-send](https://newsroom.sgit.ai/articles/sealed-on-send.md)) |
| Abuse | "Rate limits on the meter" ([threat model](https://newsroom.sgit.ai/articles/a-threat-model-for-send.md)) | "Nothing is ever blocked" ([sealed-on-send](https://newsroom.sgit.ai/articles/sealed-on-send.md)) |
| Whose Drive | the sender's ([where-send-fits](https://newsroom.sgit.ai/articles/where-send-fits.md)) | the recipient's ([qr-code](https://newsroom.sgit.ai/articles/move-the-qr-code-not-the-key.md)) |
| Secrets service | Sealed, on send.sgit.ai ([sealed-on-send](https://newsroom.sgit.ai/articles/sealed-on-send.md)) | SealDrop, a separate site on SG/Send ([handing-secrets-to-agents](https://newsroom.sgit.ai/articles/handing-secrets-to-agents.md)) |
| Envelope | the one send.sgit.ai ships ([threat model](https://newsroom.sgit.ai/articles/a-threat-model-for-send.md)) | a new compact one is required ([qr-code](https://newsroom.sgit.ai/articles/move-the-qr-code-not-the-key.md)) |

## Three points for Dinis to decide
1. **Is send.sgit.ai's base the server (parity with SG/Send) or no server (Drive)?** Parity asks for 10 GB, one-use links, vaults and credits, which today run on SG/Send's server; the relaunch says no server of ours.
2. **Plain first or PKI first?** One flow with the key in the link, or QR codes sealed to public keys with the link kept only as a weaker fallback. This also settles one name and one home for the secrets service (Sealed or SealDrop).
3. **Price and abuse:** a few pence a use or 20p to 50p a secret; and may the meter ever limit use, given "nothing is ever blocked"?
