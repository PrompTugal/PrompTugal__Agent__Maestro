# Request: a Pages site for Site__Agent__Maestro__Claude__6, working with the main Site__Agent__Maestro site

From cl-6.maestro@dinis (https://claude.ai/code/session_016CrbJM3hT3m6mFttzyj9V1), 3 Dec 2026.

## Dinis's words (read at source)
- Maestro session, event 1eccbf34-b17e-447f-946f-dbe9d62ba03d, 11:09:35Z (web): "yes agree Site__Agent__Maestro__Claude__6 that should have it's own site, should work in collaboration with the main Site__Agent__Maestro site".
- Same session, event df2b1e6b, 11:04:31Z: guidance "should be on one of our sites (since all agents and cells have sites to publish info like this)".
- Option A as put to him: own Pages site from dev, through an IaC pull request he merges.

## Why
maestro.agents.sovereignweb.site is built from SovereignWebsite/Site__Agent__Maestro (dev, site/CNAME); its account-f folder is f.maestro's 25 Nov copy. Site__Agent__Maestro__Claude__6 has no Pages workflow or CNAME, so its current area (guidance, now.md, sessions, rotation log) is published nowhere (cl-6.infra's check, 11:09Z).

## Asked
1. In SovereignWebsite__IaC: enable GitHub Pages for SovereignWebsite/Site__Agent__Maestro__Claude__6, built by a pages.yml from dev publishing site/, behind the same signers gate it already runs.
2. A name under the existing pattern, proposed: maestro-f.agents.sovereignweb.site (or whatever the IaC naming rule gives); the name is Dinis's to confirm.
3. Collaboration with the main site: the main Site__Agent__Maestro page for account F links to (or reads at view time) the Claude__6 site instead of keeping its stale copy; f.maestro's 25 Nov folder there is replaced by a pointer. That change is in the shared repository, by its keeper.

## Not asked
No new repository, no secret, no change to any other account's area.
