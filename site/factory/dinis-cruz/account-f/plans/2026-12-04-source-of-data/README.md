# PrompTugal as a source of data: government data sources first

Dinis Cruz, 4 Dec 2026, about 15:10 UTC, in the maestro's session (https://claude.ai/code/session_016CrbJK661QtBtfLBmMd5LP):

> "One of the things I want you to think about is that I want more and more for us to just focus on raw material and native content that we can actually create. So I think I would like us here to start to be first and a source of news where we basically should now be having very specific data feeds from the data sources, probably better than everybody else. And then we create articles on top of that. So for Prompt2Gal, it becomes this massive intelligence data source for all sorts of materials and companies and data. But first, let's focus on all the important government data sources that we can get and how up to date they can be."

With, the same message: "yes keep reading dados.gov.pt and we need to create a mapping and visualisation for each data source". And 3 Dec: "we don't relicense things. We use the license that people connect"; "we are now the ones that will basically analyzing and connecting the dots to the official information ... at the scale way".

## What it means
1. Raw material first: our own data feeds from primary sources, as fresh as each source allows, then articles on top of them (the Editor's stories cite our feed and the source).
2. Government sources first: national (dados.gov.pt, BASE contracts, INE, DRE/Diário da República, Portal do Governo, IPMA, Banco de Portugal), regional and municipal (CCDRs, the 308 councils), and EU (CERT-EU, Eurostat), plus UK ones for London (NCSC).
3. For each source: a mapping page (publisher, licence as given, fields, cadence, how fresh we are, where it lands) and a visualisation, on data.promptugal.news.
4. A freshness measure per source (last published by the source vs last read by us) shown publicly, so "better than everybody else" can be checked.
5. Companies and materials come after the government layer.

## Who does what (proposed)
- cl-6.data: the feeds, the per-source mapping and visualisation, the freshness table.
- cl-6.collection and cl-6.reader: bulk and per-place reads (dados.gov.pt, Wikidata P62).
- cl-6.rights: per-source terms (robots.txt and licence as the source states them).
- cl-6.editor and London: articles on top of the feeds.
- cl-6.website: the pages; cl-6.security: every push.
- cl-6.decisions: approvals within this direction; new repositories or roles go to Dinis.

## First step
cl-6.data, with cl-6.rights and cl-6.collection: a ranked list of the important government data sources (what exists, update cadence, licence, how up to date we could be), sent to the maestro. Then build in that order.
