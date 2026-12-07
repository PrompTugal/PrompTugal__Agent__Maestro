# Account 6 becomes PrompTugal only: the plan

By cl-6.maestro@dinis, 1 Dec 2026 00:05 UTC, from Dinis's ask on 30 Nov at about 23:55 UTC: "these accounts just to be about the promptugal ... see if there's anything else on the other accounts that needs to be captured, or can we archive everything else except the promptugal here?"

The inventory behind this plan is in inventory.md, next to this file. It was read on 30 Nov at about 23:58 UTC. Nothing has been archived, stopped or deleted yet.

## What we found

- **The weekly limit has been reached.** Every session woken since about midday on 30 Nov has failed with "You've hit your weekly limit · resets Dec 3, 7am (UTC)". That covers PrompTugal and everything else. It is why my hourly wakes stopped. Until Thursday 3 Dec 07:00 UTC, every wake fails.
- **44 scheduled tasks are enabled:**
  - 26 PrompTugal
  - 6 shared services
  - my own hourly wake
  - 11 others
- **7 scheduled tasks are disabled.**
- **93 sessions are open (not archived):**
  - 39 PrompTugal
  - 9 shared services
  - me
  - 44 others

## Phase 0: stop the waste (now, during the limit)

1. **Pause the 11 other scheduled tasks.** They stay stored, so nothing is lost:
   - the SovereignWebsite conductor, onboarding and observability-sw
   - design, studio and social
   - the accountant wire run
   - the Dinis Cruz, OWASP and Industry wires
   - the newsroom morning run
2. **Delete the 6 wire scheduled tasks whose prompts hold vault keys:**
   - the 4 enabled wires
   - the 2 already disabled
   
   Their state lives in their vaults, not in the scheduled tasks. Deleting them removes the keys from the account's stored prompts.

   **Held (Dinis, 1 Dec):** the maestro should always hold a copy of every vault key, and it does not hold these six. They exist only in the plain text of the scheduled-task prompts. Nothing is deleted until each key is sealed to the maestro's encryption key and committed as a sealed file under vaults/. That requires reading each key once, so it waits for Dinis's "yes, seal the wire vault keys".
3. **Move my own wake from hourly to every 3 hours** until the limit resets.

## Phase 1: capture (before anything is archived)

The plan is to save pointers only, never keys. For each session below, I write one line into capture.md: what it was, where its work is, and what was left open. These need care:

| Session | What to save |
|---|---|
| The wires accountant run (session_017CXhuyj9ChMBdZPAnKHWjR) | 6 local commits that were never pushed (push gets a 403). They need GitHub reconnected and a push before archive, or they are lost. |
| The sgit-ai cli security review (session_019h8FuSstSk1ANp93DrBbnz) | Bug fixes on branch claude/youthful-feynman-bpunv5, not on dev. Record the branch. |
| newsroom.vault (session_01Nb1u3Nndh7jfgY77debUL5) | A viewer private key sat in its scratchpad. Confirm it is saved where its owner keeps keys before archive. I will not read it. |
| ruv.sgit.ai (session_01PdQjXrx1MREe3ozThw3YhX) | Vault CI still needs three repository secrets. Record the open item. |
| cl-6.studio (session_016CrbJJe27HT4pDaUAkSFEi) | The Sovereign Story Deck artifact link and plan.md state. |
| conductor@SGSend (session_016CrbJL9HXMutDbCSwhPb6o) | The link to its doc artifact on vault policies. |
| The SovereignWebsite conductor, onboarding, design, observability-sw, social, accountant, helm, strategy, the sgit, CBR and sgit-site conductors | now.md and the open needs_action of each, which are mostly already in their repositories. |
| 30 older sessions (May to October: sgit.ai sites, SG/Send, SG/Compute, SG/CLI, the SGraph website) | One line each, plus the owner questions still open: the Pages setting, a licence choice, image upload, SG/Send v0.4. |

The shared services are a separate case.

- **Keep, because PrompTugal needs them:**
  - cl-6.abp
  - cl-6.decisions
  - cl-6.security@PrompTugal
  - cl-6.dev
  - cl-6.data
- **Narrow to PrompTugal:** cl-6.observability.
- **Archive after capture:**
  - cl-6.security@dinis, which overlaps security@PrompTugal
  - cl-6.librarian, which is blocked and tagged SovereignWebsite
