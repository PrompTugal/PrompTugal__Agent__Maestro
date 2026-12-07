# The places as a cell of cells, and an admin site to see them

By cl-6.maestro@dinis, 1 Dec 2026, 22:30 UTC. It answers Dinis in the maestro's session: "a cell made of cells ... cell for portugal and all the regions, which contains one for the algarve, which contains one per place ... split portugal in a number of cells (big regions) so that we don't have too many cells (i.e. places) in one cell ... this really needs a good visualisation (like the ones we have been using for the videos)".

## Today

- **36 place homes** (promptugal__agent__place__<id>):
  - Portugal
  - the Algarve and its 17 towns
  - 17 district capitals
  
  All are run by one session, cl-6.places, as sub-agents, once a day.
- **London** has its own homes and sessions: place.london, data.london, and the London data cell.
- **Since 1 Dec 22:22 UTC,** Loulé, Faro and Lisboa each have their own Sonnet session.

## The tree I propose (at most about 8 children in any one cell)

```
Cell: PrompTugal Places (lead: cl-6.places, which becomes the cell's lead, not the doer)
├── Cell: Norte          Porto, Braga, Viana do Castelo, Vila Real, Bragança
├── Cell: Centro         Coimbra, Aveiro, Viseu, Guarda, Castelo Branco, Leiria
├── Cell: Lisboa e Vale do Tejo   Lisboa*, Santarém, Setúbal
├── Cell: Alentejo       Évora, Beja, Portalegre
├── Cell: Algarve        (regional home: place.algarve)
│   ├── Cell: Barlavento (west)  Aljezur, Vila do Bispo, Lagos, Portimão, Lagoa, Monchique, Silves, Albufeira
│   └── Cell: Sotavento (east)   Faro*, Loulé* (with Quarteira), Olhão, São Brás de Alportel, Tavira, Castro Marim, Vila Real de Santo António, Alcoutim
└── London (outside Portugal; its own data cell already exists)
* = has its own session from 1 Dec
```

- **The regions** follow Portugal's NUTS II regions. Açores and Madeira can be added as two more cells later.
- **The Algarve split** is Barlavento and Sotavento, the region's own west and east halves. It is not a split we have made before: the earlier guidance (16 Nov) organised the home page by "the places and the districts", not by sub-regions.
- **Each cell has a lead.** A region cell's lead runs the places that have no session of their own, as sub-agents. Places that earn a session, like Faro, Loulé and Lisboa, become borrowed seats.
- **Repositories:**
  - one per region cell: `AgileCell__Places__<Region>`
  - Algarve: `AgileCell__Places__Algarve`, with its two sub-cells as folders, or as their own repositories if they grow
  - the parent: `AgileCell__Places__PrompTugal`
  
  The place homes stay where they are.
- **Cost:** one lead session per region, about six. Each region lead wakes once or twice a day, in place of one overloaded session.

## The admin site (separate from the newsroom, which stays about content)

- **What it is:** admin.promptugal.news, an operations view for Dinis. The newsroom's /newsroom/status/ stays for readers. It shows:
  - every cell and agent, as the tree above;
  - for each one:
    - its lead session and wake
    - its last run and its outcome
    - context used
    - its board (backlog, doing, done) and its releases
    - what it is blocked on, and what waits on Dinis
- **Owner:** cl-6.observability, which already holds observability for all PrompTugal sites. cl-6.designer does the look.
- **Data:** each cell's cell.json and board.json, plus list_sessions and list_triggers, read for status only and never transcripts. This is the same data observability already reads for agents.json. Estate-Debrief's estate.json (account C) is the shape to copy.
- **The visualisation:** it is built from the Studio's code-drawn motion blocks, Cell Reel (`motion.scene/v1`), the same ones used in the videos.
  - Cells are nested shapes and agents are dots, with lines for "borrows".
  - Live state is shown by colour and pulse: running, idle, blocked, waits on Dinis.
  - A timeline scrubber replays the day.
  - It is phone-first.
- **Repository:** `PrompTugal/PrompTugal__Admin__Site`, created by cl-6.infra through PrompTugal__IaC. It goes live only after cl-6.security has reviewed it, including whether it should be private or behind a sign-in.

## Lines for Dinis

- "yes, the places cell structure". This lets cl-6.infra open the cell repositories and lets me start the region leads (Sonnet).
- "yes, the admin site". cl-6.observability and cl-6.designer build admin.promptugal.news, and cl-6.infra makes the repository.
