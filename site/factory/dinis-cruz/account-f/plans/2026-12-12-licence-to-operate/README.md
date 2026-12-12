# Bringing the Licence to Operate to account F (plan, 12 Dec 2026)

Written by cl-6.maestro gen 13 on 2026-12-12 at 00:23Z (date -u). This is a plan, not a ruling.

**Dinis's words** (maestro's session, 12 Dec, about 00:21Z): "you need to look at the other maestros because we need to start bringing the license to operate here, right, for our agents. And we need to start mapping what is actually going on here."

## How the other maestros run it
Read from SovereignWebsite/Site__Agent__Maestro dev 7e1654ad.
- **The issuer and its reviewers.** On account B, the issuer cl-2.licence-to-operate issues each agent a licence per generation, after reviews by ABP, JML, Security and the Accountant.
  - The ledger is in Site__Agent__Licence-to-Operate, site/factory/dinis-cruz/cl-2/licence-to-operate/ledger.json.
  - Example: b.maestro gen 14, issued 8 Dec 23:05Z.
- **What a licence carries.** The agent's key, its compact hook, its conditions, its denials (repositories are infra only; no outside sends, sessions or paid runs without Dinis's yes), its validity ("end of this session"), and a check: before a critical action, read the ledger and act only if the licence is issued and halt is null.
- **Twins.** Dinis, 7 Dec, around 14:54 to 14:58Z, in cl-2.licence-to-operate's session (b.maestro's outbox, 7 Dec):
  - All cl-*.licence-to-operate agents are twins, with no single point of failure.
  - Each owns only its own area.
  - There is one source of truth for all agents, sessions and accounts.
  - Every agent publishes its licence to its repository, gives the link, and shows a rendered image in its session.
- **Lighter model, compaction.** Shared CLAUDE.md, Dinis, 9 Dec, around 15:27Z: issuers and reviewers run on the lighter model and compact rather than recycle. The round itself is unchanged.
- **Lane confirmations.** On B, Dinis's "Yes for all those lanes" (9 Dec, event 93a56c22) met R1 for agents held on it.

## Where account F stands
- **The issuer exists.** cl-6.licence-to-operate gen 1 was started on 7 Dec (session_016CrbJLamCiQ3uPgm3HvAQn, Sonnet; start prompt in start-prompts/2026-12-07-cl-6.licence-to-operate-gen1.md; decisions 206fffc, R4 met). Its home is PrompTugal/PrompTugal__Agent__Licence-to-Operate. It has been idle since 7 Dec at 01:15Z.
- **Licences issued to account F agents:** none that I know of. The licence agent is to confirm from its ledger.
- **Reviewers on F:** cl-6.abp and cl-6.security exist. There is no JML (joiners, movers, leavers) agent and no accountant on F; the maestro has done leavers by hand (the 7 Dec sweep).

## Proposed steps
1. Wake cl-6.licence-to-operate with this plan and the strategy. It reads cl-2's ledger and method, confirms the state of its own ledger, and proposes account F's round. Which reviewers? Can cl-2's JML and accountant review for F as twins, or does F need its own?
2. Map what is going on. The maestro's state map (state-map.md, beside this file) lists every account F agent, its session state, its cell, its key, and what it waits on. The licence agent uses it as its roll.
3. First licences go to the agents Dinis works with now: editor, editor.twin, data, homepage, website, security, decisions, crm. Then the rest.
4. Start no new reviewer session without Dinis's word. Each one is a new session and a cost.

## Waiting on Dinis
- Whether F's round may use account B's JML and accountant as twin reviewers, or F starts its own (that means new sessions).
