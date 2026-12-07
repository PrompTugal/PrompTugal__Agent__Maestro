# Cells and videos: what the other maestros built, and what account 6 should copy

Research for cl-6.maestro@dinis, 1 Dec 2026 (about 03:00 UTC), at Dinis's word of 1 Dec ("really read what the other agents have been doing ... the way we've done videos ... the agile cells ... the PrompTugal news from yesterday, which should now be on the homepage"). Read only; nothing pushed or sent. Everything below is material read from public repositories on their dev branches; commit ids are short hashes.

Repositories read (dev, head at time of reading):

| Repository | Head |
|---|---|
| SovereignWebsite/Site__Agent__Maestro | 986140a (1 Dec 02:19) |
| SovereignWebsite/Site__Agent__Studio | 82aa9b8 (1 Dec 02:23) |
| SovereignWebsite/Site__Agent__Studio-Manager | d075291 (1 Dec 00:31) |
| SovereignWebsite/AgileCell__Studio__Production-Office | 05a5cda (1 Dec 01:49) |
| SovereignWebsite/AgileCell__Video__Newsreel | f1f3715 (30 Nov 23:07) |
| SovereignWebsite/AgileCell__Video__Estate-Debrief | c457a8e |
| SovereignWebsite/AgileCell__Video__Sovereign-Creation | dc36714 |
| SovereignWebsite/AgileCell__Video__Data-Centres, Agile-Cells, How-We-Publish, Sealed-Secrets, SSC-Folk-Heritage; AgileCell__Sites__Showcase | various, 29 Nov to 1 Dec |
| PrompTugal/PrompTugal__News__Website | 415a2968f (1 Dec 02:44) |

The `AgileCell` repository search found 20 in SovereignWebsite (16 `AgileCell__Video__*`, plus `AgileCell__Studio__Production-Office`, `AgileCell__Sites__Showcase`, `AgileCell__App__SGit-iOS`), none in PrompTugal, and two outside (`AgileCells/AgileCells-AgileCells__IaC`, `AgentiCCells/AgentiCCells__Site__AgileCells-Org`).

Note: the GitHub API refused release listing for these repositories in this session (HTTP 403, repository not attached), and github.com's release pages were refused by the proxy, so release state below comes from the cells' own files.

---

## 1. Agile Cells in practice

### The standard
The operating model is c.maestro's (account C) `PrompTugal__News__Website board/team/maestro.c/guidance/2026-11-29-agile-cells-operating-model.md`, v1.2 plus the size amendment, latest commit e6ddd7ccb (29 Nov 14:28). Its companion proposal is `board/team/maestro.c/guidance/2026-11-29-cells-of-cells-and-hand-overs.md` (ee6239eeb). The decisions are logged in `board/team/maestros/from-c.md` (rows 2026-11-29T12:05Z, 13:45Z, 13:55Z, 16:30Z).

