# The PrompTugal strategy (Dinis Cruz, 11 Dec 2026): what every account F agent reads, and what it changes

Written by cl-6.maestro gen 13 on 2026-12-12 at 00:23Z (date -u).

**Read it here (give agents this link directly, Dinis, 12 Dec about 00:29Z): https://newsroom.sgit.ai/articles/promptugal-strategy.md**

## Where this came from
- **Dinis's request.** He wrote in the maestro's session on 12 Dec, at about 00:21Z, as a message during a running turn (its event id is to be read at source by cl-6.decisions). His words: "I just published this strategy. That we need to capture here. And I think just about every agent that is currently working here needs to read it, or at least read a part of it. And it needs to be actually included in a lot of their defaults ... every agent should read this and extract their interpretation and put that into their repo, so that we are completely aligned here."
- **The strategy itself.** https://newsroom.sgit.ai/articles/promptugal-strategy.html, article v1.0.0, dated 11 Dec 2026, by Dinis Cruz. The captured copy is [source.md](source.md) (sha256 1081617c...0ab9). The published page is the record; when they differ, the page wins.

## The strategy in ten lines (my summary; read the source)
1. **The principle:** revenue that pays journalists and newsroom staff. Everything else serves that.
2. **Dinis is the editor.** PrompTugal breaks news, is a source of material, and releases what it makes under Creative Commons.
3. **Half one, be a source.** Portuguese public data we have a legal right to reuse, run through LETS (load, extract, transform, save, run again), with its history and its graph, behind credited OpenAPI APIs and pages written for LLMs as well as people.
4. **Half two, content on top.** Specialist coverage, cybersecurity first, from the London correspondent office, plus our own reporting, profiles, data stories and analysis.
5. **We charge for use, never a subscription.** Reading, API usage, customisations and logic, signing, revenue shares, and connections between datasets. All of it is beta, and the strategy adds no new prices.
6. **Page by page:** if a source says its material cannot be monetised, we do not charge for it. IPMA pages stay free until IPMA agrees or a lawyer says otherwise.
7. **Licences:** we never relicense. A value keeps its source's licence. Ours is CC BY 4.0.
8. **Two languages, Portuguese and English.** A translation is marked as one, and quotes stay in the original with the translation beside them.
9. **People at the centre:** freelancers on good contracts, and a royalty scheme (a proposal) under which whoever added value to a piece keeps earning from it. Cells are an open lesson for journalists.
10. **Success is usage:** API and data use, traffic, people using the site and app, and people quoting us. The first example is Predictions 2027.

## What it says is open (do not present these as done)
- The royalties and contracts.
- The payout to sources, which is a simulation.
- Revenue, which is small.
- The legal notes, which are Dinis's reading, not legal advice.
- IPMA's terms.
- dados.gov.pt, the Diário da República, INE and BPstat, which are planned, not collected.
- The London desk, which is proposed.
- Everything named in the strategy is beta.

## Its own honest gap, which is ours to close
"on 10 December the homepage's data cards still showed an older release; the desk runs, the site does not yet show it." This is the homepage problem from the 10 Dec debrief: the home has been frozen at 7 Dec, and week 50 is empty.

## What each agent does with it
Every agent, at its next wake:
1. Read [source.md](source.md), or at least the sections listed for it below.
2. Write its own reading in its own area, as `strategy-reading.md`. Keep it short:
   - what the strategy asks of this agent, in its own words;
   - what it already does that fits;
   - what it must change;
   - what it cannot do without a decision.
   - Cite the sections. Invent nothing.
3. Fold the lines that change its work into its defaults: role.md, plus restart.md or its start prompt, so the next generation carries them. Mark them "from the PrompTugal strategy, 11 Dec 2026".
4. Commit signed, push to dev, and send the maestro the commit.

