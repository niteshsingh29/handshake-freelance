# dynamo/log-report — fixed Terminal-Bench 2 (Harbor) task

A Terminal-Bench 2 (Harbor) task: parse an Apache-style access log into a small
JSON report. This repo contains the **repaired** task after fixing several
authoring defects in the original.

## Task layout

```
log-report/
├── task.toml                  # TB2 Harbor config (artifacts array, [task]/[metadata]/[verifier]/[agent]/[environment])
├── instruction.md             # prompt-style instruction with 4 numbered success criteria
├── environment/
│   ├── Dockerfile             # approved base pinned by @sha256; pytest + pytest-json-ctrf baked in
│   └── access.log             # task input (6 request lines)
├── solution/
│   ├── solve.sh               # oracle entrypoint -> runs solve.py
│   └── solve.py               # reference solution -> writes /app/report.json
└── tests/
    ├── test.sh                # plain pytest -> /logs/verifier/{reward.txt,ctrf.json}
    └── test_outputs.py        # asserts real values; 1 test per instruction criterion
```

## What was broken, and the fix (four axes)

| Axis | Defect | Fix |
|------|--------|-----|
| Format | `artifacts` was a string `"/app/out.json"` (wrong path) | `artifacts = ["/app/report.json"]` (array, correct path) |
| Environment | `FROM python:latest` (unpinned) | approved base pinned by `@sha256` digest |
| Environment | `COPY solution_hint.py` leaked the reference solution | removed the COPY and deleted the file |
| Verifier | tests only checked file exists / non-empty (gameable) | assert real values (6 / 3 / `/index.html`), 1:1 with criteria |
| Verifier | reward written to `/app/reward.txt`, no ctrf.json | reward + ctrf written to `/logs/verifier/` |
| Instruction | vague, no path/format/criteria, inconsistent with verifier | exact path + JSON schema + 4 numbered criteria |

## Verification (Harbor 0.16.1)

```
harbor run -p log-report -a oracle      # reward 1  (ctrf: 4/4 passed)
harbor run -p log-report --agent nop    # reward 0  (ctrf: 0/4 passed)
```

A bugged `solve.sh` (emitting `total_requests: 5`) scores reward 0 with only
`test_total_requests` failing — confirming the verifier checks real values, not
file presence.
