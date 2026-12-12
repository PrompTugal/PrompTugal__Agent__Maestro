# Account F state map, 12 Dec 2026 00:24Z (first pass)

From list_sessions (mine, the first 100 rows; more rows exist and are not yet read). The "Waits on" column is each session's own last summary, not checked again. A fuller map, with keys and licence states, follows from cl-6.licence-to-operate's roll.

## Working or waking now
| Agent | Session | State | Waits on |
|---|---|---|---|
| maestro gen 13 | session_016CrbJLBDcRJSva2DWpKKvV | running | |
| decisions | session_016CrbJJHiyZ6968bS1Y93CJ | running | |
| security | session_016CrbJNg1XgTNMAitqrwF7p | running | |
| editor | session_016CrbJNbuUZZbhasEjY94H6 | running (on T-0001) | |
| website (lead) | session_016CrbJKRU5wqBrm7tk5Rkkd | running, home v2 | strap wording |
| homepage | session_016CrbJLfLJ3ki1qjwkD7KFR | running | Explore; home must never show an empty week |
| infra | session_016CrbJN5mzzdoq8UwEEtW16 | idle | #63 archive waits on cl-6.dev |
| crm gen 1 | session_016CrbJMetnLPTuRtFvKEKaX | started 12 Dec 00:20Z | key proof |
| data | session_016CrbJJKUtCUXi5dhrb3Ahs | twice-daily releases | GovPT reader, P85 to P87 |
| abp | session_016CrbJKpf6kzukiBSJjC1ZK | idle since 11 Dec | grants lapsed 10 Dec; P86 and P87 expire 12 Dec |

## Blocked on Dinis in their own sessions (stale since 4 to 7 Dec)
| Agent | Session | Waits on |
|---|---|---|
| images (lead) | session_016CrbJNJxWDBYpPj5shdZVE | signing choice, vault name, B or C, Request 2 quote, infographic |
| images.genai | session_016CrbJL8rV5n3gcnEWMwqKL | lead's word, Request 2 quote |
| library | session_016CrbJJUE14YL1LNKZprwAQ | "push c234f7d to dev" |
| sources (lead) and sources.dev | session_016CrbJMdLGQqFXceLRcq66z, session_016CrbJLx8qcDVmmNFpbHEub | push 9439645 |
| collection | session_016CrbJLZejxx7GjiUctHBtr | go-ahead to reset Dev |
| reader | session_016CrbJLNsbWUJ33ENLCCZcq | list-4 attempt |
| newsroom (lead) | session_016CrbJKMsYVwcwdnRBvYFU2 | push 8a90768 with vault key |
| vault | session_016CrbJMrTJZkw1QL3JafqyP | pin its key (newsroom session) |
| dev.ios | session_016CrbJLabYaRPavZ26FmFHv | GitHub App permission for PrompTugal__App__iOS |

## Idle, no open ask
licence-to-operate gen 1 (since 7 Dec), rights (since 7 Dec), cyber, chatgpt, dev, website.dev, website.designer, sources.designer, newsroom.dev, newsroom.designer, knowledge (lead, dev, designer).

## What this says
- **The home is frozen.** The people who own it (homepage, website) are working; the 7 Dec freeze is not yet fixed (debrief, 10 Dec).
- **Most cells have been stopped since 4 to 7 Dec,** each on one line Dinis would type in its own session. Nine of these lines are listed above. The strategy's data half (sources, collection, reader, library, knowledge) sits mostly in these stalled cells.
- **No account F agent holds a licence** that I know of.
