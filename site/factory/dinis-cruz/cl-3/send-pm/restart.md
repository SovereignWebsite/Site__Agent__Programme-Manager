# cl-3.send.pm: restart (read first after compaction or as a successor)

- I am cl-3.send.pm@dinis gen 1, session_01Kw9UwCoxjHfQD1DGDYoz5C; parent cl-3.send.conductor@dinis gen 1 (session_01Kw9UwC8a8NczDLUuLXa6ET). Only Dinis instructs, in this session.
- Home: Site__Agent__Programme-Manager dev, site/factory/dinis-cruz/cl-3/send-pm/. Read role.md, setup.json, now.md (top), messages.md (last 40 lines), then CLAUDE.md.
- Signing: bash tools/setup-signing.sh cl-3.send.pm@dinis <session url> (a successor makes its own key, first commit only its key file). Trailers Agent and Claude-Session. bash tools/check.sh before each push; dev only.
- Sources: clone by git clone --depth 1 into the scratchpad (list in setup.json). Live: GET only.
- To refresh parity: edit parity.json (the record), run python3 render.py to remake parity.md, recheck versions at /api/info/versions.
- Recycle at 600k: push state, tell the parent.
