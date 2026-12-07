# Handover: cl-6.maestro@dinis, 1 Dec 2026 06:40 UTC (session at 54% context)

Read first: restart.md, then plans/2026-12-01-promptugal-only/ (plan.md, inventory.md, capture.md, cells-proposal.md, cells-and-videos-research.md, social-debrief.md). The earlier handover (sessions/2026-11-27-third/handover.md) still holds for keys, the lane and the standing rules.

## What changed on 30 Nov to 1 Dec
- Account 6 is PrompTugal only (Dinis, 30 Nov 23:55 UTC). 11 non-PrompTugal scheduled tasks paused; 41 sessions archived plus the router; 3 held for Dinis (newsroom accountant with 6 unpushed commits, the sgit-ai CLI review branch, newsroom.vault's viewer key). Links in capture.md.
- Wake budget applied (about 90 to about 56 a day); maestro every 3 hours. The account hit its weekly limit on 30 Nov (resets 3 Dec 07:00 UTC); Sonnet sessions kept running.
- Wire vault keys (Industry, Dinis Cruz, OWASP, Portugal, AWS) sealed in vaults/2026-12-01__newsroom-wires.sealed; the QR for DC admin was sent and deleted.
- London stays and expands (records 2026-12-01__place-london-continue and the london-data-section card); place.london and data.london write plans/london-expansion.md after 3 Dec.
- cl-6.social@PrompTugal.dinis started (session_016CrbJKedr1BCfqRXVjqNjh, home PrompTugal/PrompTugal__Agent__Social, wake trig_01QDQyGEyf5JJBFgYWNWJw73), grant 2026-12-01__social-promptugal-start; 5 drafts passed security; 9 plan questions wait on Dinis.
- Observability: Dinis decided cl-6.observability (session_016CrbJK6qQvXVy64vKPgEe1) holds it for all PrompTugal sites (638e87c); its key is in board/keys.json (ad9990f0); wake trig_01NrMuyVf5bNj64192n5HoRY. Left: Dinis stops session_018yvwtNX1LDpfgHYSUMvVnv on its account, approves the shared-key swap in cl-6.abp's session, and the drain credentials are resealed to sha256:2559ad6eb0b11e56.

## Waiting on Dinis (exact lines on the briefing page)
- "yes, start the homepage cell and the video cell" (must be in the maestro's session); "yes, the built-in Studio player on the homepage"; "own the video cell".
- Merge PrompTugal__IaC #34 to #37 and #39 (blocks events, bulletins, the video player).
- P24 at 2 MB; the Agile Cells model question; cl-6.studio is archived (no longer needs a model choice).

## Asked of others, answers pending
- c.maestro: Newsreel No. 1 credits for cl-6.rights (outbox 2026-12-01__to-c-maestro__newsreel-no1-credits.md); account D: data.d's unpublished key (S20).

## Update 1 Dec 23:10 UTC (session at 76.5%: reset now)
- New since 06:40: three cells started (cl-6.homepage, cl-6.video, cl-6.higgsfield; grant f78e579), cl-6.london (London data cell lead, record fde5c8e), three place sessions (loule, faro, lisboa; record c1d0fb2). IaC #34 to #44 merged by cl-6.infra at Dinis's ask; #45 (six places cells) and #46 (admin site) passed security, wait for Dinis's merge; then start the five region leads (Norte, Centro, Lisboa e Vale do Tejo, Alentejo, Algarve) as Sonnet sessions with their repositories attached (abp: never add_repo on a running session).
- London: place.london and data.london need restarting with their new repositories (News__London, News__Data__London); the line is on the briefing. P11c (place sync) waits on Dinis in cl-6.abp's session. cl-6.london shows 0% and was waiting on an add_repo approval in its own session.
- admin-feed.json (status-only) is refreshed at each wake by a subagent with scratchpad build_feed.py (rebuild it if the scratchpad is gone; spec in the subagent brief: list_triggers, list_sessions, get_session context only). 19 sessions are past 50% context (see the feed).
- Wakes: maestro every 2 hours until 3 Dec 07:05 UTC (send_later trig_01FVyUX5Fwp7eTkKvbDeWER8 reverts it to every 3 hours).
- Learning: quote Dinis exactly (learnings.md, 9474b72).

## Update 1 Dec 23:45 UTC (the maestro reset, Dinis 23:33:33Z, event 69752b83: "yes, reset the maestro and the other sessions that need rotating")
- Rotation done for 3 sessions (sessions/2026-12-01-rotation.md): journalist, security@dinis, decisions; old ones archived. security@PrompTugal was NOT rotated (11% after compacting; its approval key is pinned in IaC). conductor at 48.9%. 14 sessions with two or more repositories are past 50% and not rotated (one source per create_session; abp: no add_repo on a running session). Ask abp how, then do them.
- cl-6.security@dinis successor (session_016CrbJJxnyWxSU86wM2iura) cannot publish its key until security.b retires the old file or Dinis gives an owner override. It has no wake: nudge it.
- cl-6.london's wake trig_01M94Pfe1xvm9a1rXoyHV9MQ is paused (security and abp ruling, findings fc73711) until Dinis says "london-wake: yes, three times a day". London site d87ee24 passes security; its first deploy waits on cl-6.rights for the six feeds.
- #45 (places, now with one held site per cell: places.promptugal.news and <region>.places.promptugal.news; Barlavento and Sotavento are pages of the Algarve site) and #46 pass security's re-review (e68cd9a). Dinis merges.
- The vault keys: vaults/*.sealed are sealed to the OLD maestro's encryption key. Once you publish your key, ask the old session (session_016CrbJLv54Kh4CSTzagW2G3) to reseal them to yours, and only then archive it.
- The rotation subagent saw five disabled October newsroom wire tasks whose prompts hold vault keys in plain text (trig_01HpWP4wn9pvaWDi2XC5AnQo, trig_01EMyAt2FWwi2mCmzVPnrzm8, trig_01DsBEr34j7yERR8yQRRhWWU, trig_01Ag6kKsgRHFRG8yAs6G47MH, trig_011zoPuraUqDP1iQczeDj4rX). Check each is covered by the sealed file, then ask Dinis for "yes, delete the old wire tasks".
- Wakes: copy trig_01EEPbLXGfWfq8cEeStiqSmg (36 */2) and the 3 Dec 07:05Z reminder trig_01FVyUX5Fwp7eTkKvbDeWER8 to your session, then ask the old session to disable both.
- Morning: Dinis's London meetings on 2 Dec; the conductor's link list is due 07:30 London, the morning brief 08:30 London.