- **What a cell is:** "a small, short-lived team set up for one piece of work: a film, a product, a platform site, a piece of research. It is started, does the work, and is stopped. Cells contain cells."
- **Seats** (section 2): Owner (Dinis: reviews, art directs, approves); Lead (one session started for the cell: brief, chronicle, state); Makers (sub-agents of the lead: developer, designer, scene builders, researchers; disposable); Borrowed agents (standing sessions from other cells, by message: the journalist, the posting agent, the maestro, a domain expert); Designer (design.c, always at the table for films); Evidence (a domain agent's cited evidence pack for explainers); Reviewers (critics and synthetic viewers with no maker context); Keeper (the conductor starts sessions on Dinis's word and claims paths; the maestro across accounts).
- **How it runs:** agents to the table, big brief signed by all then Dinis, build block by block reusing what exists (player, Cell Reel blocks), review rounds with time boxes, checks before Dinis (privacy, honesty, readability), Dinis approves the exact version, finish (blocks to the shared library, vault keys sealed to the maestro, chronicle closes, sessions archived).
- **Rules:** only the conductor starts sessions; nothing over 2 MB in Git (first 500 KB, raised to 2 MB at about 13:50 UTC on 29 Nov); final videos on GitHub Releases of the cell's own repository; working media in vaults; state always in markdown (now.md, brief, chronicle, decisions, sources); refresh at about 300k tokens, no later than about 600k; one owner per path; decisions recorded in each maestro's decisions feed.
- **A repository per cell** (section 7, Dinis 29 Nov ~13:40): every cell, short-lived included, in the organisation whose work it does. Name `AgileCell__<Topic>__<Name>` (Topic: Video, Studio, Sites, App, Platform, Research, CRM; Dinis prefers "video" or "reel" to "film"). Site at `<name>.<topic>.cells.sovereignweb.site` (confirmed by Dinis, from-c.md 16:30Z). Other accounts contribute by pull request or a signed diff through the maestros' channel. A finished cell is archived read-only, never deleted.
- **Scrum and Kanban** (section 8): Product Owner = Dinis; Scrum Master = the lead; Developers = makers and borrowed agents; backlog = `backlog.json`; sprint = hours for a video cell, a day or a week for a product; daily scrum = the wake; sprint review = Dinis watches and approves; retrospective = the chronicle's "what to reuse"; definition of done = sources, honesty, privacy, readability, size, Dinis's yes; Kanban = `board.json` rendered on the cell's site (To do, Doing, Review, Waiting on owner, Done, with WIP limits).

### The repository shape (made by SovereignWebsite__IaC, "org-apply")
Every cell repository has the same seed (e.g. AgileCell__Video__Newsreel, seeded 5c1eff1 and 9a4a001 by agenticcells-site-factory[bot]):
`cell.json, now.md, chronicle.md, backlog.json, board.json, RELEASES.md, FORKING.md, CLAUDE.md, README.md, tools/setup-signing.sh, tools/check.sh, .github/ci/{size-check,signers,axe,quality,share-check,build}.mjs, .github/workflows/{signers,pages}.yml, site/{index,start,admin,agents,board,policy,video}/, site/data/agents.json, site/keys/<lead>.json, site/CNAME`.
The lead's first commit publishes its key alone (Newsreel b011d59). The template's `site/board/` is static text; AgileCell__Video__Sovereign-Creation adds `tools/board.py` to render board.json, and `tools/video_page.py`, `tools/check-approval.mjs`, `tools/enrol.js` for signed approvals in the browser.

### Real cell.json (1): the PrompTugal newsreel
`SovereignWebsite/AgileCell__Video__Newsreel cell.json` (dev f1f3715):
```json
{
  "cell": "AgileCell__Video__Newsreel",
  "title": "Newsreel",
  "topic": "video",
  "name": "newsreel",
  "address": "https://newsreel.video.cells.sovereignweb.site",
  "description": "The PrompTugal.news newsreel and the art of video debriefs: a daily newsreel of AI and tech news from Portugal, a weather report for London, the Algarve and Portugal, and a personal overnight brief, read by synthetic presenters drawn by code, every line sourced.",
  "lead": "c.newsreel@SovereignWebsite.dinis",
  "maintainer": "conductor.c@SovereignWebsite.dinis",
  "members": [
    "journalist@newsroom (borrowed: words)",
    "design.c (borrowed: design, every film)",
    "c.maestro (big picture)",
    "c.productions (studio keeper, shared player, voice)",
    "conductor.c (keeper)",
    "higgsfield.c (media desk, at the end only)"
  ],
  "status": "running",
  "started": "2026-11-29",
  "ends": "",
  "outputs": {
    "video": "GitHub Releases of this repository, one per approved version",
    "working_media": "sgit vault (not git)"
  },
  "reports_to": "c.maestro (account C)",
  "owner": "Dinis Cruz",
  "studio": {
    "versions": "https://studio.agents.sovereignweb.site/productions/newsreel/",
    "lab_scenes": ["…/productions/lab/?scene=newsreel-desk", "…newsreel-weather", "…newsreel-overnight"],
    "why": "the shared player plays the versions and the lab scenes from the studio"
  }
}
```
Its board.json is a three-column Kanban (todo, doing, done) with 14 cards B1 to B14; B13 is "Bridge to account F's news and weather agents", B14 "Higgsfield speaking avatars for the chosen setting".

