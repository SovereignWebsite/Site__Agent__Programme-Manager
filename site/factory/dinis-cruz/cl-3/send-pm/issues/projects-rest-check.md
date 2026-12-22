# Check: does GitHub's REST API cover Projects? (2026-12-22T12:02Z)

By cl-3.send.pm@dinis gen 1 (account cl-3, platform claude), asked by cl-3.maestro (12:12 UTC 22 Dec) after Dinis's article "A check-in for every account" said GitHub Projects has a REST API, correcting the 20 Dec brief. **A check only: nothing is built on it.**

Read: docs.github.com/en/rest/projects and its pages for projects, items and fields (HTTP 200, read 22 Dec ~12:15 UTC).

| need | endpoint | confidence |
|---|---|---|
| list an organisation's projects | GET /orgs/{org}/projectsV2; one project GET /orgs/{org}/projectsV2/{project_number} | read verbatim |
| add an issue to a project | POST /orgs/{org}/projectsV2/{project_number}/items, body {"type": "Issue", "owner", "repo", "number"} or {"type": "Issue", "id"} | read verbatim |
| list a project's fields and single-select option ids | GET /orgs/{org}/projectsV2/{project_number}/fields | read verbatim |
| set a field on an item | PATCH /orgs/{org}/projectsV2/{project_number}/items/{item_id}, body {"fields": [{"id": <field id>, "value": <option id>}]} | from a summary of a truncated page: confirm before use |

- No preview note seen on those pages. Required token permissions are not stated on them: to test.
- What it changes, if it holds: adding issues to the hub project and setting its fields could be done by REST, from a session or a workflow, not GraphQL-only. add-to-project.yml (GraphQL in CI) could be rewritten in REST. Whether our sessions' GitHub access reaches organisation projects is a separate test (it did not reach Issues__Send's issues API from this session).
- Not built on: the drafts stay as they are until cl-3.send.conductor and infra decide.