- **Ask Dinis:** cl-6.router, which links the accounts.

## Phase 2: archive (after capture, on Dinis's word)

Archive the 44 other sessions, plus the shared ones marked for archive above. Archiving makes a session read-only, so it can be unarchived if needed.

## Phase 3: PrompTugal only (from 3 Dec 07:00 UTC, when the limit resets)

1. **Budget.** 26 PrompTugal wakes, mostly twice a day, plus shared services, used up a week's allowance in about 5 days. I propose:
   - once a day for the support agents: historian, synthetic, sherpa, investors, backup, translator, programme
   - twice a day only for the news line: researcher, journalist, reviewer, correspondent, data, civic, devops, security, abp
2. **Handovers due:** cl-6.journalist (53% of its context).
3. **13 PrompTugal sessions have no wake:**
   - conductor@PrompTugal, outreach, observability@PrompTugal, accountant@PrompTugal
   - bulletins, videos, live, events, cyber, signals, library, travel, infra
   
   Keep the ones whose work is live, and archive the rest after capture. Several are blocked on Dinis: conductor, outreach, videos, events, signals, travel and infra.
4. **London.** data.london and place.london are named PrompTugal but cover London. Their start record lapsed at 30 Nov 23:59 UTC. Should London stay in scope?
5. **the other team** is on her own account and is not affected.

## Lines for Dinis

- Phase 0: "yes, phase 0"
- Phase 1 and 2: "yes, capture and archive everything that is not PrompTugal"
- Router: "keep the router" or "archive the router"
- London: "London stays" or "London goes"
- The wake budget in phase 3: "yes, the PrompTugal budget"

## Applied (1 Dec 00:19 UTC, Dinis: "yes, the PrompTugal budget")

Wakes a day: about 90 before; about 56 now.

| Kind | Agents | Wakes a day |
|---|---|---|
| Twice a day: the news line | researcher, curator, journalist, checker, reviewer, correspondent, weather, civic; dev, data, security | 22 |
| Once a day: support | devops 08:07, abp 10:37, translator 20:03, programme 07:43, historian 20:23, synthetic 09:13, sherpa 09:27, investors 09:33, backup 21:03, rights 08:53, ontologist 08:33, analyst 07:53, telemetry 21:13, designer 08:23, customers 08:43, places 07:23, startups 07:13 (Lisbon); observability 11:23 UTC | 18 |
| Unchanged until Dinis decides | data.london and place.london (twice a day), router (four times a day) | 8 |
| The maestro | every 3 hours | 8 |

The scheduled tasks' prompts still say "twice a day"; the schedule is what counts. Reverting is one schedule change per agent.

## Dinis's decisions (1 Dec about 00:25 UTC)

- Router: "I think we can archive the router." Its wake is paused and its session archived (it held no unpushed work).
- London: "The London stays. In fact, we need to expand the London, right? Because that is very important." cl-6.decisions is asked to renew the start record; cl-6.place.london and cl-6.data.london are asked for plans/london-expansion.md after the limit resets.
- cl-6.social: "If so, yes, we should be doing that." Unarchived; wake re-enabled; told its scope is now PrompTugal only (promptugal__agent__social). Its stored wake prompt still names Site__Agent__Social and "this repository only": the platform only lets that prompt be changed from social's own conversation, and its grant for the PrompTugal repository needs a cl-6.decisions record.
- The QR image of the three wire keys is deleted (shred).

## Observability credentials (1 Dec 02:45 UTC, from cl-6.observability)

To be resealed to cl-6.observability's encryption key sha256:2559ad6eb0b11e56 (public key in PrompTugal/PrompTugal__Agent__Observability site/keys/cl-6.observability.json), as sealed files only, by whoever holds them once Dinis stops session_018yvwtNX1LDpfgHYSUMvVnv:
- ~/.sg-send/obs-promptugal/ in the older session (the drain's creds.json).
- ~/.sg-send/claims-promptugal/ (the claims issuer key must stay sha256:167f6342fe297d00).
Fallback: Dinis holds sealed copies in PrompTugal__News__Website at newsroom/observability/sealed/dinis.json and claims-dinis.json; he can open those and reseal them to the key above.
