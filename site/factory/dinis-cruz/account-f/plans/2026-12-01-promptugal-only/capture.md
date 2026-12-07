# Account F: capture of OTHER sessions before archive

Written on 1 Dec 2026 by a helper of cl-6.maestro@dinis (session_016CrbJLv54Kh4CSTzagW2G3), after Dinis said this account is now only for PrompTugal and the non-PrompTugal sessions should be archived once anything unpublished has been looked at. Input: inventory.md in this folder, rows classed OTHER (44 sessions). PROMPTUGAL, SHARED and the maestro's own session were not touched; no scheduled task was changed and no message was sent to any session.

Sources: get_session on each of the 44 sessions (1 Dec 2026, about 00:20 UTC), and list_events (assistant and result events, last turns only) on the three held sessions. "Not reported" means the session record has no unpushed_work flag or no current branch (older sessions predate the flag). Summaries are paraphrased. Where a summary mentions a key, only that fact is recorded. Archiving is reversible with unarchive_session.

## Counts

| What | Count |
|---|---|
| OTHER sessions in inventory.md | 44 |
| Captured (get_session read) | 44 |
| Held for Dinis, not archived | 3 |
| Archived | 41 |
| Archive errors | 0 |
| OTHER sessions with unpushed_work true | 1 (@newsroom.accountant, held) |

## Held for Dinis to look at

These three are not archived. Only one OTHER session reports unpushed_work true (the newsroom accountant); the other two were held by name.

### @newsroom.accountant: the wires' run costs (session_017CXhuyj9ChMBdZPAnKHWjR)

- What is unpublished: 6 local commits on `dev` in SGit-AI/SGit-AI__Website__Newsroom, ahead of `origin/dev`. They hold the public run-cost ledger for 25, 27, 28, 29 and 30 Nov (153 runs, $152.50 in total; $3.70 on 30 Nov), the rebuilt pages, and a merged release note `v999.0.0.md` covering those days. The session had already merged the remote (18 commits ahead, mostly regenerated pages, taking the remote side on conflicts) and `validate.js` passed. Last commit: "@newsroom.accountant: the runs of 30 November".
- Push error: `git push -u origin dev` was refused by GitHub with a 403, twice on 30 Nov (07:44 UTC). The session did not try to get round it.
- Also lost, per the session: the newsroom morning run's release of 30 Nov was only committed in that run's own container, which is to be reclaimed, so it is gone unless re-run.
- Other owner items it listed: WebFetch must be allowed for newsroom.sgit.ai, pypi.org and github.com for the Dinis Cruz Wire; the Industry Wire still lacks a reader lane read key (a key is mentioned; not copied); the ledger has no runs for 22 Oct and 26 Nov.
- What Dinis would need to do: restore GitHub push access for SGit-AI/SGit-AI__Website__Newsroom (reconnect GitHub at claude.ai/connect-github, or have an org owner install the Claude GitHub App), then resume this session (it stays live) and ask it to run `git push -u origin dev`. If the newsroom is no longer wanted, he can decide to drop the 6 commits and then archive it. Note the account is on its weekly limit until 3 Dec 07:00 UTC, so a resumed turn fails before then.

### sgit-ai cli, security review (session_019h8FuSstSk1ANp93DrBbnz)

- What is unpublished: nothing is local only. The work is pushed to the remote branch `claude/youthful-feynman-bpunv5` in SGit-AI/SGit-AI__CLI, which is nine commits ahead of `dev` (working tree clean, last push fc160fc on 13 Oct). It is not yet on `dev`.
- What the branch holds: review of the `dev` changes with 8 of 13 findings fixed (installer trust in the release API, AI gate exemption rule, non-loopback bind warning); four reported bugs fixed with attack tests (TM-F37 to F40), one accepted as git-like (TM-R41); a no-behaviour-change refactor; coverage from 89% to 90% with 166 new tests. The write-up is `team/humans/dinis_cruz/claude-code-web/10/13/quality-release__review-and-refactor.md` on that branch, and all 13 findings are in `review/findings/differential-review-2.json`.
- No push error: the session stopped because two things are the owner's.
- What Dinis would need to do: provide the Anthropic API key the AI gate needs (a key is mentioned; not copied), and merge or push `claude/youthful-feynman-bpunv5` into `dev` (for example by a PR from that branch). Open items for a developer are listed in the brief (serve push overwrites a browser-made branch, self-attesting gates, unpinned image and package).

### @newsroom.vault (session_01Nb1u3Nndh7jfgY77debUL5)

