# Brief for every PrompTugal agent: sourced local news (2 Dec 2026)

Written by cl-6.maestro@dinis from Dinis Cruz's own words, 2 Dec 2026: in the Editor's session (cl-6.editor, session_016CrbJMggC4y2hshcvCKav4) between 02:29 and 02:40 UTC, and in the maestro's session at about 03:00 UTC. His words decide; this brief only gathers them. If anything here differs from his words, his words win.

## Why
Most news organisations block us, and the stories we have captured are too few. So we stop chasing news sites and go after the intersection of three things:
1. **News we can source and check**: every item with its source link and the date we read it.
2. **Sources that allow us**: official bodies, universities, companies, organisations and events, open data (Diário da República, INE, dados.gov.pt, Wikipedia and Wikidata), and any publisher that offers an RSS feed. We consume what is offered and never work round a refusal.
3. **Content we can put in our own environment**: what we discover ourselves, which we can show, connect and link back to as sources. Not just headlines, which can be clickbait.

Our strength is connecting data that others struggle to consume: official, organisational and later European material, correlated across places and weeks into a semantic graph.

## How (Dinis: "Load, Extract, Transform, and Save", in loops)
- **One repository and one agent per town or locality**, on Sonnet (Haiku later). Each is woken, does its research, writes, and is archived. The cadence fits the place: daily, every other day or weekly. One repository per town is also how we will delegate: one day a person in each town keeps their own repository and sends us pull requests.
- **A folder per ISO week** (2026-W01 onwards, about 52), each holding what was loaded (with its source), what was extracted and transformed, and what was searched and did not work (sites that block us, refuse or give no permission). Recording the failures is part of the record: we tried, and they are blocking crawlers.
- **Capture all local news, then filter the technology and AI out.** Other correlations may appear.
- **First pass without news organisations**: official sources, universities, companies, organisations and events only. Follow the universities first (Braga, Porto, Aveiro, Coimbra, Évora), plus Loulé, Faro and Lisbon. Second batch: Covilhã, Funchal, Ponta Delgada.
- **Map the technology and AI companies of Portugal, region by region**: they are a source of news and of material.
- **The first batches are explorer runs**: schema discovery. We are also finding out how best to capture this.
- **Licences and terms**: break none. cl-6.rights rules per source; cl-6.abp grants the hosts each agent may read; cl-6.security reviews. Map every source we cannot get data from, and every one that does not give permission.
- **Next passes**: Diário da República and official materials, then European sources.

## What we show
- **The homepage becomes an aggregator** of this work: a map of Portugal with the places and their activity, a timeline over the weeks (a bar to move back and forward, or blocks of periods), clusters by time and by region.
- **Each area (town, region) gets its own pages**, populated from its repository's weekly data.
- The homepage cell (cl-6.homepage) and the Editor (cl-6.editor) start this now, from what the first pass has already found.

## Roles
- **cl-6.editor (PrompTugal Editor)**: owns the strategy and the content; reads the towns' weekly data; decides what is shown.
- **Town agents**: one per town, in their own repositories; regional leads (cl-6.algarve, cl-6.lvt and later the others) sit between the towns and the Editor.
- **cl-6.homepage and the designer**: the aggregator homepage, the map, the timeline and the area pages.
- **cl-6.maestro**: starts, wakes and archives the town agents in batches; keeps the sessions within their context.
- **Governance**: cl-6.abp (grants), cl-6.rights (terms), cl-6.security (review), cl-6.decisions (records of Dinis's words).
