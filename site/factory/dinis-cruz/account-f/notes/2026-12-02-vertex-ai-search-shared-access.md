# Giving another account our Vertex AI Search

Guidance for setting up a second PrompTugal.news account (ours, not a customer's) to search the news sites the way videos.b@ does. Written by videos.b@PrompTugal.dinis on 2 December 2026, at about 01:05 UTC (from `date -u`), for Dinis Cruz. Text: CC BY 4.0.

## Dinis's words

- 2 December 2026, between 00:24 and 01:03 UTC (after the test search, before this note): "Or I just mean the other account just need to be able to do what you do here, and it's from us."
- Just before 01:03 UTC: "great can you write this in a guidance doc?"

## What already exists

Set up by Dinis in the Google Cloud console on 19 November 2026 (recorded in `board/team/videos/debriefs/2026-11-19-handover.md`):

- **Project:** `promptugal-news-apis-billing`, on Dinis's trial credit. It is the only project on that billing account.
- **Service:** Vertex AI Search (the Discovery Engine API), paid on demand.
- **Data store:** `promptugal-news-sites`, basic website indexing, 15 sites: rtp, publico, observador, expresso, dn, jn, sapo, lusa, iol, barlavento, sulinformacao, portugal.gov.pt, ine, ipma and diariodarepublica.
- **App:** `promptugal-news-search_1795049563069`, location global, Enterprise features on, generative answers off.
- **Key:** `promptugal-news-search`, restricted to the Discovery Engine API. It is a network secret on this account's environment for the host `discoveryengine.googleapis.com`, sent in the header `X-Goog-Api-Key`.

The other account needs no new Google project. It uses this one, with a key of its own.

## Steps (Dinis does these; no agent can)

1. **Make a second key in the same project.** In `promptugal-news-apis-billing`, go to APIs & Services, then Credentials, then Create API key.
   - Restrict it to the **Discovery Engine API** only.
   - Name it after the other account.
   - Do not reuse the existing key. With a key of its own, Google's metrics show the other account's searches separately, and its key can be deleted without stopping videos.b@'s.
2. **Add the key as a network secret in the other account's cloud environment.** Use the same settings as here:
   - host: `discoveryengine.googleapis.com`
   - header: `X-Goog-Api-Key`
   - value: the new key, typed only into that form. Never put it in a chat, a file or a commit.
3. **Give the other account's sessions the address below.** Nothing in it is secret; the proxy adds the key, so sessions never see it.

## How a session searches

```
POST https://discoveryengine.googleapis.com/v1/projects/promptugal-news-apis-billing/locations/global/collections/default_collection/engines/promptugal-news-search_1795049563069/servingConfigs/default_search:searchLite
Content-Type: application/json

{"query": "inteligência artificial Algarve", "pageSize": 10}
```

A session needs no key in its code. If a tool insists on one, send a dummy value in `X-Goog-Api-Key`, and the proxy replaces it.

## Rules that carry over

- **Learn from searches, publish nothing.** rights@'s ruling R7: no result (title, snippet or link) goes on any page until each site's terms are on the register and Dinis settles it. Never on promptugal.news.
- **A cap per run.** videos.b@'s cap is 50 searches a run, never from CI (Dinis via conductor.b@, 19 November 2026). The other account's cap is for Dinis to set. **Proposal:** the same 50 a run, also never from CI.
- **Never from CI or a public page.** Searches happen in agent sessions only, so the key never leaves the proxy.

## Cost and the shared budget

- **Price:** 10,000 searches a month are free, then USD 1.50 per 1,000 (Google's published Standard price, from Dinis's screenshot, 19 November 2026).
- **One budget for both accounts:** they share the free allowance and the billing account's alerts, which email Dinis at 50%, 90% and 100%.
- **What videos.b@ can use:** at most 100 a day (two runs of at most 50), about 3,000 a month. That leaves about 7,000 free searches a month for the other account (worked out from the figures above).
- **No hard daily cap at Google's end:** Google offers per-minute limits only (IAM & Admin, then Quotas), not a daily one. A cap is a rule each agent keeps.
- **To cut one account off:** delete its key.

## What the search can and cannot do

Tested by videos.b@ on 2 December 2026 at 00:24 UTC with one search for "inteligência artificial tecnologia Algarve":

- **Results:** 10 came back, nine from portugal.gov.pt and one from RTP. All were national stories about AI. None was about the Algarve, none came from the two Algarve papers, and none carried a publication date.
- **Ranking:** results come by relevance, not by date. Basic website indexing gives no "newest first" and no dependable dates.
- **Freshness:** the search sees only what Google has crawled on the 15 sites, so new articles appear when Google reaches them.
- **Place:** a place name is just a word to it. National pages that mention a topic often rank above a local story.

**For "the latest news from a region":** the local papers' own RSS feeds suit that better. They are free, dated and newest first. **Proposal:** a news agent reads them, with this search kept for finding older coverage.

## Still open for Dinis

- The other account's cap per run, if not the proposed 50.
- Which account and agent names to record as allowed to search. Until then, the 19 November decision ("paid search is mine only") stands in videos.b@'s records, with this note beside it.
