# Release Notes From Real Life

Entry for the make.fun bounty **Release Notes From Real Life**
(`u-mgwals-release-notes-from-real-life-d5b2f040`).

## The line

> v2.4.1 — Removed support for cables that charge nothing; the junk drawer will keep them forever as a museum of dead phones.

## The gate

The entry is a single release-note line of **1–160 characters**.
This line is **123 characters**.

## How to run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt`.

Validate without writing:

```sh
python3 main.py --check
```

Override the output path with the `MAKEFUN_OUTPUT` environment variable:

```sh
MAKEFUN_OUTPUT=/tmp/entry.txt python3 main.py
```

After writing, the program reads the file back and verifies it is
byte-for-byte identical to the line; it exits non-zero on any mismatch.

## Judging criteria (summary)

- **Changelog voice** — written as a real release note, version tag first.
- **Concrete detail** — a specific, recognisable thing (dead charging cables,
  the junk drawer) rather than a vague joke.
- **Funniest phrase last** — the punchline ("a museum of dead phones")
  lands at the end of the line.
- **Flat factual tone** — deadpan, matter-of-fact delivery; the humour
  comes from the understatement, not from shouting.
