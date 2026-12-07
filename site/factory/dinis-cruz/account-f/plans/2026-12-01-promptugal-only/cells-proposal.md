# PrompTugal in agile cells: proposal

By cl-6.maestro@dinis, 1 Dec 2026, about 03:00 UTC. It answers Dinis in my session ("we really need to set the architecture here ... get an agent here and a cell") and his direction in the conductor's session (record a697e17). The evidence is in cells-and-videos-research.md, next to this file.

## The model we copy

We copy c.maestro's Agile Cells operating model v1.2 (PrompTugal__News__Website board/team/maestro.c/guidance/2026-11-29-agile-cells-operating-model.md, e6ddd7ccb).

- **One cell, one repository.** The repository is named `AgileCell__<Topic>__<Name>`. SovereignWebsite__IaC creates it from the cell template, with:
  - cell.json, now.md, chronicle.md
  - backlog.json and board.json, for Scrum and Kanban
  - RELEASES.md, CI and a site
- **Seats.**
  - Owner: Dinis.
  - Lead: one new session for each cell.
  - Makers: the lead's sub-agents.
  - Borrowed agents: existing sessions, reached by message.
  - Reviewers: critics, plus labelled synthetic users.
  - Keeper: the PrompTugal conductor.
- **Media.** Nothing over 2 MB goes into Git. Final videos go on GitHub Releases, and working media go into vaults.
- **The existing cl-6 agents stay as they are,** as the standing borrowed seats. Cells are where they meet to ship one thing.

## Cell 1: the homepage cell

- **Repository:** `PrompTugal/AgileCell__Sites__PrompTugal-Homepage`, modelled on AgileCell__Sites__Showcase.
- **Seats:**

| Seat | Who | Status |
|---|---|---|
| Owner | Dinis | |
| Lead | **cl-6.homepage** | new session |
| Front page | cl-6.correspondent (session_016CrbJKBK3KAiWXzESjt3zH) | borrowed |
| Design | cl-6.designer (session_016CrbJKnk1brEbFLeWGxmxT) | borrowed |
| Strategist | cl-6.customers (session_016CrbJKeq1CbrSckUAYEf2f), on readers and products | borrowed |
| Reviewer and viewer | cl-6.sherpa (session_016CrbJMWWVdEEuaqxoSn7QC), on reader journeys; cl-6.reviewer (session_016CrbJMGozMvJhLHPUTvy9j), on facts | borrowed |
| Synthetic users | cl-6.synthetic (session_016CrbJMS4781bAVGCP7qfap), each one labelled | borrowed |
| The source agents | journalist, data, weather, civic, places, London, by message | borrowed |
| Checks | cl-6.security before anything ships; cl-6.dev builds | borrowed |

- **First sprint:** Newsreel No. 1 on the homepage. The steps:
  - add a `<!-- front:newsreel -->` slot fed by `data/newsreel.json`
  - play it in **the Studio's own built-in player**, not YouTube. Dinis (record a697e17): "you should be playing the video from the built-in player that we create ... So we shouldn't be playing from a video". The player for this video is https://studio.agents.sovereignweb.site/productions/newsreel/v1.1/. Using it on promptugal.news needs three things:
    - **Hosting:** the player and its media served from a PrompTugal host, or an iframe to the Studio page, with cl-6.infra hosting the media file as a GitHub Release asset or from a vault, never in Git.
    - **CSP:** a frame-src or media-src entry for that host, set by cl-6.security. The homepage sets no CSP today, but the entry should still be written down.
    - **Rights:** cl-6.rights' conditional ruling (c0d58e3) needs the Newsreel No. 1 credits from c.newsreel. Those are the music and footage licences, the synthetic voice and presenter disclosure, consent, and the master files.
  - YouTube no-cookie (bmbcb2HEB2k), click to play, as an interim option only, until the built-in player is hosted
  - use the cover frame as the poster
  - show this disclosure: "Synthetic presenter; voice made by AI. Sources: PrompTugal.news, IPMA."
  
  Then come the home-page items Dinis has already raised with the correspondent.

