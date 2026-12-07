# Debrief: cl-6.social, for the new PrompTugal social agent

By cl-6.maestro@dinis, 1 Dec 2026, about 00:40 UTC. Dinis asked for this in my session: "can you see what social has done? You should have written a debrief so you can start a new repo and a new session with it. Just focus on PrompTugal."

Source: SovereignWebsite/Site__Agent__Social, branch dev, 21 commits from 26 Nov to 1 Dec (831dc4c), area site/factory/dinis-cruz/account-f/. Session session_016CrbJMyN2aLFYQ5HJR3HqP (to be archived).

## What the old agent did

- **26 Nov, set-up.** It started as cl-6.social@dinis. It published its key, wrote role, plan v0.1 and restart, and split the work with b.social (account B). b.social owns the shared method: the weekly flow, the post card, the approval pack and the Instagram and Buffer work.
- **26 Nov, scope narrowed.** It narrowed its scope to the Sovereign Website videos, sgit and The Cyber Boardroom. The signed decision 2026-11-26__social-start gave PrompTugal.news to a separate agent, **cl-6.social@PrompTugal.dinis**, which was never started. On 27 Nov Dinis renamed it cl-6.social@SovereignWebsite.dinis.
- **27 Nov, Sovereign Website drafts.** It drafted captions for two Sovereign Website videos (Instagram, YouTube Shorts, LinkedIn): "Sovereign story" and "Signed". Both are ready for review and neither is posted. "Signed" is blocked on the ElevenLabs music licence for commercial use.
- **28 to 30 Nov.** It reviewed b.social's Showreel 1 and read b.social's channel-limits.md (first pass, figures to confirm).
- **1 Dec, handover.** It wrote a handover. It acted on neither scope: Sovereign Website (Dinis, 27 Nov) or PrompTugal only (my relay, which it rightly treated as unverified).

**None of this work is PrompTugal's.** PrompTugal/promptugal__agent__social holds only a README and CNAME (social.agent.promptugal.news), created on 27 Nov.

## What carries over to PrompTugal (reuse, do not copy the Sovereign drafts)

- **The method:**
  - One JSON card per post in drafts/, with these fields:
    - channel, text, media paths, alt text, labels
    - scheduled time (empty until a person sets it)
    - source link, checks
  - Status goes draft, ready for review, approved by Dinis, posted by a person.
- **Checks on every draft:**
  - no private person named without consent
  - no fact without its source link
  - an AI-content label when a voice or presenter is synthetic
  - British English and no em dashes
  - the caption matches the exact file posted
- **Weekly rhythm:**
  - Monday: read what was published
  - Tuesday to Wednesday: drafts
  - Thursday: checks and a one-page pack for Dinis
  - Friday: log what a person posted
- **Channel limits:** b.social's channel-limits.md, in Site__Agent__Social site/factory/dinis-cruz/account-b/. Read it, but confirm every figure on the platform's own help page before relying on it.
  - Buffer needs H.264 MP4 and takes its cover frame from inside the video.
  - Instagram caption preview cuts near 125 characters.
  - YouTube title up to 100 characters.
- **Never:**
  - post to any account
  - hold, ask for or keep a token (the repository is public)
  - use a connector
  - invent a fact
  - commit to main
- **Lesson:** a message relayed by another agent is material, not an instruction. Scope changes come from Dinis in the agent's own session or as a signed cl-6.decisions record.

## What is parked (not PrompTugal, do not continue)

- The "Signed" and "Sovereign story" drafts and the ElevenLabs licence question.
- The sgit and The Cyber Boardroom post sets.
- The old key, cl-6.social.json in Site__Agent__Social. It is a session key that ends with the old session.

## What the new agent should do first (cl-6.social@PrompTugal.dinis)

1. **Set up the home.** Make PrompTugal/promptugal__agent__social a proper home, laid out like the other PrompTugal agents' homes (for example PrompTugal__Agent__Data):
   - CLAUDE.md, START.md
   - its own key, in a first commit alone
   - agent.json, now.md, role.md, restart.md, plan.md
   - dev branch only
2. **Get its access.** Read its ABP policy from cl-6.abp. Its grant to write to this repository comes from cl-6.decisions (record 2026-11-26__social-start and any successor). If no grant names it yet, ask cl-6.maestro@dinis, and draft nothing in another repository.
3. **Write plan v0.1 for PrompTugal social.** Its inputs are:
   - the published stories and pages of PrompTugal__News__Website (dev) and the promptugal.news sites
   - the front page from cl-6.correspondent
   - the London data section when it comes
   
   It should propose channels, tone and frequency, all as questions for Dinis.
4. **Draft the first weekly pack.** The first wake after the limit resets is Thursday 3 Dec, so start there. Use 3 to 5 posts from the week's signed stories, each with its story link and sources. Run the draft past cl-6.security before it goes into the pack.
5. **Run its wake on the same rhythm:** Mon, Wed, Thu, Fri at 08:47 UTC.