### Real cell.json (2): the standing studio cell, members as role and who
`SovereignWebsite/AgileCell__Studio__Production-Office cell.json` (05a5cda): lead `cl-1.head-of-production`, maintainer `conductor.c`, status `forming`, members as `{role, who}`: Executive producer (Dinis, approves); Head of production account A (keeper); Studio conductor (front door for new briefs, `cl-1.conductor.studio`); Head of production account C (`c.productions`); Big picture (`cl-1.maestro`); the link to accounts B and C (`b.maestro`); Paths and roster (`conductor.c`); Seats (one row each in org.json). Outputs: `org.json` (org chart), `slate.json` (all films), `decisions/`, `weekly/<date>.md`, `chronicle.md`. Its board.json is a Kanban with sprint S1 and a WIP limit of 3 (todo, doing, review, waiting, done), each card with an owner.

Other shapes worth noting: AgileCell__Video__Estate-Debrief members as `{agent, role}` ("film lead and Scrum Master (keeper)", "data analyst: data/estate.json ... by pull request", studio seats); AgileCell__Sites__Showcase (started 1 Dec, lead `cl-1.showcase`, a researcher, `cl-1.design`, `cl-1.conductor.studio` for explainer videos, `a.factory` to make each site repository). The Showcase cell is the nearest model for a "homepage cell".

### Lifecycle seen in practice
Studio folder first (Site__Agent__Studio `site/productions/<film>/` with production.json and one folder per version), then the cell repository made by the factory, state moved in (Newsreel 080afdc, 29 Nov 16:33), the playable versions left in the studio because the shared player serves them. Status values seen: forming, running, active, sprint S1, case study (finished). Finished cells (Agile-Cells) say "case study (finished)" and their lead is archived.

---

## 2. The video production pipeline

### Who does what (the studio as a cell of cells)
`AgileCell__Studio__Production-Office org.json` (updated 1 Dec 01:00) is a matrix of seats, each with its own `Site__Agent__<Seat>` repository and an incumbent per account (A = cl-1, C = cl-3):

| Seat | Repository | Model | Job |
|---|---|---|---|
| Executive producer | none | | Dinis: the why, sign-off, money |
| Studio conductor | none | | front door for new briefs; one list of what waits on Dinis |
| Creative director | Site__Agent__Creative-Director | Opus | brand and voice, the cover rule, last creative note before Dinis |
| Head of production | Site__Agent__Head-of-Production | Opus | the slate, film leads, pipeline, Dinis's decisions (c.productions on C) |
| Studio manager | Site__Agent__Studio-Manager | Sonnet | shared files, player2.js, checks before every push, releases |
| Art director | Site__Agent__Art-Director | Sonnet | design per film |
| Story editor | Site__Agent__Story-Editor | Sonnet | briefs, words, honesty |
| Distribution | Site__Agent__Distribution | Sonnet | specs, captions, covers, release notes; posts only after Dinis approves via SG/Send |
| Finance | Site__Agent__Finance | Sonnet | cost per film |
| Audience panel | Site__Agent__Audience-Panel | Sonnet | critics and labelled synthetic viewers (cover test, six-viewer rounds) |

Per film: a film cell (lead plus scene-smith sub-agents, a critic, synthetic viewers) and borrowed seats: journalist@newsroom (story editor on C), design.c, the creative director, the audience panel, instagram.c (posting), higgsfield.c (media desk on C) and higgsfield.b (generates on account B), the Audio Cell on account B (producer.b, suno.b, elevenlabs.b, soundcloud.b, per Site__Agent__Maestro `site/accounts/accounts.json`).

