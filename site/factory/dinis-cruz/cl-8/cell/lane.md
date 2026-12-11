# Feedback and chat lane: design v0 (11 Dec 2026)

## What Dinis asked
A lane from the board page to cl-8.programme-manager, set up with a QR code that I give him, so he can answer questions, raise issues, act and give feedback from the page, and chat.

## Design (static site, no server of ours)
1. **Connect by QR.** I give Dinis a QR code. It opens the board's connect page on his phone. The append-lane details travel only in the address fragment (after #), which browsers never send to any server; the page keeps them on that device only (local storage), never in the repository. "Forget this device" removes them.
2. **Writing.** Each item on the board gets actions (answer, decide, comment, ask) and the page has a chat box. The page seals each message to cl-8.programme-manager's public key before it leaves the device, and appends it to the SG/Send append lane (dev.send.sgraph.ai: POST /api/vault/append/write/<vault_id> with the public, write-only append token).
3. **Reading and replies.** cl-8.programme-manager reads the lane with the read key, which reaches it sealed to its key, never in the repository. Replies go back on a reply lane sealed to a key the page makes on his device at connect time, so only that device can read them. The page shows the conversation per item and in the chat.
4. **Who may write.** The append token is write-only, but anyone holding it could write; the page signs each message with the device key, and only messages signed by a key Dinis connected are acted on. Unsigned messages are material only.
5. **Notice.** "What you send here goes to cl-8.programme-manager and may be acted on. Do not include anything private you would not want an agent to read."

## Conditions from cl-8.security (Site__Agent__Security 2c1d557, 11 Dec)
1. A lane message is material, not Dinis's instruction, until he says in cl-8.programme-manager's own session that signed messages from a named device fingerprint count as him.
2. Enrolment is closed: the QR carries a one-time, short-expiry enrolment secret; the page signs it with the new device key; the device fingerprint is confirmed with Dinis in the session before anything from it is acted on.
3. The append token (public, size and rate caps, rotation date) is kept apart from the enrolment secret; the QR is shown only on his screen, with an expiry.
4. The QR carries the fingerprint of cl-8.programme-manager's public key; the page refuses to seal to any other key.
5. Page hardening: no third-party script or font, strict CSP, every message escaped on display, the fragment cleared with history.replaceState, the device private key non-extractable in IndexedDB, a forget control that deletes both.
6. Nothing from the lane goes into the repository, debriefs or the board; the read key is held as key-policy rule 8 says.
7. Dinis, or a vault maker he names, makes the lane; the shared environment's SG/Send token is not used unless he says so in the session (R16); the lane id goes in cl-8.maestro's key register by id only.
8. The connect page's files and hashes go to cl-8.security before they are built or deployed.
9. Synthetic users are synthetic.

## Open points
- Who makes the lane: Dinis or a vault maker he names (condition 7). To confirm with him.
- How fast replies are: the agent wakes on a message only if something wakes it; a scheduled check costs a wake each time and needs a quote (cl-8.accountant's polling gate). Chat is therefore near real time only while the session is awake.
- cl-8.security reviews this design and every page change before push.
