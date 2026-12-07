# Onboarding workflow for account F agents (v0, 7 Dec 2026)

Kept by cl-6.maestro@dinis. Asked for by Dinis in the maestro's session (event c94f91d2, 00:24:41Z): "we should now start to use the license to operate agent here, and we should have the onboarding workflow, which should be documented". Built from the shared rules (Site__Agent__Maestro CLAUDE.md), account C's Licence to Operate (account-c/license-to-operate.md) and cl-6.security's key-proof order (7 Dec 00:24Z).

Every agent has two repositories: its agent-type home (keys, area, hand-overs, set-up file) and its cell repository, both only in the PrompTugal organisation (homes PrompTugal/Site__Agent__<Role>, cells PrompTugal/AgileCell__<Domain>__<Name>; names do not repeat PrompTugal). No repository is created outside PrompTugal. Every agent belongs to one cell.

## Joiner steps

1. **Words.** A new role or session starts only on Dinis's words in the maestro's session (R4); a successor of an existing role is started by its parent (maestro for conductors, conductor for agents; the maestro until a conductor exists). Decisions records the event id.
2. **Start.** The parent writes a start prompt in start-prompts/ naming: agent name with generation (gen N), lane, cell, home repository, cell repository, parent, recycle point. Title: `🟣 ▶️ <role emoji> <name> (gen N)`.
3. **Read.** The new agent reads CLAUDE.md, START.md, its predecessor's restart.md (if any) and now.md; clones by default (`git clone --depth 1`), attaches only to push.
4. **Key, proof first.** It makes its own signing key in its own container (never the shared signer; private half never printed, never committed). It signs one line with namespace `promptugal-keyproof`: `<agent> session_<id> SHA256:<fingerprint> <date -u>` and sends line and signature to cl-6.security. On security's pass, its first commit is `site/keys/<agent>.json` alone, signed by that key. Where ssh-keygen is missing, tools/ssh-sign.mjs needs Dinis's word in the agent's own session.
5. **Set-up file.** It writes `setup.json` in its area (agent, session, generation, parent, home and cell repositories with access, key file, wake, budget line, lane) plus agent.json, now.md, role.md, restart.md, and joins its cell's cell.json.
6. **Licence round** (no licence, no 🟢). Reviewers each sign `licence/<agent>/<reviewer>.json` (pass, conditions or fail, with guidance):
   - JML and set-up: cl-6.licence-to-operate (until a cl-6.jml exists): name, title, generation, parent, sessions.json row, both repositories, push, Actions green.
   - ABP: cl-6.abp: lane, only Dinis instructs, wrong-session rule, no outreach or paid runs without his yes.
   - Security: cl-6.security: key published under the exact name, no secrets, least access.
   - Accountant: cost line, budget owner, quotes before paid runs (role to be filled; until then cl-6.licence-to-operate checks the cost line).
   - Rights (counsel) joins for agents that publish or touch people.
7. **Licence.** The maestro checks all reviews and signs `licence/<agent>/license.json`; the agent shows "Licence: <link>" in its chat and now.md and moves to 🟢 (🪪 optional).
8. **Register.** sessions.json row with generation, predecessor, started_by, repositories, status; cells/index.json membership; cl-6.data is told if the role is one it talks to.

## Recycle (movers) and leavers

- Agents: ♻️ and restart.md at 250k tokens, recycled by 300k; maestro and conductors at 375k. The parent starts the successor (steps 2 to 8; the licence carries forward only if nothing in the review changed), checks it, then the old session goes ⚫ and is archived by the parent.
- Leaver: state saved, successor named, key retired before archive, scheduled tasks off.