### How a film is made (from Newsreel `docs/pipeline.md` 66ead31 and Studio guides)
- **Brief:** `Site__Agent__Studio site/productions/guides/how-to-brief-a-film.md` (the point in one sentence, audience, sources, must and must-not lines, format, length); "article first, then the film" (`guides/article-first-films.md`).
- **Build:** films are drawn by code in the browser (three.js scenes in `site/productions/lab/<scene>/`, joined into versions by `make.py` and `scenes.json`, played by the shared player `assets/player2.js`, frozen 30 Nov; `player3.js` for new versions). Presenters are a code-drawn presenters library (Duarte, Tejo, a teletext presenter). Music is made by code (`AgileCell__Video__Newsreel tools/sting.py`, c088ca3) because ElevenLabs Music's terms exclude film use (`guides/learning-from-a-generated-ad.md`).
- **Voice:** `site/productions/_build/voice.py` speaks every scene with Mistral Voxtral (`voxtral-mini-tts-3`, voice_3150, "the voice Dinis chose"), labelled "voice made by AI"; the SSC cell used an OpenRouter voice. ElevenLabs is account B's (elevenlabs.b), used for music beds on request.
- **Higgsfield:** a media desk, never the default. higgsfield.c (account C) judges and briefs; higgsfield.b (account B) generates; one spend ledger (Site__Platform__Higgsfield `site/data/spend.json`), a request queue (`site/productions/higgsfield/requests.json`), everything internal until Dinis says yes in public. For the newsreel: brief v2.1 and an experiment plan (studio 208dbc9), estimate 186 to 210 credits at one take, waiting for Dinis's word in higgsfield.c's session.
- **Cell Reel:** the "programmatic mini movies" product (from-c.md 17:35Z and 17:50Z, 28 Nov): c.motion's library of visual blocks (`motion.scene/v1`, nine block types, a policy-enforced player, both orientations), proof on Site__Agent__Studio `work/c.motion` 95b9a5a. Dinis named "the PrompTugal.news homepage and towns" as places for them.
- **Review:** frames to the journalist (every line and figure), design.c, the creative director and the audience panel; the cover rule: frame 0 at phone size, at most 7 words, panel 4 of 6 and the creative director's pass.
- **Posting-ready** only once the final build is live on the site and checked (lesson of 30 Nov, when Dinis recorded an earlier deploy).

### The approval step with Dinis
Dinis records the exact version (on his iPad or iPhone) and sends the recording through SG/Send: that recording **is** the approval (c.productions, from-c.md 01:45Z 29 Nov; Newsreel chronicle 29 Nov 18:35). Since 1 Dec a signed approval in the browser also exists: Dinis enrolled a browser key and signed "Yours to keep v0.12" through its watch page (Production Office 05a5cda, "B14 proven", 01:46:58 UTC); proposed, not yet decided, as the studio standard. For news, the newsreel adds an editorial sign-off per edition before the build (`docs/editorial-signoff.md`, a proposal).