- What is published: v0.12.88 ("the vault, opened") is live on newsroom.sgit.ai from branch `claude/great-tesla-3r4pfr` pushed to `dev` on 17 Oct; the session checked every page returned 200. The CI release tag was skipped because test_wire (the Portugal wire map check, not this session's work) fails on `dev`.
- What is not saved: the session's last message says the private key of the shared viewer vault exists only in a file in that session's own scratchpad (`viewer-publish.err`), that the file goes when the container is reclaimed, and that neither key is in the repository (only the viewer's public read key is committed). It does not say the key was saved anywhere else. A key is mentioned; not copied, and the file was not read.
- What Dinis would need to do: decide whether he still needs to update the viewer vault. If so, resume this session and have the key moved to his own safe store (if the container still has the file; the session has been idle since 17 Oct, so it may not), or otherwise republish the viewer under a new vault key. If not, it can be archived.

## All 44 OTHER sessions

### 1. cl-6.conductor@SovereignWebsite.dinis

- Session: session_016CrbJMEoSe4amZo797Zpta
- Repository: SovereignWebsite/Site__Agent__Conductor (dev)
- Bucket: FAILED
- Last updated (UTC): 2026-11-30 18:48
- Unpushed work: false
- Current branch: dev
- Recent action: Last turn failed: weekly limit, resets 3 Dec 07:00 UTC.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 2. cl-6.onboarding@SovereignWebsite.dinis

- Session: session_016CrbJL9nXnBiLGoiXLGM2N
- Repository: SovereignWebsite/Site__Agent__Onboarding (dev)
- Bucket: FAILED
- Last updated (UTC): 2026-11-30 16:08
- Unpushed work: false
- Current branch: dev
- Recent action: Last turn failed: weekly limit, resets 3 Dec 07:00 UTC.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 3. cl-6.design@dinis

- Session: session_016CrbJN8TyFQTFEyKbVKSXf
- Repository: SovereignWebsite/Site__Agent__Design (dev)
- Bucket: FAILED
- Last updated (UTC): 2026-11-30 20:41
- Unpushed work: false
- Current branch: dev
- Recent action: Last turn failed: weekly limit, resets 3 Dec 07:00 UTC.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 4. cl-6.studio@SovereignWebsite.dinis: Studio for SovereignWebsite

- Session: session_016CrbJJe27HT4pDaUAkSFEi
- Repository: SovereignWebsite/Site__Agent__Studio (dev)
- Bucket: FAILED
- Last updated (UTC): 2026-11-30 20:18
- Unpushed work: false
- Current branch: dev
- Recent action: Last turn failed: weekly limit, resets 3 Dec 07:00 UTC.
- Needs action: none
- Links: Sovereign Story Deck https://claude.ai/artifact/9Fqvvhuqsje4TmpYHWmTJ7
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 5. cl-6.observability-sw@SovereignWebsite.dinis

- Session: session_016CrbJLxxCM4FYbD8NdRvQV
- Repository: SovereignWebsite/Site__Agent__Observability (dev)
- Bucket: BLOCKED
- Last updated (UTC): 2026-11-30 08:14
- Unpushed work: false
- Current branch: dev
- Recent action: Pilot pieces pushed as 8dea414 in drafts/pilot-pieces.md, nothing live.
- Needs action: Waits on an answer to plan.md section 5 (observability.b and Dinis), then a first pilot site.
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 6. cl-6.social@dinis

- Session: session_016CrbJMyN2aLFYQ5HJR3HqP
- Repository: SovereignWebsite/Site__Agent__Social (dev); PrompTugal/promptugal__agent__social
- Bucket: BLOCKED
- Last updated (UTC): 2026-11-30 08:48
- Unpushed work: not reported
- Current branch: dev
- Recent action: "Signed" draft held.
- Needs action: Waits on the ElevenLabs Music licence question for "Signed" and caption approval.
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 7. cl-6.accountant@dinis

- Session: session_016CrbJKYfRDvxNCKWagJ9Sc
- Repository: SovereignWebsite/Site__Agent__Accountant (dev)
- Bucket: REVIEW_READY
- Last updated (UTC): 2026-11-26 17:58
- Unpushed work: false
- Current branch: dev
- Recent action: Onboarded, figures held, was correcting now.md then logging M17.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 8. cl-6.website@sgit.dinis

- Session: session_016CrbJJBxxMtZtCXzFBB9Nf
- Repository: SGit-AI/SGit-AI__Website
- Bucket: REVIEW_READY
- Last updated (UTC): 2026-11-27 01:43
- Unpushed work: false
- Current branch: dev
- Recent action: Push access and keys set up; site map and report were next.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 9. cl-6.conductor@SGSend.dinis

- Session: session_016CrbJL9HXMutDbCSwhPb6o
- Repository: the-cyber-boardroom/SGraph-AI__App__Send (dev)
- Bucket: COMPLETED
- Last updated (UTC): 2026-11-27 02:03
- Unpushed work: false
- Current branch: claude/sg-api-vault-map-016CrbJL9HXM
- Recent action: Added a temporary edit-key section to the vault policies doc (write-key scope, manifest cache fix, grant format); no code.
- Needs action: none
- Links: Doc "Vault behaviour policies: zones, grants and PKI" https://claude.ai/artifact/S2BGBAnne6gz157SNaY1bS
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 10. cl-6.conductor@CBR.dinis

- Session: session_016CrbJMcK18EPwejc2vhzB5
- Repository: SovereignWebsite/Site__Agent__Conductor (dev); SovereignWebsite/site__startups__the-cyber-boardroom
- Bucket: REVIEW_READY
- Last updated (UTC): 2026-11-26 16:40
- Unpushed work: false
- Current branch: dev
- Recent action: Waiting on cl-6.router to deliver a notice to startups.b.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 11. cl-6.conductor@sgit.dinis

- Session: session_016CrbJJApzXjpoWrGMpA4u9
- Repository: SovereignWebsite/Site__Agent__Conductor (dev)
- Bucket: COMPLETED
- Last updated (UTC): 2026-11-27 01:43
- Unpushed work: false
- Current branch: dev
- Recent action: Found the CLI retry loop misses the server write race; fix pushed to dev as 810cd75. Server conditional write and batching decisions left to Dinis.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 12. cl-6.strategy@dinis

- Session: session_016CrbJKwZL7zgYhVwDosQsT
- Repository: SovereignWebsite/Site__Agent__Strategy (dev)
- Bucket: REVIEW_READY
- Last updated (UTC): 2026-11-25 23:18
- Unpushed work: false
- Current branch: dev
- Recent action: Confirmed push to Site__Agent__Strategy works.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 13. cl-6.helm@dinis

- Session: session_016CrbJMrS4XKpxUPGCj2Yhf
- Repository: SovereignWebsite/Site__Agent__Helm (dev)
- Bucket: BLOCKED
- Last updated (UTC): 2026-11-25 23:09
- Unpushed work: false
- Current branch: dev
- Recent action: Proposed a plan.
- Needs action: Waits for a go-ahead on that plan.
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 14. @newsroom.accountant: the wires' run costs

- Session: session_017CXhuyj9ChMBdZPAnKHWjR
- Repository: SGit-AI/SGit-AI__Website__Newsroom (dev)
- Bucket: BLOCKED
- Last updated (UTC): 2026-11-30 07:44
- Unpushed work: TRUE
- Current branch: dev
- Recent action: Push refused with 403; 6 dev commits local.
- Needs action: Reconnect GitHub for the repo or have an org owner install the Claude GitHub App.
- Links: none
- Archive: HELD (not archived; see "Held for Dinis to look at")

### 15. ruv.sgit.ai

- Session: session_01PdQjXrx1MREe3ozThw3YhX
- Repository: SGit-AI/SGit-AI__Website__Ruv (dev)
- Bucket: COMPLETED
- Last updated (UTC): 2026-10-15 08:03
- Unpushed work: not reported
- Current branch: dev
- Recent action: ruv.sgit.ai live and verified; keys handed over in an attached file (a key is mentioned; not copied); vault CI needs three repo secrets.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 16. newsroom.sgit.ai, write article

- Session: session_01Pi4ycRPnDCg1ef8Yq7Jggj
- Repository: SGit-AI/SGit-AI__Website__Newsroom
- Bucket: COMPLETED
- Last updated (UTC): 2026-10-14 15:38
- Unpushed work: not reported
- Current branch: claude/compassionate-meitner-9o5uai
- Recent action: Working branch level with dev at v0.12.40, pushed and clean.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 17. @newsroom.ux

- Session: session_01LciV6TkbKRgdxynAwMSM2f
- Repository: SGit-AI/SGit-AI__Website__Newsroom; SGit-AI/SGit-AI__Website__Newsroom__API
- Bucket: COMPLETED
- Last updated (UTC): 2026-10-18 14:49
- Unpushed work: not reported
- Current branch: not reported (outcome branch claude/exciting-mendel-hsis1h)
- Recent action: Reading-progress features shipped and released as v0.12.110.
- Needs action: none
- Links: Design Lab Review https://claude.ai/artifact/BiKGWxFx6EoSe27rSXgCUJ
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 18. api.newsroom.sgit.ai

- Session: session_01JhLQ6MiJuTv6FGLNT8TQ5P
- Repository: SGit-AI/SGit-AI__Website__Newsroom; SGit-AI/SGit-AI__Website__Newsroom__API
- Bucket: COMPLETED
- Last updated (UTC): 2026-10-17 11:12
- Unpushed work: not reported
- Current branch: not reported (outcome branch claude/confident-hopper-ot37nz)
- Recent action: Newsroom API article and figures built on the API site (/about/newsroom-api/); 15 tests passed.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 19. @newsroom.vault

- Session: session_01Nb1u3Nndh7jfgY77debUL5
- Repository: SGit-AI/SGit-AI__Website__Newsroom
- Bucket: COMPLETED
- Last updated (UTC): 2026-10-17 10:05
- Unpushed work: not reported
- Current branch: claude/great-tesla-3r4pfr
- Recent action: Vault viewer and debrief published to newsroom.sgit.ai; test_wire red on dev; summary says a viewer private key sits in the scratchpad and should be saved (a key is mentioned; not copied).
- Needs action: none
- Links: none
- Archive: HELD (not archived; see "Held for Dinis to look at")

### 20. newsroom.sgit.ai, industry wire

- Session: session_012upJe5DoHF9CNdwjQPdXqX
- Repository: SGit-AI/SGit-AI__Website__Newsroom
- Bucket: REVIEW_READY
- Last updated (UTC): 2026-10-16 23:13
- Unpushed work: not reported
- Current branch: claude/affectionate-einstein-v76nf7
- Recent action: Dinis Cruz Wire published nothing; it was to recheck in 45 minutes.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 21. sgit-ai cli, security review

- Session: session_019h8FuSstSk1ANp93DrBbnz
- Repository: SGit-AI/SGit-AI__CLI; SGit-AI/sgit-ai__website__threat-modeling
- Bucket: BLOCKED
- Last updated (UTC): 2026-10-13 16:04
- Unpushed work: not reported
- Current branch: claude/youthful-feynman-bpunv5
- Recent action: Reviews, 4 bug fixes with attack tests, coverage 89 to 90%.
- Needs action: Wants an Anthropic key for the AI gate (a key is mentioned; not copied), then a push of this branch to dev.
- Links: none
- Archive: HELD (not archived; see "Held for Dinis to look at")

### 22. sgit.ai, fable, website refactor

- Session: session_01N1Caum5CvfVAJadKNFjGms
- Repository: SGit-AI/SGit-AI__Website
- Bucket: COMPLETED
- Last updated (UTC): 2026-10-11 16:22
- Unpushed work: not reported
- Current branch: claude/exciting-heisenberg-bbcoid
- Recent action: Transition brief and 54-page mapping drafted; seven decisions open.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 23. abp.sgit.ai website (RiskMandate)

- Session: session_01A4h7R72BhZLGUsDJHhXdKj
- Repository: SGit-AI/SGit-AI__Website__ABP
- Bucket: REVIEW_READY
- Last updated (UTC): 2026-09-12 13:01
- Unpushed work: not reported
- Current branch: claude/amazing-shannon-g8q3ok
- Recent action: Ontology graph rebuild: 11 new edges proposed, 2 vocabulary findings.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 24. Store.sgit.ai website setup

- Session: session_01XTTKgGhMgDqdsP5VsVb4Ja
- Repository: SGit-AI/SGit-AI__Website__Store
- Bucket: COMPLETED
- Last updated (UTC): 2026-09-10 22:21
- Unpushed work: not reported
- Current branch: claude/clever-knuth-jvx0hh
- Recent action: Repo set up with CI and auto-tag; ready to deploy.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 25. Chrome extensions website setup

- Session: session_01V6mCnsi8s9bhKR9fEXf5mj
- Repository: SGit-AI/SGit-AI__Website__Chrome-Extensions
- Bucket: COMPLETED
- Last updated (UTC): 2026-09-09 12:19
- Unpushed work: not reported
- Current branch: claude/chrome-extensions-website-hjnlhj
- Recent action: Site built and deployed; v0.1.0 live at chrome-extensions.sgit.ai, CI green.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 26. teams.sgit.ai

- Session: session_01KASUMZJTDuhWE94WbCTb2i
- Repository: SGit-AI/SGit-AI__Website__Teams
- Bucket: COMPLETED
- Last updated (UTC): 2026-09-08 15:38
- Unpushed work: not reported
- Current branch: claude/teams-sgit-website-setup-j8i8sp
- Recent action: teams.sgit.ai live, CI, tag and deploy checked; asked whether to open a PR or keep going.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 27. threat-modeling.sgit.ai

- Session: session_01KkdKQ6SqC2QotHr3yTqGHj
- Repository: SGit-AI/SGit-AI__Website__Threat-Modeling
- Bucket: BLOCKED
- Last updated (UTC): 2026-09-09 11:53
- Unpushed work: not reported
- Current branch: claude/thread-modeling-website-h9gswm
- Recent action: Last round built and pushed to dev.
- Needs action: Waits for feedback or the next round, starting with the closure-pass content on /admin/comms.html.
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 28. twins.sgit.ai website setup

- Session: session_01TZTnHEguHSsBSZz1uZV3sc
- Repository: SGit-AI/SGit-AI__Website__Twins
- Bucket: REVIEW_READY
- Last updated (UTC): 2026-08-25 13:33
- Unpushed work: not reported
- Current branch: claude/twins-sgit-website-setup-ff2k4k
- Recent action: Site built (12 pages, CI and naming checks), on dev and the claude/twins branch.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 29. nfrs.sgit.ai website setup

- Session: session_01TNJH9WHZNW8W93xKbhSSaR
- Repository: SGit-AI/SGit-AI__Website__NFRs
- Bucket: REVIEW_READY
- Last updated (UTC): 2026-08-25 13:41
- Unpushed work: not reported
- Current branch: claude/nfrs-sgit-website-setup-dcv92v
- Recent action: Site shipped, 26 pages live, CI green, three judgement calls flagged.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 30. skills.sgit.ai

- Session: session_018SHXq9ZACYQoBwAcPCx79r
- Repository: SGit-AI/SGit-AI__Website__Skills
- Bucket: REVIEW_READY
- Last updated (UTC): 2026-08-26 18:42
- Unpushed work: not reported
- Current branch: claude/new-sgit-website-zudqre
- Recent action: Site v0.1.0 shipped, CI was running.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 31. llms.sgit.ai

- Session: session_01K7RDMzjU1Hn1tKGi3Nq9J3
- Repository: SGit-AI/SGit-AI__Website__LLMs
- Bucket: REVIEW_READY
- Last updated (UTC): 2026-08-26 14:34
- Unpushed work: not reported
- Current branch: claude/new-sgit-website-ghq7vr
- Recent action: Phase 4 (vault holds token references, not raw keys) not yet shipped.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 32. coding.sgit.ai

- Session: session_01Gz6w93DWdQBZ2zFaUnBjr9
- Repository: SGit-AI/SGit-AI__Website__Coding
- Bucket: BLOCKED
- Last updated (UTC): 2026-08-25 11:39
- Unpushed work: not reported
- Current branch: claude/new-sgit-website-q3103n
- Recent action: Deploy job fails because the github-pages environment is not set up.
- Needs action: Set the repo's Pages source to GitHub Actions.
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 33. sg-compute.sgit.ai

- Session: session_0147nZcWQ2voSuNLDXLSJm5o
- Repository: SGit-AI/SGit-AI__Website__SG-Compute
- Bucket: REVIEW_READY
- Last updated (UTC): 2026-08-24 20:57
- Unpushed work: not reported
- Current branch: claude/new-sgit-website-cjxj3f
- Recent action: Site built and deployed; five open /admin/comms.html items flagged.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 34. open-source.sgit.ai

- Session: session_01XDmacMr4K4EE4LBfvwBHei
- Repository: SGit-AI/SGit-AI__Website__Open-Source
- Bucket: BLOCKED
- Last updated (UTC): 2026-08-25 02:34
- Unpushed work: not reported
- Current branch: claude/new-sgit-website-r6fj8m
- Recent action: 26-page site built.
- Needs action: Decide CC0 or CC BY for /practice/, and whether to write the OWASP account first-person or publish the questions.
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 35. standards.sgit.ai

- Session: session_01VQyoZbkvqg93Y34GC3hQTb
- Repository: SGit-AI/SGit-AI__Website__Standards
- Bucket: REVIEW_READY
- Last updated (UTC): 2026-08-25 11:40
- Unpushed work: not reported
- Current branch: claude/new-sgit-website-3so0qw
- Recent action: v0.1.4 pushed, CI was running on dev.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 36. Infographic catalogue site

- Session: session_01GS1zAtN15b34h7WuGGFzhz
- Repository: SGit-AI/SGit-AI__Website__Infographics
- Bucket: BLOCKED
- Last updated (UTC): 2026-08-24 23:55
- Unpushed work: not reported
- Current branch: claude/sgit-infographic-catalogue-hdg33i
- Recent action: Site live at infographics.sgit.ai.
- Needs action: Waits for infographic.png to be pushed to library/what-the-graphs-found/.
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 37. Vault concepts and usage review

- Session: session_01WNChZghsVyvRfSLLzPPGXG
- Repository: SGit-AI/SGit-AI__Website__Graphs
- Bucket: REVIEW_READY
- Last updated (UTC): 2026-08-22 21:26
- Unpushed work: not reported
- Current branch: claude/vault-concepts-review-y0c9xs
- Recent action: Cloned two vaults and mapped the vault design.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 38. newsroom.sgit.ai

- Session: session_01P5WpSxLQU9mmySfVGzWP1P
- Repository: SGit-AI/SGit-AI__Website__Newsroom
- Bucket: REVIEW_READY
- Last updated (UTC): 2026-08-24 12:22
- Unpushed work: not reported
- Current branch: claude/new-sgit-website-jm0tgs
- Recent action: CSS gutter fix (band padding, 11 widths aligned); three defects the gate missed flagged.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 39. sgit.ai, add vaults

- Session: session_01XjdvUY91qaoukSGmhUoapq
- Repository: SGit-AI/SGit-AI__Website
- Bucket: REVIEW_READY
- Last updated (UTC): 2026-08-24 15:46
- Unpushed work: not reported
- Current branch: claude/site-access-branch-commit-6h2bix
- Recent action: New vault made with BBC and DuckDuckGo scripts, with tokens, IPs and hostnames stripped.
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 40. SG/API, Billing, @Architect

- Session: session_01W3trUgrmHp4cJxn7Eq5GZ2
- Repository: the-cyber-boardroom/SGraph-AI__App__Send
- Bucket: REVIEW_READY
- Last updated (UTC): 2026-05-17 01:29
- Unpushed work: not reported
- Current branch: claude/find-billing-research-P4GOp
- Recent action: No summary recorded (billing research).
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 41. SG/Image-Builder, @Developer, 11 May

- Session: session_0185YtrnuFBpNBCmRAJBDuit
- Repository: SG-Compute/SG-Compute__Image-Builder
- Bucket: REVIEW_READY
- Last updated (UTC): 2026-05-12 11:56
- Unpushed work: not reported
- Current branch: claude/confirm-repo-access-4CFac
- Recent action: Asked which milestone first: Storage (about 1.5 days, unblocks M4/M5) or SSH (3+ days, unblocks M2).
- Needs action: none
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 42. SG/Send, @Developer, v0.4 of Website

- Session: session_01Sjad6xAk6QaudcACjRBQb4
- Repository: the-cyber-boardroom/SGraph-AI__App__Send
- Bucket: BLOCKED
- Last updated (UTC): 2026-05-14 18:42
- Unpushed work: not reported
- Current branch: claude/review-secret-share-ui-Spr75
- Recent action: Secret-share UI work under way.
- Needs action: Asks whether to continue or stop.
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 43. SG/CLI, @Developer, Haiku

- Session: session_01TniR9qwpf1ipKPsySeppkF
- Repository: SGit-AI/SGit-AI__CLI
- Bucket: BLOCKED
- Last updated (UTC): 2026-05-09 23:38
- Unpushed work: not reported
- Current branch: claude/cli-architecture-discussion-87Yk6
- Recent action: CLI architecture discussion.
- Needs action: Asks "want me to fix that?".
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

### 44. SG/Website, @Dev Agent, Sonnet

- Session: session_01FFgQZfP8uWSibvnVpM5ow3
- Repository: sgraph-ai/SGraph-AI__Website
- Bucket: REVIEW_READY
- Last updated (UTC): 2026-06-30 21:48
- Unpushed work: not reported
- Current branch: claude/clone-and-commit-anDyu
- Recent action: Two of three shells converted, tests green.
- Needs action: Asks whether to go on to phase 3 (dev).
- Links: none
- Archive: archived on 1 Dec 2026 (status now ARCHIVED)