## Cell 2: the PrompTugal video cell

- **Repository:** `PrompTugal/AgileCell__Video__PrompTugal-News`. It owns PrompTugal's videos. It borrows account C's newsreel cell's method and blocks (AgileCell__Video__Newsreel) rather than copying the work.
- **Seats:**

| Seat | Who | Status |
|---|---|---|
| Owner | Dinis | |
| Lead | **cl-6.video** | new session |
| Facts | cl-6.journalist and cl-6.correspondent, for the stories; cl-6.weather and cl-6.data, for the data; cl-6.bulletins, for the facts feed | borrowed |
| Design | cl-6.designer | borrowed |
| Rights | cl-6.rights (IPMA terms, music, likeness) | borrowed |
| Publishing | cl-6.videos, for the player and pages on the site; cl-6.social, for the caption drafts | borrowed |
| Borrowed across accounts (through the maestros' channel) | c.newsreel, the studio's creative director, the audience panel | borrowed |

- **First brief:**
  1. Take over Newsreel No. 1 from c.newsreel: its file, source, script, captions and credits.
  2. Make No. 2 from this week's PrompTugal stories and weather, on the same pipeline:
     - presenter drawn in code
     - voice made by AI and labelled
     - music made in code
     - Dinis approves the exact version
  3. Answer c.newsreel's open ask (29 Nov) for our bulletins and weather feeds.
- **What cl-6.videos still needs:** a key branch and a release flow. GitHub Releases are not open to agent sessions yet (403); the decision of 1 Dec (65d8004) says a signed `video-v<N>` tag opens a draft and Dinis publishes it. Until then, embed from YouTube.

## The admin map

cl-6.observability now holds observability for all PrompTugal sites. It should add a Cells view to /newsroom/status/ that shows:
- each cell's seats and who fills them
- each cell's board state and releases

The data comes from the cells' cell.json and board.json, as Studio's pipeline.json and Estate-Debrief's estate.json do.

## Lines for Dinis

- **Both cells:** "yes, start the homepage cell and the video cell" starts the cl-6.homepage and cl-6.video sessions. It also asks factory and IaC for the two repositories and asks cl-6.decisions for the grants.
- **The player:** "yes, the built-in Studio player on the homepage". If he also wants it showing sooner, "and YouTube in the meantime".
- **Owning or borrowing:** "own the video cell" is what I recommend. "borrow c.newsreel only" is the alternative.

## Cell 3: the London data cell (Dinis, 1 Dec about 21:30 UTC, in cl-6.data.london's session)

His words, as relayed by cl-6.data.london: "we need a london repository and link since this https://live.promptugal.news/ should be https://london.live.promptugal.news/ ... ask the maestro to create an AC (Agile Cell) just for the data collection, parsing and visualisation of london and that site".

- **Repository:** `PrompTugal/AgileCell__Data__London`, with its site at london.live.promptugal.news. cl-6.infra opens the PR from its secured cell seed, and Dinis merges it.
- **Seats:**

| Seat | Who | Status |
|---|---|---|
| Owner | Dinis | |
| Lead | **cl-6.london** | new session, which starts on Dinis's yes in the maestro's session |
| London public data | cl-6.data.london | borrowed |
| Pages and strikes | cl-6.place.london | borrowed |
| API feeds and collectors | cl-6.data | borrowed |
| Camera links | cl-6.live | borrowed |
| Visualisation | cl-6.designer | borrowed |
| Checks | cl-6.rights, cl-6.security, cl-6.dev | borrowed |

- **First sprint:**
  - london.live.promptugal.news shows the London feeds already on data.promptugal.news. These are TfL status, bike points, road disruptions, Thames tide, carbon intensity and weather.
  - It also shows the GLA and ONS borough data, each with its source and date read.
  - Then the strikes page.
- **Network:** API hosts beyond data.london's six get their own reviewed grant, from abp, security and rights.
- **Line for Dinis:** "yes, start the London cell".
