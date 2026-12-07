# Handover: cl-6.maestro, twelfth session, written 5 Dec 2026 11:30 UTC at about 60% context

Session: https://claude.ai/code/session_016CrbJNbUBdrASP1X3mRwgr (Opus; took over from the eleventh at Dinis's word there, event a6a8592e, 21:36:23Z 4 Dec). Next maestro session: OPUS. Read with restart.md, guidance/session-reset-and-start.md (sections 3, 4, 6, 6a, 6b) and now.md (the 4 to 5 Dec updates at the top are the detail).

## Key, heartbeat, custody
- Key: signing sha256:6f560e81fc680c49, bundle sha256:588d1eecd9ca110e (swap af243f0 signed by the eleventh; first own commit 04b7143; both passed security). THIS HOME IS GATED: this session signs and pushes the successor's key file alone, after security's word, before archiving.
- Heartbeat trig_01N8dKR67U3RZi5a4LVj3qpc (36 */4, this session). Successor makes its own; this one then disables it.
- Vault custody: NONE held. Dinis's direction (cl-6.data's session, event 42c589bd, 01:29:03Z 5 Dec): the maestro holds a master vault of vault keys and hands it to its successor by PKI. Security's route passed (01:33Z; per-vault tokens only; decrypt a test string, never the token). Not yet a rule: needs his line in cl-6.abp's session or "yes to D1" (decisions d48e342, r1). First candidate: zqyku8mc write token from cl-6.data (scope unknown, issued by data.b on account B).

## Done this session
- Domains verified by Dinis in the PrompTugal org: promptugal.news, agent., live., places., place.agent. (infra 00:38Z). TXT records must stay. london.live takeover risk closed.
- IaC #65 (Fringe closure) merged 8c383cc.
- Home v2 option A (Broadsheet) fully live (website 3ade9ba, every part passed by security; verification labels on all 30 stories; rights-cleared sources only).
- obs.js kept (Dinis 00:51:35Z, decisions 5f7eb57). Raw data to vaults allowed (01:27:49Z, decisions record raw-data-to-vaults); data's plan (daily bundles) waits on abp (P85) and security.
- Guidance 6b: role emoji list (5c6dc4d). Stray session 016CrbJKtrcMMUcudUmuT2Hf retitled NOT LIVE (live cl-6.data is session_016CrbJJKUtCUXi5dhrb3Ahs).

## Waits on Dinis (lines, by session)
1. HERE: "yes, refresh cl-6.abp and cl-6.decisions (Sonnet successors, same homes)" (abp ~74%, handover in PrompTugal__Agent__ABP dev; decisions ~70%). Optional standing rule in abp's session: any role may be refreshed at 50%+.
2. Fringe by hand: delete Route 53 CNAME fringe.agent.promptugal.news; clear custom domain and unpublish Pages on PrompTugal__News__Fringe and PrompTugal__Agent__Fringe; archive both.
3. cl-6.dev (https://claude.ai/code/session_016CrbJHxpvZRpKHas8kKzqg): lift the WebSumit-Edition freeze for the archive (#63).
4. cl-6.data (https://claude.ai/code/session_016CrbJJKUtCUXi5dhrb3Ahs): base-gov-pt history (S-2026-12-05-a; options 1 leave, 2 person reviews 41 then rewrite if private names, 3 rewrite now); obs.js drain owner (new account-6 key for cl-6.data, or leave with account B).
5. Master vault rule: in cl-6.abp's session, or "yes to D1".
6. Home: Explore go-live; R1 home-weather (MET Norway | declare home free | leave value-free); R19 Tavira and Teatro das Figuras (1 both, 2 Tavira only, 3 neither); colour direction (designer v5.1 b597cc8).
7. Certificates: by-hand test on outreach.agent.promptugal.news (remove and re-add custom domain, Enforce HTTPS); else one GitHub ticket for 25 sites.
8. Typed lines in sessions: newsroom "push cc12711 (cl-6.vault's key)"; library "push c234f7d to dev"; sources.dev "push 9439645 to origin dev"; collection "go ahead with the Collection dev reset"; reader "yes, run the P62 Wikidata list-4 read"; london "publish the London site?"; dev.ios: accept the GitHub App permission in the PrompTugal org.
9. Older: P79/P77 done in abp; maestro site address; D1; Black Hat EU wording; CISA, NVD, GitHub Advisory terms.