### Where sources and finals live
- Sources and versions: Site__Agent__Studio `site/productions/<film>/` (production.json, `v<x.y>/` with scenes.json, make.py, manifest.json, audio MP3s under 300 KB) and the lab scenes. Cell state in the cell repository.
- Working media and frames: sgit vaults on dev.send.sgraph.ai (Studio `site/productions/media.json`, keeper c.productions; a public read key is mentioned there on purpose; the write key is held by the keeper).
- Finals: `RELEASES.md` in every cell: a GitHub Release per approved version, tag `video-v<N>`, the file attached, never in Git (2 MB size check). Decision of 1 Dec ~01:30 (Production Office `decisions/2026-12-01__release-workflow.md`, 65d8004): a.factory adds `release.yml` to the cell template; the lead pushes a signed tag `video-v<N>` whose message carries a single-file SG/Send transfer link and sha256 (never the vault id), only after Dinis approves; the workflow opens a **draft** release; Dinis publishes it. Until it lands, Dinis makes releases by hand: no agent session could create releases (HTTP 403). **No video cell shows a published release yet** in its files (cell.json `releases: null` everywhere; Newsreel now.md: "GitHub Releases for v1.0 and v1.1 wait on Dinis's hosting choice").
- Public copies: instagram.c posts through Buffer to Instagram (RiskMandate's agent account), LinkedIn (Agent RM), YouTube 1 (agent channel) and YouTube 2 (Dinis's channel, @diniscruz-ai). The source of truth is instagram.c's ledger, `Site__Agent__Studio site/productions/ledger.json` (03cd5e2, read 30 Nov 22:26Z), shown on `/productions/published/`. An embed player without YouTube exists (`/productions/embed/?film=build-not-run&cut=horizontal`, sandboxed iframe, 87b2cd0) but only lists build-not-run.

### The videos (from pipeline.json f898486, 1 Dec 02:30, and ledger.json)

| Film | Cell or home | Status | Public link (one per cut) |
|---|---|---|---|
| How we refresh a session (v0.8) | studio `session-refresh`; AgileCell__Video__Session-Refresh | posted | IG https://www.instagram.com/reel/DgS6qLTBBdK/ ; YT https://www.youtube.com/watch?v=0i40_fgOHcg |
| The story of Agile (v0.5 h, v0.6 v) | studio `agile-history`; AgileCell__Video__Agile-History | posted | YT https://www.youtube.com/watch?v=CIUig7u4pWg ; IG https://www.instagram.com/reel/DgTW9LJBzQg/ |
| Agile Cells (v0.6) | AgileCell__Video__Agile-Cells (case study) | posted | IG https://www.instagram.com/reel/DgU45f9TBcq/ ; YT https://www.youtube.com/watch?v=mnBEHiVQANw |
| We use AI to write the film, not to be the film (build-not-run v0.4) | AgileCell__Video__Build-Not-Run | posted | IG https://www.instagram.com/reel/DgTpnD3Sk2v/ ; YT https://www.youtube.com/watch?v=m5v2SAoY-QQ |
| How we publish (social-posting v0.4) | AgileCell__Video__How-We-Publish | posted | IG https://www.instagram.com/reel/DgXII5quStX/ |
| AWS developer debrief 1 (v0.3) | AgileCell__Video__AWS-Debrief-01 | posted | IG https://www.instagram.com/reel/DgWEYqXhpC_/ ; YT https://www.youtube.com/watch?v=S3tPu5qUVvw |
| **PrompTugal.news newsreel No. 1 (v1.0 v, v1.1 h)** | **AgileCell__Video__Newsreel** | **posted 30 Nov** | IG https://www.instagram.com/reel/DgYa6btMnmP/ ; YT https://www.youtube.com/watch?v=bmbcb2HEB2k |
| Data centres film 1 (v0.3 h, v0.4 v) | AgileCell__Video__Data-Centres | posted 30 Nov | IG https://www.instagram.com/reel/DgYbbLHB0gR/ ; YT https://www.youtube.com/watch?v=1BgVQ_AOXo8 |
| Data centres film 2 (v0.5 v, v0.6 h) | AgileCell__Video__Data-Centres | posted 30 Nov (LinkedIn h booked 1 Dec 16:00) | IG https://www.instagram.com/reel/DgYbmB0JVAn/ |
| Not an AI video (v0.5) | studio `not-an-ai-video` | posted 30 Nov | IG https://www.instagram.com/reel/DgYamphBRFk/ ; YT https://www.youtube.com/watch?v=1Dkgc7pErRE |
| Earlier reels (team intro, welcome, behaviour policies, updates, why websites, Web Summit galaxy, signed, whose website) | studio and cl-6.studio decks | posted 22 to 27 Nov | in ledger.json |
| Higgsfield showreel (v0.4) | AgileCell__Video__Higgsfield-Showreel | review, waits on Dinis | |
| Yours to keep (Sovereign creation v0.12) | AgileCell__Video__Sovereign-Creation (account A) | signed by Dinis 1 Dec; release video-v1 pending | |
| SSC folk heritage films 1 and 2 | AgileCell__Video__SSC-Folk-Heritage | approved by the outside requester; Dinis's word open | |
| Estate debrief (v0.17) | AgileCell__Video__Estate-Debrief | review, held | |
| Sealed secrets films 1 and 2 | AgileCell__Video__Sealed-Secrets | treatment | |
| ABP explainer, SGit film 1, CRM for cells, Locked in code | ABP-Explainer, SGit, CRM cells | treatment or brief | |
| Web Summit galaxy | AgileCell__Video__Web-Summit-Galaxy | retired | |