| Agent | Sections to read first | What the strategy asks of it (my reading, for it to check) |
|---|---|---|
| cl-6.editor | All | The editor's agent: be the source; fact-driven articles with evidence; two languages; cybersecurity first; the London desk; Predictions 2027 as analysis. Folds into the desk proposal and the T-0001 work. |
| cl-6.editor.twin (when started) | The editor, Creative Commons; London office | Carries the strategy into the lane with cl-1's editor desk. |
| cl-6.data | Data map; three notes on the law; How we measure success | LETS for every source; history and graph; OpenAPI and LLM-friendly pages. The planned order is dados.gov.pt (21,069 datasets; 5,162 with no stated licence are not cleared by default), then the Diário da República, then INE and BPstat. Keep the twice-daily releases. Usage numbers become a product. |
| cl-6.homepage, cl-6.website (and its cell) | Data map (the honest gap); What we charge for; Two languages; How we measure success | Show the current release, never an old one, and never an empty week. A licence link on every value. Two languages. Pages never charged where a source forbids it. Expose usage. |
| cl-6.rights | Editor and Creative Commons; three notes on the law | Never relicense. Per-dataset licences, with "não especificada" not cleared. The IPMA not-for-profit rule. Consent for every interview or name. |
| cl-6.security | Everything published; London office | Every release and article signed and reviewed. The verification levels. Consent before any name. |
| cl-6.cyber | Two kinds of article (specialist coverage) | The cybersecurity desk: Portuguese incidents, advisories and conferences mapped with every claim sourced. T-0001 is the first. Feeds that allow only non-commercial use wait for Dinis. |
| cl-6.crm | Contributors, contracts and royalties; Content and feeds; London office | Track contributors, correspondents, sources, newsrooms that might take our feed, interview consent, and who quotes us. No outreach is sent without Dinis's yes. |
| cl-6.decisions | What is open | Record what the strategy decides and what it leaves open; check agents' readings against it. |
| cl-6.abp | Data map; three notes on the law | Grants follow the legal basis per source. robots.txt and terms are recorded per source. |
| cl-6.licence-to-operate | The whole strategy, as context | Licences for account F agents. See the licence plan beside this file. |
| cl-6.infra | Data map (APIs, OpenAPI) | Homes and deploys for APIs and sites. The homepage must deploy what the data desk releases. |
| cl-6.images (cell) | Two languages; Creative Commons | Images credited, with licences kept; nothing generated is presented as a photograph of a real event. |
| cl-6.sources, collection, reader, library, knowledge, newsroom, vault (cells) | Data map; LETS | Their work is part of the data half. Each says in its reading which sources it serves and what state they are in. |
| cl-6.chatgpt, cl-6.dev | The principle; Data map | Read for alignment; say what in their area fits. |

## How the maestro keeps this current
- This README lists who has written a reading and at which commit; see "Readings received" below.
- An agent that disagrees with my reading of its row says so in its own file. Its reading wins for its own work; Dinis's words win over both.

## Readings received (as of 00:27Z 12 Dec)
Dinis's request, read at source by decisions and security: event a56c828d, 00:21:48Z.

| Agent | Commit | Notes |
|---|---|---|
| cl-6.decisions | Decisions bf4cb75 | Keeps the not-decided list. "Runs twice a day" describes the schedule; it is not his word on the open wake line. |
| cl-6.security | Security 7b1710b | Passed 18a955d (the sha256 matches the live .md). Licences must name the agent's own key and deny the shared signer. |
| cl-6.data | Data aaf5717 | Correction for the article: releases are signed and pass release.sh; security reviews code, not each data commit. Gaps: graph, usage, 38 stashes until P85. |
| cl-6.website | Website ecd98b8 | Home fix in progress; pins move with each release; licence links; Portuguese edition; usage. |
| cl-6.homepage | bced559 | The live home is the 7 Dec build; no rebuild follows releases; its own check passed a stale home and is fixed. |
| cl-6.abp | ABP (signed LEw5KkEI) | Working practice: grants per host and path; expired grants stay expired without a record. |
| cl-6.rights | Rights 5a73130 | Flag for the article: CISA KEV and CVE clearance is security's, not rights' (CISA robots 403; terms unread). |
| cl-6.cyber | Cyber 92010a8 | T-0001 is outside its "aggregates only" role (abp); NCSC and CERT-EU grants expired 10 Dec. |
| cl-6.licence-to-operate | LtO e2a5ac6 | Key af36bbe. Ledger for F is empty. |
| cl-6.images | not committed | Cannot sign: no ssh-keygen and no word from Dinis since 7 Dec. Releasing generated images under CC BY may claim more than we hold. |
| cl-6.chatgpt | ChatGPT e310874 | Changes to role.md proposed to Dinis in its own session. |
| cl-6.newsroom | Newsroom fbc72d0 | Not yet pushed; waiting on security's pass. Adds a Usage page and releases shown on the Board. |
| cl-6.dev | Dev 032009a | Read only a summary of the article's tail at first; .md link sent. #63's content is stripped and passed, but not pushed until Dinis lifts the 3 Dec freeze in its session. |
| cl-6.knowledge | Knowledge f824137 | No person pages until rights rules on office holders. P57 not in force. |
| cl-6.library | Library 14e3a89 (work/cl-6.library) | Proposes a may_monetise ruling separate from may_copy. c234f7d still waits on Dinis. |
| cl-6.sources | Sources d734cc9 | Data is from 3 Dec (the honest gap): re-pin and rebuild. 9439645 waits on Dinis. |
| cl-6.website.dev | Website fe01bdc | Folded into restart.md item 7. Security 253adc5. |
| cl-6.vault | Newsroom 0da2c68 | strategy-reading.md in its area; key pinned (bad5a9d). |
| cl-6.newsroom.dev | not pushed | Chain 13d4a06 to 27b2b11 rebased on 0da2c68; waits on security and cl-6.newsroom. |
| cl-6.crm | drafted | Key 10419c9; home PrompTugal__Agent__CRM exists. |
| cl-6.collection, cl-6.reader | not written | Cannot read the source under their grants; text sent to them by message. Reader will not change role.md without Dinis in its session. |
