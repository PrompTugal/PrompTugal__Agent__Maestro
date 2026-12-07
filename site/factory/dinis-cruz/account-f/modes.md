# Account 6 (cl-6): real-time mode

In force since 2 Dec 2026, about 13:05 UTC, at Dinis's words in the maestro's session: "since this will allow us to have a very small number of agents running on a schedule, and all other agents firing up via the conductor". Adapted from cl-1.conductor.crm's modes page (https://conductor.agents.sovereignweb.site/factory/dinis-cruz/cl-1/conductor.crm/modes.md).

## Who runs on a schedule (the small set)
| Agent | Wake | Why |
|---|---|---|
| cl-6.maestro@dinis | trig_019NXT1SPbPdGfnz3npBesZt, every 4 hours at :36 (heartbeat) | routes anything waiting, lists stuck work |
| cl-6.observability@PrompTugal.dinis | trig_01E7vLmUeBJyAXDBiPYM6B1M, 10:53 Lisbon | site visits and status pages |
| cl-6.observability@dinis | trig_01VButwpkuVipNvSMv9BSWex, 11:23 UTC | session watcher: flags stuck sessions to the maestro |
| cl-6.security@PrompTugal.dinis | trig_01BUpw79RhptKc9Y4AXotyZj, 9:47 and 20:47 Lisbon | safety net: reviews every push |
| cl-6.data@PrompTugal.dinis | trig_011suoS9idWhUVuJnSyymFKb, 7:03 and 18:03 Lisbon | data collectors feed the site |
| cl-6.data.london, cl-6.place.london | trig_01D5MtHfannrGaaAtzxdNxDo, trig_01VWwNuhgsJs23ehwqaaq1HT | London, kept on at Dinis's word for his meetings (2 Dec); off when he says |
| cl-6.homepage, cl-6.abp | trig_01DhEHhLtSEtLYVQKq9Jt2bf, trig_01MzAd3PsDG8FtCVSxpCyCHT | still on: turning them off was refused by the maestro session's permission check (13:02 UTC); off at Dinis's word |

Everything else is woken by the maestro, by message to its session, with one clear item.

## The agents' rule
Dinis may talk to any agent directly. When he does, that agent:
1. messages cl-6.maestro@dinis at once with his words quoted and the time, what it will do, and anything that needs another agent or a decision;
2. messages the maestro again when it is done or blocked (that message wakes the maestro);
3. otherwise stays quiet. Agents message each other directly for work already agreed (briefs, reviews), copying the maestro only on what finishes or blocks.

## The maestro's rule
Do as little as possible; delegate to the agents' own sessions (not sub-agents). For each event: read every notification; turn Dinis's words into one item for the right agent or a short choice for Dinis (recommended first); wake the next agent when a piece finishes; record Dinis's answers (cl-6.decisions); tell Dinis only what changed or needs him. Never wake an agent "just in case". Refresh when context is heavy: now.md, restart.md, new session, tell every live agent the new id.

## Limits
- Every start, every new wake and every new grant still needs Dinis's words by name (cl-6.abp R4). Waking an existing session by message is neither.
- An agent whose permission check refuses send_message cannot keep the maestro informed: Dinis approves it once in that session.
- Security reviews: website, keys and pages go to cl-6.security@PrompTugal.dinis (session_016CrbJKgXxEmneR8fKwoPhS); IaC and account 6's panel to cl-6.security@dinis (session_016CrbJJxnyWxSU86wM2iura).

## Switching back
Re-enable the paused wakes (lists: plans/2026-12-02-sourced-local-news/paused-wakes.md and refresh.md) at Dinis's word, tell the agents their wakes are back, and write the mode at the top of now.md.