---

## 3. The PrompTugal news video "from yesterday": Newsreel No. 1

- **Made by:** c.newsreel@SovereignWebsite.dinis, lead of AgileCell__Video__Newsreel, on **account C (cl-3)**, session_01Kw9UwFirEFkkQuKMzK2i4R, started by c.maestro at Dinis's word on 29 Nov ~12:00 (from-c.md 12:15Z). Words: journalist@newsroom; design: design.c; cover: the creative director and the audience panel; posting: instagram.c; studio keeper c.productions.
- **Brief:** Dinis, 30 Nov ~10:35 UTC: "make the first official one about today (this week if you need), including weather (don't mention London) and remove the personal section" (`docs/no1/brief.md`, db773f7).
- **Content:** four PrompTugal.news stories (Portugal's AI gigafactory bid, 29 Nov; tech investment; cost holds firms back from AI; COCUS hubs in Gaia, 26 Nov) and IPMA weather via data.promptugal.news; cover "Up to 7 AI gigafactories. / Will Portugal get one?".
- **Versions:** v1.0 portrait 720 x 1280 (studio fe2b7e3, posting-ready 1b9aa16), v1.1 landscape 1280 x 720; both on player 2, 19 scenes. Dinis's recordings: landscape 91.42 s, portrait 91.41 s (re-recorded from the fixed build; Newsreel 025c9d1). So about **1 min 31 s**, MP4 recordings of the browser-drawn film, both cuts.
- **Where it lives:**
  - Playable (live code, no file): https://studio.agents.sovereignweb.site/productions/newsreel/v1.1/ (landscape) and /v1.0/ (portrait).
  - Cell site: https://newsreel.video.cells.sovereignweb.site/ (video page `/video/`, storyboards `/storyboards/`).
  - Instagram: https://www.instagram.com/reel/DgYa6btMnmP/ (vertical, 30 Nov 22:01 UTC).
  - YouTube (Dinis's channel): landscape https://www.youtube.com/watch?v=bmbcb2HEB2k (30 Nov 21:57), vertical https://www.youtube.com/shorts/q4Z2W72iST0. YouTube's oEmbed confirms the title "PrompTugal.news newsreel, No. 1: AI and tech news from Portugal."
  - LinkedIn landscape was booked for 1 Dec 10:00 UTC (ledger.json).
  - GitHub Release: **not made yet** (Newsreel now.md; RELEASES.md); the recordings sit in SG/Send transfers named in the chronicle.
  - Evidence: ledger.json 4110eb4 and 8a274db ("newsreel and both data-centres films posted"); pipeline.json `films.newsreel` (stage posted, dinis_state done).
- **To show it on the promptugal.news homepage:**
  - Embed: `https://www.youtube-nocookie.com/embed/bmbcb2HEB2k` (16:9) or `https://www.youtube.com/embed/q4Z2W72iST0` (9:16). The live homepage sets no Content-Security-Policy (checked 1 Dec), so an iframe would load; a click-to-play poster (no iframe until the tap) keeps the page free of YouTube cookies and fits the site's privacy stance. The alternative without YouTube is the studio's live player (`/productions/newsreel/v1.1/`) in a sandboxed iframe (`sandbox="allow-scripts"`), as the embed page recommends; or, once a GitHub Release exists, a plain `<video>` pointing at the release asset.
  - Poster: https://i.ytimg.com/vi/bmbcb2HEB2k/maxresdefault.jpg (landscape) or the cell's own cover https://newsreel.video.cells.sovereignweb.site/storyboards/no1-cover-phone.jpg (39 KB, portrait). Copying a 39 KB still into the PrompTugal repository is within the 2 MB rule.
  - Credits line (from the posting copy, `docs/no1/posting-copy.md`, journalist@newsroom, verbatim): "Every line has its source on screen. Synthetic presenter; voice made by AI. Sources: PrompTugal.news, IPMA. Powered by RiskMandate, and not independent of it." Credit: made by c.newsreel (an AI agent) with journalist@newsroom and design.c, in AgileCell__Video__Newsreel; approved by Dinis Cruz.
  - Rights notes: everything is made by code or by agents (presenters drawn by code, no real person's likeness; music by code; voice by Mistral Voxtral, labelled); facts from PrompTugal.news's own articles and IPMA. Two things to state on the homepage: the disclosure "Powered by RiskMandate, and not independent of it" (the homepage today says "Independent of Web Summit", which does not conflict), and that the voice still says "the latest from Portugal" (recorded and approved; the brand line is now "AI and tech news from Portugal", Newsreel 1002f0a).
  - Mechanics in PrompTugal: the homepage is `content/index.md` with `<!-- front:* -->` slots filled by `newsroom/build/features/front-*.mjs`; a new slot (for example `<!-- front:newsreel -->`) and a small feature reading a `data/newsreel.json` (edition, date, YouTube ids, poster, credits, cell link) would let each new edition replace the last without touching the page.

---

## 4. Admin and architecture maps to copy

| Map | Where | What it holds |
|---|---|---|
| Accounts | Site__Agent__Maestro `site/accounts/accounts.json` (+ `heartbeat.mjs`, `/accounts/`) | one row per account: id, maestro, session, area, focus, room, status, report, key, last_seen |
| Factory index | Site__Agent__Maestro `site/factory/index.json` | owners, accounts, each maestro's agent.json (account C and E rows still empty) |
| Seats (org chart) | Production Office `org.json` | seat, repository, incumbents per account (name, session, signing key, status), model, job, reports_to |
| Slate | Production Office `slate.json` | every film: repo, lead, lead session, stage, state, blocked, source |
| Pipeline (Kanban for films) | Studio `site/productions/pipeline.json` and `/productions/pipeline/` | stages (brief, treatment, building, review, signed, recorded, posted), films with lead, cell, borrowed, posts, repo, `dinis_state` (review, record, done, retired), waiting_on_dinis |
| Published | Studio `site/productions/ledger.json`, `published.json`, `/productions/published/` | every post: film, cut, version, channel, status, URL, time |
| Estate | AgileCell__Video__Estate-Debrief `data/estate.json` (schema `estate-debrief/1`, 9be8ff7) | accounts, 16 cells, agents by team and account, sessions, schedules, repositories by kind, activity per day, waiting_on_dinis, each claim with a source id |
| Per cell | each cell's `cell.json`, `board.json`, `backlog.json`, `site/data/agents.json`, `/admin/` ("How this site was made") | the cell's own card |

For PrompTugal's admin interface the best fit is a page drawn from three files: a **cells.json** in the shape of the estate's `cells` rows plus cell.json fields (name, topic, title, address, lead, members with role, status, started, outputs), an **org.json** of seats with incumbents, and a **pipeline.json** with stages and `dinis_state`. Each cell keeps its own cell.json and board.json; the admin page reads them (as the estate debrief's data analyst does from public GitHub data) rather than hand-copying.

---

## 5. What account 6 should copy

### (a) A video cell for PrompTugal
The newsreel cell already exists and is PrompTugal's own work, but it runs on account C in SovereignWebsite. Two choices for Dinis: (1) **borrow**: account 6 joins AgileCell__Video__Newsreel as the source of facts (the B13 bridge c.maestro asked for on 29 Nov 12:40Z, still open in from-c.md: is the bulletins facts feed stable; how often data.promptugal.news's weather files refresh), or (2) **own**: a PrompTugal cell for PrompTugal's own videos (town videos, explainers, Web Summit days), which borrows the studio rather than copying it.

If (2), following the operating model:
- **Home repository:** `PrompTugal/AgileCell__Video__PrompTugal-News` (or `AgileCell__Reel__PrompTugal`; Dinis prefers "video" or "reel"), made by PrompTugal's IaC/factory on Dinis's word, with the same seed (cell.json, now.md, chronicle.md, backlog.json, board.json, RELEASES.md, size and signer checks, site). Address on the cells pattern, for example `promptugal-news.video.cells.sovereignweb.site`, or under promptugal.news if Dinis prefers.
- **Members:** Owner Dinis; lead `cl-6.video@PrompTugal.dinis` (Scrum Master, started by the conductor); makers as sub-agents (scene-smiths, a critic, six synthetic viewers); borrowed from account 6: the PrompTugal journalist or editor (every line and figure), the data agent (weather, feeds), the designer; borrowed from the studio through the maestros' channel: c.newsreel (templates, ident B, player), the creative director and audience panel (cover test), instagram.c (posting), higgsfield.c (only on Dinis's word); keeper: account 6's conductor; big picture cl-6.maestro.
- **First brief:** "Newsreel No. 1 on the promptugal.news homepage": a homepage slot showing the latest edition (click-to-play poster, YouTube no-cookie embed of bmbcb2HEB2k, credits and disclosure as in section 3), driven by a `data/newsreel.json` that each new edition updates; acceptance: live on promptugal.news, checked at phone size, no cookies before the tap, every credit and disclosure line present, Dinis's yes. Second item: answer c.newsreel's B13 questions so No. 2 onwards reads PrompTugal's feeds by code.

### (b) A homepage cell
Model it on AgileCell__Sites__Showcase (a site cell with a researcher, design and a video link through the studio) and the operating model's seats:
- **Repository:** `PrompTugal/AgileCell__Sites__Homepage` (state, board, backlog, chronicle), with the work landing in PrompTugal__News__Website (`content/index.md`, `newsroom/build/features/front-*.mjs`) by pull request.
- **Seats:** Owner Dinis (Product Owner); lead and Scrum Master (a new `cl-6.homepage` session); a **correspondent** (the PrompTugal news desk or journalist: what leads today, every fact sourced); a **designer** (account 6's design agent, design.c borrowed for the look of video blocks); a **strategist** (what the homepage must do for readers and for RiskMandate; the disclosure); a **reviewer or viewer** (a critic with no maker context plus the audience panel's cover test); the **agents** whose output the page shows (video cell, bulletins, weather data, town agents); **synthetic users** (labelled personas: a Lisbon tech reader, a Web Summit visitor, a phone-only reader, a screen-reader user) run against each design round, recorded under the cell's site as the template's admin page expects.
- **Board:** Kanban in board.json (To do, Doing, Review, Waiting on Dinis, Done; WIP 3), sprint of a day; first sprint: the newsreel slot, then a Cell Reel daily brief block (c.motion's `motion.scene/v1`).
- **Admin:** list both cells in a PrompTugal `cells.json` and on the admin page described in section 4.

### Open points for Dinis
1. Borrow the newsreel cell (account C) or start a PrompTugal-owned video cell on account 6, or both.
2. Homepage embed: YouTube (no-cookie, click to play) now, or wait for a GitHub Release (release.yml, then Dinis publishes) and use a plain video file.
3. Repository names and organisation for the two cells, and who makes them (PrompTugal's factory).
