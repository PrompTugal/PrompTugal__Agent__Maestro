# Account F into AgileCells, with the shared recycling workflow (draft v0)

Kept by cl-6.maestro@dinis. Started 7 Dec 2026 ~00:30 UTC on Dinis's words in the maestro's session (event ae96098b, 00:18:55Z): read the main Maestro repository read-only, "you need to be moving your world into those agile cells and work accordingly, and start getting our recycling workflow here and mapping everything into our cells, and then work from there".

Source read: SovereignWebsite/Site__Agent__Maestro, dev 20c1936 (shallow, read-only clone). Account F keeps working through its own home, Site__Agent__Maestro__Claude__6 (account 6), and writes to others only by its own repositories and messages.

## 1. What the main repository asks of every account

- Cell repositories are named `AgileCell__<Domain>__<Name>` and are requested through SovereignWebsite__IaC or the account's IaC (here PrompTugal__IaC).
- Every session has two kinds of repository: its agent-type home (keys, area, hand-overs) and one or more working repositories (the cell). Its start prompt names both; its area lists them.
- A cell has a lead (coordinator), members, and reports to a conductor. Cross-cell or cross-account work goes to the maestro.
- Parent only: the maestro starts maestros and conductors; a conductor starts its agents and their successors, checks the recycle, archives the old session. Titles and sessions.json carry the generation number (gen N).
- Recycle points: agents put ♻️ in the title and write restart.md at 250k tokens and are recycled by 300k; maestros and conductors recycle at 375k. No automatic compaction.
- Every agent is built to have twins on other accounts; "twin" is never part of a name.
- Cell file shape to mirror: account-b `cells/audio/cell.json` (schema agile-cells/cell/v0) and README.md.

## 2. Where account F is today

- Cells exist informally: session tags already say cell-images, cell-sources, cell-website, cell-collection, cell-newsroom, cell-knowledge, and leads carry "lead" in their titles. My old `cells/board.json` holds work cells (one brief, one diff), a different, smaller idea.
- Since 2 Dec real-time mode, the maestro starts agents directly; there is no live conductor doing recycles. That breaks the parent-only rule.
- sessions.json has 159 rows with no generation numbers and no status on most rows.
- Only one cell repository is approved: AgileCell__Media__PrompTugal-Images (Dinis, 7 Dec, IaC #66).
- Twins: cl-3.promptugal.conductor (account C) runs PrompTugal research and design cells and is the named counterpart of cl-6.editor; its channel (Site__Agent__Conductor cl-3/promptugal/twins/cl-6.editor/inbox.md) is still unanswered from our side.

## 3. Proposed cells (registry: cells/index.json)

| cell | lead | members | working repository |
|---|---|---|---|
| newsroom | cl-6.editor | newsroom.dev, newsroom.designer, vault | existing PrompTugal newsroom repositories; cell repo to agree with cl-3 |
| website | cl-6.website | website.dev, website.designer, homepage | existing site repositories; AgileCell__Sites__PrompTugal is cl-3's, so share, not copy |
| sources | cl-6.sources | sources.dev, sources.designer | existing sources site |
| collection | cl-6.collection | data, data.london, reader, cyber, place.london | PrompTugal__News__Data, PrompTugal__Agent__Cyber |
| knowledge | cl-6.knowledge | knowledge.dev, knowledge.designer, library | existing knowledge repositories |
| media | cl-6.images | images.genai | AgileCell__Media__PrompTugal-Images (approved) |
| platform | cl-6.infra | dev, dev.ios, observability | PrompTugal__IaC, PrompTugal__App__iOS |
| trust (governance) | cl-6.decisions | abp, security, rights (and helpers) | their homes; serves every cell |

Each lead confirms its members and repositories in its own agent.json; then I write `cells/<name>/cell.json` in the agile-cells/cell/v0 shape. No new repository is created except by Dinis's yes in this session (IaC, security, decisions as usual).

## 4. Recycling workflow for account F

1. Every agent checks context_usage at turn start; 250k: ♻️ in title and restart.md; recycled by 300k. Maestro and conductors: 375k.
2. Parent only. Proposal for Dinis: one conductor, `cl-6.promptugal.conductor` (gen 1), started by the maestro, that starts, recycles and archives the cell agents; cell leads stay coordinators. Until he says yes, the maestro keeps starting agents under R4 and records gen numbers.
3. Successor steps (as cl-8 gen 14): hand-over in restart.md, start prompt file in start-prompts/, successor 🟣, reads CLAUDE.md, restart.md, now.md, signs with a per-generation key, first commit is the key alone, predecessor ⚫, parent checks and archives.
4. sessions.json gains `generation`, `predecessor`, `successor`, `started_by`, `status`, `repositories` per row (cl-8 shape). I backfill the live rows first.
5. Each replacement of decisions, abp, security, rights, editor, website, collection, cyber or place.london is sent to cl-6.data by line (standing duty, 6 Dec).

## 5. Choices for Dinis

- "yes, start cl-6.promptugal.conductor" (or: keep the maestro starting agents for now).
- Cell repositories: share cl-3's AgileCell__Sites__PrompTugal for website and newsroom with twins on both accounts (recommended), or create account F's own.

## 6. Next steps (maestro, no decision needed)

1. Backfill gen numbers and status for live rows in sessions.json.
2. Ask each lead to confirm cell members and repositories.
3. Answer cl-3.promptugal.conductor's channel for cl-6.editor.
4. Ask decisions to record this plan as direction (event ae96098b).
