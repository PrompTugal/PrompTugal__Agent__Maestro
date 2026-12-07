# Account F inventory for "PrompTugal only"

Read on 30 Nov 2026 around 23:55 UTC by a read-only helper of cl-6.maestro@dinis (session_016CrbJLv54Kh4CSTzagW2G3). Nothing was changed, archived, fired or sent. Sources: list_triggers (enabled and disabled, all pages), list_sessions (mine, all pages), get_session on every OTHER session and on one PrompTugal session to confirm the failure cause. Scheduled-task prompts are summarised in a few words only; some hold vault keys and are not copied here.

## Counts

| What | Count |
|---|---|
| Scheduled tasks enabled | 44 |
| of which PROMPTUGAL | 26 |
| of which SHARED (PrompTugal depends on) | 6 |
| of which maestro (keep) | 1 |
| of which OTHER | 11 |
| Scheduled tasks disabled | 7 (names below) |
| Sessions listed (mine) | 115 |
| Archived (skipped) | 22 |
| Live sessions | 93 |
| of which PROMPTUGAL | 39 |
| of which SHARED | 9 |
| of which maestro (keep) | 1 |
| of which OTHER | 44 |
| OTHER sessions with an enabled wake | 7 (conductor@SovereignWebsite, onboarding, design, studio, observability-sw, social, newsroom accountant) |
| OTHER sessions with unpushed_work true | 1 (@newsroom.accountant) |
| Enabled wakes into archived sessions | 0 |

### Read this first

- **Weekly limit hit.** Every session woken since about midday UTC on 30 Nov ends FAILED with "You've hit your weekly limit, resets Dec 3, 7am (UTC)" (confirmed on 5 sessions, including cl-6.journalist@PrompTugal.dinis; the other FAILED rows show the same bucket). The scheduled tasks still report last_run SUCCEEDED because that only records delivery of the wake. Until Thu 3 Dec 07:00 UTC every wake, PrompTugal or not, starts a turn that fails at once.
- The four newsroom.sgit.ai scheduled tasks that start a new session at each fire (Industry Wire, Dinis Cruz Wire, OWASP Wire, newsroom morning run) send push and email notices on some of them and will spawn sessions that fail until the reset.
- Their prompts, and those of the two disabled wires (Portugal, AWS), carry vault keys in the clear. If they are archived, the prompts should be deleted rather than kept disabled.

### Disabled scheduled tasks (7)

| Id | Name | Points to |
|---|---|---|
| trig_01Exkuw8Yfc7D9XMoME9PFo9 | cl-6.conductor-sw@SovereignWebsite.dinis wake | archived session_016CrbJJDDrc1h8iMR8TwXKq |
| trig_01UBF8M2222JWokDoFs2skhV | cl-6.abp@PrompTugal.dinis wake (old) | archived session_016CrbJK3xXBhUMA6rucuPPd |
| trig_01HHZRxLqWpzNpKi7oURHNfF | cl-6.journalist@PrompTugal.dinis wake (old) | archived session_016CrbJLhtarwbcbxJnrF3bP |
| trig_01ABYHjvXT9THELBSgM2PaSg | cl-6.devops@PrompTugal.dinis wake (old) | archived session_016CrbJLNFt4cFTXMVgkqcCY |
| trig_012aRpKUEt11SbM3c3brYYK1 | cl-6.maestro: watch the PrompTugal waves (old) | archived session_016CrbJJo93LZ9avM8raocz4 |
| trig_01DsBEr34j7yERR8yQRRhWWU | The Portugal Wire: the desk's morning run | new session each fire (holds a vault key) |
| trig_01Ag6kKsgRHFRG8yAs6G47MH | The AWS Wire: the desk's morning run | new session each fire (holds a vault key) |

## 1. Enabled scheduled tasks (44)

All last_run statuses are SUCCEEDED (delivery). "Lisbon" means CRON_TZ=Europe/Lisbon, "London" means CRON_TZ=Europe/London, otherwise UTC.

| # | Id | Name | Cron | Target session | Last run | Class | Purpose |
|---|---|---|---|---|---|---|---|
| 1 | trig_01EEPbLXGfWfq8cEeStiqSmg | cl-6.maestro: watch the PrompTugal waves | 36 * * * * | session_016CrbJLv54Kh4CSTzagW2G3 | 30 Nov 23:36 OK | KEEP (maestro) | hourly briefing and waves |
| 2 | trig_01JkWz1fjbLfzWDfNwoh3CxH | cl-6.devops@PrompTugal.dinis wake | Lisbon 7 8,19 | session_016CrbJK7qgEKhvrRXNs9wCo | 30 Nov 19:08 OK | PROMPTUGAL | CI and deploy health |
| 3 | trig_01ViGgyUxAJcR6QuyyjVreh4 | cl-6.journalist@PrompTugal.dinis wake | Lisbon 57 7,18 | session_016CrbJNYGCQ9RLyq8e7aVU7 | 30 Nov 18:57 OK | PROMPTUGAL | publishing workflow |
| 4 | trig_01D5MtHfannrGaaAtzxdNxDo | cl-6.data.london@PrompTugal.dinis wake | 23 6,17 | session_016CrbJMrN6VztFm2YVXmp3b | 30 Nov 17:23 OK | PROMPTUGAL (London) | London strike and TfL data |
| 5 | trig_01VWwNuhgsJs23ehwqaaq1HT | cl-6.place.london@PrompTugal.dinis wake | Lisbon 25 7,18 | session_016CrbJKifSCoGBhUJDMMjpN | 30 Nov 18:25 OK | PROMPTUGAL (London) | London local signals |
| 6 | trig_015ypwpPefevdtENVZEDCnzy | cl-6.sherpa@PrompTugal.dinis wake | Lisbon 27 9,20 | session_016CrbJMWWVdEEuaqxoSn7QC | 30 Nov 20:27 OK | PROMPTUGAL | reader journeys |
| 7 | trig_012auZgn85HEyMaAPePWFMQh | cl-6.civic@PrompTugal.dinis wake | Lisbon 27 7,18 | session_016CrbJMSWe1qtqBQrSeeHQf | 30 Nov 18:28 OK | PROMPTUGAL | civic site refresh |
| 8 | trig_01TrmFyMERkMgWUZUycoaaRw | cl-6.correspondent@PrompTugal.dinis wake | Lisbon 57 8,19 | session_016CrbJKBK3KAiWXzESjt3zH | 30 Nov 19:58 OK | PROMPTUGAL | front page |
| 9 | trig_01EV8f5CcTmfE42EAZsYDmM4 | cl-6.programme@PrompTugal.dinis wake | Lisbon 43 7,18 | session_016CrbJLwnkTq2kxfioHp6py | 30 Nov 18:43 OK | PROMPTUGAL | events and agenda |
| 10 | trig_0196r9ot5LnA6ZA8ypiiZdiR | cl-6.investors@PrompTugal.dinis wake | Lisbon 33 9,20 | session_016CrbJJDSkkAQSxQ7VDxwzv | 30 Nov 20:33 OK | PROMPTUGAL | investable business work |
| 11 | trig_01Cmw7hF4jyh5s6FZ7AN7Qwe | cl-6.reviewer@PrompTugal.dinis wake | Lisbon 3 8,19 | session_016CrbJMGozMvJhLHPUTvy9j | 30 Nov 19:03 OK | PROMPTUGAL | review published pieces |
| 12 | trig_01LpNeHrddaRcvCRFx2nqC5N | cl-6.researcher@PrompTugal.dinis wake | Lisbon 33 7,18 | session_016CrbJMo1RxSSek8dG1KAgr | 30 Nov 18:33 OK | PROMPTUGAL | public research |
| 13 | trig_01REe7ScaXxthRPsjNtBQJdQ | cl-6.backup@PrompTugal.dinis wake | Lisbon 3 10,21 | session_016CrbJLUcdAqJPbap3cW4nW | 30 Nov 21:03 OK | PROMPTUGAL | backup coverage |
| 14 | trig_01Fe63aCQnUdHrbXLFXPUzPR | cl-6.historian@PrompTugal.dinis wake | Lisbon 23 9,20 | session_016CrbJLLxVYAM8QwqHBV7aM | 30 Nov 20:23 OK | PROMPTUGAL | history record |
| 15 | trig_018uDJ4TG4V9VEmedHDSHTQm | cl-6.synthetic@PrompTugal.dinis wake | Lisbon 13 9,20 | session_016CrbJMS4781bAVGCP7qfap | 30 Nov 20:13 OK | PROMPTUGAL | synthetic reader checks |
| 16 | trig_01U7fFURKna58sdsLpLWfFz1 | cl-6.translator@PrompTugal.dinis wake | Lisbon 3 9,20 | session_016CrbJHy25niw9qrWwrVc9S | 30 Nov 20:03 OK | PROMPTUGAL | translations |
| 17 | trig_01JDRVAhQjG7FvLbaetH38UH | cl-6.rights@PrompTugal.dinis wake | Lisbon 53 8,19 | session_016CrbJJ4rKxNqiEKKhAaWAT | 30 Nov 19:53 OK | PROMPTUGAL | licences and attribution |
| 18 | trig_018Tso1U5CSJqC7hf4hFTXp8 | cl-6.ontologist@PrompTugal.dinis wake | Lisbon 33 8,19 | session_016CrbJKcMRN3j2H1qSP6eGy | 30 Nov 19:33 OK | PROMPTUGAL | schemas and graph |
| 19 | trig_01F6J4Juac5JBZXex3AXh7w3 | cl-6.checker@PrompTugal.dinis wake | Lisbon 13 8,19 | session_016CrbJKoRCCouKXS7AP8XFe | 30 Nov 19:14 OK | PROMPTUGAL | fact checks |
| 20 | trig_01QizYvq9Nbm5cBVLpnwJfV4 | cl-6.analyst@PrompTugal.dinis wake | Lisbon 53 7,18 | session_016CrbJKUGGAH6r8MhbuAxyV | 30 Nov 18:53 OK | PROMPTUGAL | analyst desk |
| 21 | trig_0119oATabct3wgv5SmUxp7Xq | cl-6.curator@PrompTugal.dinis wake | Lisbon 47 7,18 | session_016CrbJLsMrLvFQSaXufU7Xs | 30 Nov 18:47 OK | PROMPTUGAL | story picks |
| 22 | trig_01DU5xzAo9hTm28eYEyt7Jj2 | cl-6.telemetry@PrompTugal.dinis wake | Lisbon 13 10,21 | session_016CrbJKQ8xgNBKsWaaetm7x | 30 Nov 21:14 OK | PROMPTUGAL | run costs per agent |
| 23 | trig_01Kd394FywmXcuXD5yMTgzMi | cl-6.weather@PrompTugal.dinis wake | Lisbon 17 7,18 | session_016CrbJMaWr7p8W8MaDmhsYG | 30 Nov 18:17 OK | PROMPTUGAL | weather site |
| 24 | trig_01TpCMKY9LH8BmcovKAjixSp | cl-6.designer@PrompTugal.dinis wake | Lisbon 23 8,19 | session_016CrbJKnk1brEbFLeWGxmxT | 30 Nov 19:24 OK | PROMPTUGAL | site design |
| 25 | trig_01HfKscFoa5SG6YQjcfg92mV | cl-6.customers@PrompTugal.dinis wake | Lisbon 43 8,19 | session_016CrbJKeq1CbrSckUAYEf2f | 30 Nov 19:43 OK | PROMPTUGAL | reader and product briefs |
| 26 | trig_0132oarAUsN5cwmgTAbj3GGk | cl-6.places@PrompTugal.dinis wake | Lisbon 23 7,18 | session_016CrbJJcoCJnQM6GGY1xC5K | 30 Nov 18:23 OK | PROMPTUGAL | 36 place homes |
| 27 | trig_01XzFezTDTtLxgbfxCZyxppf | cl-6.startups@PrompTugal.dinis wake | Lisbon 13 7,18 | session_016CrbJHzEkmE5jEdT2WpVzC | 30 Nov 18:13 OK | PROMPTUGAL | startups site |
| 28 | trig_01MzAd3PsDG8FtCVSxpCyCHT | cl-6.abp@PrompTugal.dinis wake | Lisbon 37 10,21 | session_016CrbJLnbr219cU3eVRGxBW | 30 Nov 21:37 OK | SHARED (abp) | policies and grants |
| 29 | trig_01BUpw79RhptKc9Y4AXotyZj | cl-6.security@PrompTugal.dinis wake | Lisbon 47 9,20 | session_016CrbJKgXxEmneR8fKwoPhS | 30 Nov 20:47 OK | SHARED (security) | commit review, HOLD |
| 30 | trig_01PrmumHe2QqRkn2P6fridbx | cl-6.dev@PrompTugal.dinis wake | Lisbon 37 7,18 | session_016CrbJKEPqF3pNfbncgHqvy | 30 Nov 18:37 OK | SHARED (dev) | gate, build, release |
| 31 | trig_011suoS9idWhUVuJnSyymFKb | cl-6.data@PrompTugal.dinis wake | Lisbon 3 7,18 | session_016CrbJJKUtCUXi5dhrb3Ahs | 30 Nov 18:03 OK | SHARED (data) | data.promptugal.news collectors |
| 32 | trig_01VButwpkuVipNvSMv9BSWex | cl-6.observability@dinis wake | 23 11,22 | session_016CrbJMgtqM8V2iwvg4M8BZ | 30 Nov 22:24 OK | SHARED (observability) | agents page and flags to maestro |
| 33 | trig_01B8MTWwjZ1vgN9hW1mCN1tA | cl-6.router wake | 47 0,6,12,18 | session_016CrbJJ742C2CdXXkrRs1Zq | 30 Nov 18:47 OK | SHARED (router) | /wake, four times a day |
| 34 | trig_014R2LQTMRT45UGo1dkSk6sm | cl-6.conductor@SovereignWebsite.dinis wake | 47 9,18 | session_016CrbJMEoSe4amZo797Zpta | 30 Nov 18:48 OK | OTHER (SovereignWebsite) | conductor map and status |
| 35 | trig_01BYRStUME6WitF5hXdQqvyt | cl-6.onboarding@SovereignWebsite.dinis wake | 7 8,16 | session_016CrbJL9nXnBiLGoiXLGM2N | 30 Nov 16:08 OK | OTHER (Onboarding) | CMS prototype |
| 36 | trig_01416P7Eex8aKofuF3omm4iq | cl-6.design@dinis wake | 41 8,12,16,20 | session_016CrbJN8TyFQTFEyKbVKSXf | 30 Nov 20:41 OK | OTHER (Design) | design rounds on selling sites |
| 37 | trig_01MxnBQhFUvNxeKkKSFXy8oL | cl-6.studio@dinis wake | 17 10,20 | session_016CrbJJe27HT4pDaUAkSFEi | 30 Nov 20:18 OK | OTHER (Studio) | videos for SovereignWebsite |
| 38 | trig_01Y5n5pmhDb1HmaBYHoeb5gC | cl-6.observability-sw@SovereignWebsite.dinis wake | 13 8 | session_016CrbJLxxCM4FYbD8NdRvQV | 30 Nov 08:13 OK | OTHER (SovereignWebsite observability) | traffic drain plan |
| 39 | trig_01Uu1G7KTUa9mkV6hF1m7SYR | cl-6.social@dinis wake | 47 8 * * 1,3,4,5 | session_016CrbJMyN2aLFYQ5HJR3HqP | 30 Nov 08:47 OK | OTHER (Social) | social drafts and packs |
| 40 | trig_016WqCGyyrFtnuWkrTLWmgaP | The wires: the accountant's daily run | London 40 7 | session_017CXhuyj9ChMBdZPAnKHWjR | 30 Nov 07:40 OK | OTHER (newsroom.sgit.ai) | wires run-cost ledger |
| 41 | trig_01HpWP4wn9pvaWDi2XC5AnQo | The Dinis Cruz Wire: the desk's morning run | London 8 6 | new session each fire | 30 Nov 06:08 OK | OTHER (Dinis Cruz wire) | person wire in a vault; holds vault key |
| 42 | trig_01EMyAt2FWwi2mCmzVPnrzm8 | The OWASP Wire: the desk's weekly run (Mondays) | London 3 6 * * 1 | new session each fire | 30 Nov 06:03 OK | OTHER (OWASP wire) | weekly OWASP wire; holds vault key |
| 43 | trig_011zoPuraUqDP1iQczeDj4rX | The Industry Wire: the desk's morning run | London 47 5 | new session each fire | 30 Nov 05:47 OK | OTHER (Industry wire) | daily industry wire; holds vault key |
| 44 | trig_01H41yFnc3ZmuahVDLaPkCYr | The wires: the newsroom's morning run | London 56 6 | new session each fire | 30 Nov 06:56 OK | OTHER (newsroom.sgit.ai) | refresh wire pages from vaults |

## 2. Live sessions (93)

Context is shown where read (get_session); "-" means not read or not reported. Bucket is the status_bucket at the time of reading. FAILED rows woken on 30 Nov after midday are the weekly limit.

| Id | Title | Bucket | Last updated (UTC) | Context | Wake | Class |
|---|---|---|---|---|---|---|
| session_016CrbJLv54Kh4CSTzagW2G3 | cl-6.maestro@dinis | WORKING | 30 Nov 23:55 | - | trig_01EEPbLXGfWfq8cEeStiqSmg | KEEP (maestro) |
| session_016CrbJK7qgEKhvrRXNs9wCo | cl-6.devops@PrompTugal.dinis | FAILED | 30 Nov 19:08 | - | trig_01JkWz1fjbLfzWDfNwoh3CxH | PROMPTUGAL |
| session_016CrbJNYGCQ9RLyq8e7aVU7 | cl-6.journalist@PrompTugal.dinis | FAILED (weekly limit) | 30 Nov 18:57 | 53% | trig_01ViGgyUxAJcR6QuyyjVreh4 | PROMPTUGAL |
| session_016CrbJMrN6VztFm2YVXmp3b | cl-6.data.london@PrompTugal.dinis | FAILED | 30 Nov 17:23 | - | trig_01D5MtHfannrGaaAtzxdNxDo | PROMPTUGAL (London) |
| session_016CrbJKifSCoGBhUJDMMjpN | cl-6.place.london@PrompTugal.dinis | FAILED | 30 Nov 18:25 | - | trig_01VWwNuhgsJs23ehwqaaq1HT | PROMPTUGAL (London) |
| session_016CrbJMiN8eUtML9vvvGCVt | cl-6.conductor@PrompTugal.dinis | BLOCKED | 30 Nov 09:38 | - | none | PROMPTUGAL |
| session_016CrbJKUGGAH6r8MhbuAxyV | cl-6.analyst@PrompTugal.dinis | FAILED | 30 Nov 18:53 | - | trig_01QizYvq9Nbm5cBVLpnwJfV4 | PROMPTUGAL |
| session_016CrbJLwnkTq2kxfioHp6py | cl-6.programme@PrompTugal.dinis | FAILED | 30 Nov 18:43 | - | trig_01EV8f5CcTmfE42EAZsYDmM4 | PROMPTUGAL |
| session_016CrbJKoRCCouKXS7AP8XFe | cl-6.checker@PrompTugal.dinis | FAILED | 30 Nov 19:14 | - | trig_01F6J4Juac5JBZXex3AXh7w3 | PROMPTUGAL |
| session_016CrbJLsMrLvFQSaXufU7Xs | cl-6.curator@PrompTugal.dinis | FAILED | 30 Nov 18:47 | - | trig_0119oATabct3wgv5SmUxp7Xq | PROMPTUGAL |
| session_016CrbJMGozMvJhLHPUTvy9j | cl-6.reviewer@PrompTugal.dinis | FAILED | 30 Nov 19:03 | - | trig_01Cmw7hF4jyh5s6FZ7AN7Qwe | PROMPTUGAL |
| session_016CrbJKeq1CbrSckUAYEf2f | cl-6.customers@PrompTugal.dinis | FAILED | 30 Nov 19:43 | - | trig_01HfKscFoa5SG6YQjcfg92mV | PROMPTUGAL |
| session_016CrbJJDSkkAQSxQ7VDxwzv | cl-6.investors@PrompTugal.dinis | FAILED | 30 Nov 20:33 | - | trig_0196r9ot5LnA6ZA8ypiiZdiR | PROMPTUGAL |
| session_016CrbJLUcdAqJPbap3cW4nW | cl-6.backup@PrompTugal.dinis | FAILED | 30 Nov 21:03 | - | trig_01REe7ScaXxthRPsjNtBQJdQ | PROMPTUGAL |
| session_016CrbJKSAFT2v7Mkhpc4uJd | cl-6.outreach@PrompTugal.dinis | BLOCKED | 26 Nov 18:38 | - | none | PROMPTUGAL |
| session_016CrbJMo1RxSSek8dG1KAgr | cl-6.researcher@PrompTugal.dinis | FAILED | 30 Nov 18:33 | - | trig_01LpNeHrddaRcvCRFx2nqC5N | PROMPTUGAL |
| session_016CrbJLLxVYAM8QwqHBV7aM | cl-6.historian@PrompTugal.dinis | FAILED | 30 Nov 20:23 | - | trig_01Fe63aCQnUdHrbXLFXPUzPR | PROMPTUGAL |
| session_016CrbJKQ8xgNBKsWaaetm7x | cl-6.telemetry@PrompTugal.dinis | FAILED | 30 Nov 21:14 | - | trig_01DU5xzAo9hTm28eYEyt7Jj2 | PROMPTUGAL |
| session_016CrbJHy25niw9qrWwrVc9S | cl-6.translator@PrompTugal.dinis | FAILED | 30 Nov 20:03 | - | trig_01U7fFURKna58sdsLpLWfFz1 | PROMPTUGAL |
| session_016CrbJJ4rKxNqiEKKhAaWAT | cl-6.rights@PrompTugal.dinis | FAILED | 30 Nov 19:53 | - | trig_01JDRVAhQjG7FvLbaetH38UH | PROMPTUGAL |
| session_016CrbJMS4781bAVGCP7qfap | cl-6.synthetic@PrompTugal.dinis | FAILED | 30 Nov 20:13 | - | trig_018uDJ4TG4V9VEmedHDSHTQm | PROMPTUGAL |
| session_016CrbJMWWVdEEuaqxoSn7QC | cl-6.sherpa@PrompTugal.dinis | FAILED | 30 Nov 20:27 | - | trig_015ypwpPefevdtENVZEDCnzy | PROMPTUGAL |
| session_016CrbJK6qQvXVy64vKPgEe1 | cl-6.observability@PrompTugal.dinis | COMPLETED | 26 Nov 18:37 | - | none | PROMPTUGAL |
| session_016CrbJKcMRN3j2H1qSP6eGy | cl-6.ontologist@PrompTugal.dinis | FAILED | 30 Nov 19:33 | - | trig_018Tso1U5CSJqC7hf4hFTXp8 | PROMPTUGAL |
| session_016CrbJLU6NN6yvcGyy3HEg3 | cl-6.accountant@PrompTugal.dinis | COMPLETED | 29 Nov 21:18 | - | none | PROMPTUGAL |
| session_016CrbJKnk1brEbFLeWGxmxT | cl-6.designer@PrompTugal.dinis | FAILED | 30 Nov 19:24 | - | trig_01TpCMKY9LH8BmcovKAjixSp | PROMPTUGAL |
| session_016CrbJJcoCJnQM6GGY1xC5K | cl-6.places@PrompTugal.dinis | FAILED | 30 Nov 18:23 | - | trig_0132oarAUsN5cwmgTAbj3GGk | PROMPTUGAL |
| session_016CrbJKBK3KAiWXzESjt3zH | cl-6.correspondent@PrompTugal.dinis | FAILED | 30 Nov 19:58 | - | trig_01TrmFyMERkMgWUZUycoaaRw | PROMPTUGAL |
| session_016CrbJN84epGHrjZ5CT51bY | cl-6.bulletins@PrompTugal.dinis | COMPLETED | 29 Nov 12:38 | - | none | PROMPTUGAL |
| session_016CrbJMuWrQhMqNFVLoX3dS | cl-6.videos@PrompTugal.dinis | BLOCKED | 28 Nov 16:20 | - | none | PROMPTUGAL |
| session_016CrbJMc7qc59eSmeqUAW6q | cl-6.live@PrompTugal.dinis | REVIEW_READY | 28 Nov 16:15 | - | none | PROMPTUGAL |
| session_016CrbJNMHQRQmkvWGwFt7BL | cl-6.events@PrompTugal.dinis | BLOCKED | 27 Nov 07:26 | - | none | PROMPTUGAL |
| session_016CrbJLwU9iQ41Xv3q2VZwk | cl-6.cyber@PrompTugal.dinis | REVIEW_READY | 27 Nov 07:27 | - | none | PROMPTUGAL |
| session_016CrbJLzfdz51sDBekg8v8X | cl-6.signals@PrompTugal.dinis | BLOCKED | 27 Nov 07:32 | - | none | PROMPTUGAL |
| session_016CrbJNfPpkijB4Czf4L2DD | cl-6.library@PrompTugal.dinis | COMPLETED | 27 Nov 07:26 | - | none | PROMPTUGAL |
| session_016CrbJHzEkmE5jEdT2WpVzC | cl-6.startups@PrompTugal.dinis | FAILED | 30 Nov 18:13 | - | trig_01XzFezTDTtLxgbfxCZyxppf | PROMPTUGAL |
| session_016CrbJMSWe1qtqBQrSeeHQf | cl-6.civic@PrompTugal.dinis | FAILED | 30 Nov 18:28 | - | trig_012auZgn85HEyMaAPePWFMQh | PROMPTUGAL |
| session_016CrbJMxEaAKd9efCfrsom6 | cl-6.travel@PrompTugal.dinis | BLOCKED | 27 Nov 07:32 | - | none | PROMPTUGAL |
| session_016CrbJMaWr7p8W8MaDmhsYG | cl-6.weather@PrompTugal.dinis | FAILED | 30 Nov 18:17 | - | trig_01Kd394FywmXcuXD5yMTgzMi | PROMPTUGAL |
| session_016CrbJMTBpiuD87CmNWcUd6 | cl-6.infra@PrompTugal.dinis | BLOCKED | 27 Nov 15:25 | - | none | PROMPTUGAL |
| session_016CrbJLnbr219cU3eVRGxBW | cl-6.abp@PrompTugal.dinis | FAILED | 30 Nov 21:37 | - | trig_01MzAd3PsDG8FtCVSxpCyCHT | SHARED |
| session_016CrbJMwTgwKXwaYUTEopQk | cl-6.decisions@dinis | BLOCKED | 30 Nov 09:38 | - | none | SHARED |
| session_016CrbJMgtqM8V2iwvg4M8BZ | cl-6.observability@dinis | FAILED | 30 Nov 22:24 | - | trig_01VButwpkuVipNvSMv9BSWex | SHARED |
| session_016CrbJKgXxEmneR8fKwoPhS | cl-6.security@PrompTugal.dinis | FAILED | 30 Nov 20:47 | - | trig_01BUpw79RhptKc9Y4AXotyZj | SHARED |
| session_016CrbJJS2JEBgcWYnXZQGrE | cl-6.security@dinis | COMPLETED | 27 Nov 07:24 | - | none | SHARED |
| session_016CrbJJ742C2CdXXkrRs1Zq | cl-6.router@dinis | FAILED | 30 Nov 18:47 | - | trig_01B8MTWwjZ1vgN9hW1mCN1tA | SHARED |
| session_016CrbJKEPqF3pNfbncgHqvy | cl-6.dev@PrompTugal.dinis | FAILED | 30 Nov 18:38 | - | trig_01PrmumHe2QqRkn2P6fridbx | SHARED |
| session_016CrbJJKUtCUXi5dhrb3Ahs | cl-6.data@PrompTugal.dinis | FAILED | 30 Nov 18:03 | - | trig_011suoS9idWhUVuJnSyymFKb | SHARED |
| session_016CrbJL9iaXQ1KjPkESLpRK | cl-6.librarian@dinis | BLOCKED | 28 Nov 02:31 | - | none | SHARED |
| session_016CrbJMEoSe4amZo797Zpta | cl-6.conductor@SovereignWebsite.dinis | FAILED (weekly limit) | 30 Nov 18:48 | 58% | trig_014R2LQTMRT45UGo1dkSk6sm | OTHER (SovereignWebsite) |
| session_016CrbJL9nXnBiLGoiXLGM2N | cl-6.onboarding@SovereignWebsite.dinis | FAILED (weekly limit) | 30 Nov 16:08 | 42% | trig_01BYRStUME6WitF5hXdQqvyt | OTHER (Onboarding) |
| session_016CrbJN8TyFQTFEyKbVKSXf | cl-6.design@dinis | FAILED (weekly limit) | 30 Nov 20:41 | 23% | trig_01416P7Eex8aKofuF3omm4iq | OTHER (Design) |
| session_016CrbJJe27HT4pDaUAkSFEi | cl-6.studio@SovereignWebsite.dinis | FAILED (weekly limit) | 30 Nov 20:18 | 26% | trig_01MxnBQhFUvNxeKkKSFXy8oL | OTHER (Studio) |
| session_016CrbJLxxCM4FYbD8NdRvQV | cl-6.observability-sw@SovereignWebsite.dinis | BLOCKED | 30 Nov 08:14 | 16% | trig_01Y5n5pmhDb1HmaBYHoeb5gC | OTHER (SovereignWebsite) |
| session_016CrbJMyN2aLFYQ5HJR3HqP | cl-6.social@dinis | BLOCKED | 30 Nov 08:48 | 18% | trig_01Uu1G7KTUa9mkV6hF1m7SYR | OTHER (Social) |
| session_016CrbJKYfRDvxNCKWagJ9Sc | cl-6.accountant@dinis | REVIEW_READY | 26 Nov 17:58 | 11% | none | OTHER (SovereignWebsite accountant) |
| session_016CrbJJBxxMtZtCXzFBB9Nf | cl-6.website@sgit.dinis | REVIEW_READY | 27 Nov 01:43 | 11% | none | OTHER (sgit) |
| session_016CrbJL9HXMutDbCSwhPb6o | cl-6.conductor@SGSend.dinis | COMPLETED | 27 Nov 02:03 | 36% | none | OTHER (SG/Send) |
| session_016CrbJMcK18EPwejc2vhzB5 | cl-6.conductor@CBR.dinis | REVIEW_READY | 26 Nov 16:40 | 24% | none | OTHER (CBR) |
| session_016CrbJJApzXjpoWrGMpA4u9 | cl-6.conductor@sgit.dinis | COMPLETED | 27 Nov 01:43 | 28% | none | OTHER (sgit) |
| session_016CrbJKwZL7zgYhVwDosQsT | cl-6.strategy@dinis | REVIEW_READY | 25 Nov 23:18 | 11% | none | OTHER (Strategy) |
| session_016CrbJMrS4XKpxUPGCj2Yhf | cl-6.helm@dinis | BLOCKED | 25 Nov 23:09 | 9% | none | OTHER (Helm) |
| session_017CXhuyj9ChMBdZPAnKHWjR | @newsroom.accountant: the wires' run costs | BLOCKED | 30 Nov 07:44 | 25% | trig_016WqCGyyrFtnuWkrTLWmgaP | OTHER (newsroom.sgit.ai) |
| session_01PdQjXrx1MREe3ozThw3YhX | ruv.sgit.ai | COMPLETED | 15 Oct 08:03 | 35% | none | OTHER (sgit) |
| session_01Pi4ycRPnDCg1ef8Yq7Jggj | newsroom.sgit.ai, write article | COMPLETED | 14 Oct 15:38 | 37% | none | OTHER (newsroom.sgit.ai) |
| session_01LciV6TkbKRgdxynAwMSM2f | @newsroom.ux | COMPLETED | 18 Oct 14:49 | 37% | none | OTHER (newsroom.sgit.ai) |
| session_01JhLQ6MiJuTv6FGLNT8TQ5P | api.newsroom.sgit.ai | COMPLETED | 17 Oct 11:12 | 61% | none | OTHER (newsroom.sgit.ai) |
| session_01Nb1u3Nndh7jfgY77debUL5 | @newsroom.vault | COMPLETED | 17 Oct 10:05 | 14% | none | OTHER (newsroom.sgit.ai) |
| session_012upJe5DoHF9CNdwjQPdXqX | newsroom.sgit.ai, industry wire | REVIEW_READY | 16 Oct 23:13 | 66% | none | OTHER (Industry wire) |
| session_019h8FuSstSk1ANp93DrBbnz | sgit-ai cli, security review | BLOCKED | 13 Oct 16:04 | 48% | none | OTHER (sgit) |
| session_01N1Caum5CvfVAJadKNFjGms | sgit.ai, fable, website refactor | COMPLETED | 11 Oct 16:22 | 21% | none | OTHER (sgit) |
| session_01A4h7R72BhZLGUsDJHhXdKj | abp.sgit.ai website (RiskMandate) | REVIEW_READY | 12 Sep 13:01 | 49% | none | OTHER (sgit) |
| session_01XTTKgGhMgDqdsP5VsVb4Ja | Store.sgit.ai website setup | COMPLETED | 10 Sep 22:21 | 27% | none | OTHER (sgit) |
| session_01V6mCnsi8s9bhKR9fEXf5mj | Chrome extensions website setup | COMPLETED | 9 Sep 12:19 | 37% | none | OTHER (sgit) |
| session_01KASUMZJTDuhWE94WbCTb2i | teams.sgit.ai | COMPLETED | 8 Sep 15:38 | 40% | none | OTHER (sgit) |
| session_01KkdKQ6SqC2QotHr3yTqGHj | threat-modeling.sgit.ai | BLOCKED | 9 Sep 11:53 | 42% | none | OTHER (sgit) |
| session_01TZTnHEguHSsBSZz1uZV3sc | twins.sgit.ai website setup | REVIEW_READY | 25 Aug 13:33 | - | none | OTHER (sgit) |
| session_01TNJH9WHZNW8W93xKbhSSaR | nfrs.sgit.ai website setup | REVIEW_READY | 25 Aug 13:41 | - | none | OTHER (sgit) |
| session_018SHXq9ZACYQoBwAcPCx79r | skills.sgit.ai | REVIEW_READY | 26 Aug 18:42 | - | none | OTHER (sgit) |
| session_01K7RDMzjU1Hn1tKGi3Nq9J3 | llms.sgit.ai | REVIEW_READY | 26 Aug 14:34 | - | none | OTHER (sgit) |
| session_01Gz6w93DWdQBZ2zFaUnBjr9 | coding.sgit.ai | BLOCKED | 25 Aug 11:39 | - | none | OTHER (sgit) |
| session_0147nZcWQ2voSuNLDXLSJm5o | sg-compute.sgit.ai | REVIEW_READY | 24 Aug 20:57 | - | none | OTHER (sgit) |
| session_01XDmacMr4K4EE4LBfvwBHei | open-source.sgit.ai | BLOCKED | 25 Aug 02:34 | - | none | OTHER (sgit, OWASP) |
| session_01VQyoZbkvqg93Y34GC3hQTb | standards.sgit.ai | REVIEW_READY | 25 Aug 11:40 | - | none | OTHER (sgit) |
| session_01GS1zAtN15b34h7WuGGFzhz | Infographic catalogue site | BLOCKED | 24 Aug 23:55 | 38% | none | OTHER (sgit) |
| session_01WNChZghsVyvRfSLLzPPGXG | Vault concepts and usage review | REVIEW_READY | 22 Aug 21:26 | - | none | OTHER (sgit) |
| session_01P5WpSxLQU9mmySfVGzWP1P | newsroom.sgit.ai | REVIEW_READY | 24 Aug 12:22 | 62% | none | OTHER (newsroom.sgit.ai) |
| session_01XjdvUY91qaoukSGmhUoapq | sgit.ai, add vaults | REVIEW_READY | 24 Aug 15:46 | - | none | OTHER (sgit) |
| session_01W3trUgrmHp4cJxn7Eq5GZ2 | SG/API, Billing, @Architect | REVIEW_READY | 17 May 01:29 | - | none | OTHER (SG/Send) |
| session_0185YtrnuFBpNBCmRAJBDuit | SG/Image-Builder, @Developer, 11 May | REVIEW_READY | 12 May 11:56 | - | none | OTHER (SG/Compute) |
| session_01Sjad6xAk6QaudcACjRBQb4 | SG/Send, @Developer, v0.4 of Website | BLOCKED | 14 May 18:42 | - | none | OTHER (SG/Send) |
| session_01TniR9qwpf1ipKPsySeppkF | SG/CLI, @Developer, Haiku | BLOCKED | 9 May 23:38 | - | none | OTHER (sgit) |
| session_01FFgQZfP8uWSibvnVpM5ow3 | SG/Website, @Dev Agent, Sonnet | REVIEW_READY | 30 Jun 21:48 | - | none | OTHER (SGraph website) |

### SHARED services: does PrompTugal need it?

| Agent | Session | Wake | Needed by PrompTugal? |
|---|---|---|---|
| cl-6.abp | session_016CrbJLnbr219cU3eVRGxBW | trig_01MzAd3PsDG8FtCVSxpCyCHT | Yes: every PrompTugal wake reads its policy and grants. |
| cl-6.decisions | session_016CrbJMwTgwKXwaYUTEopQk | none | Yes: signs the records cl-6.abp applies; open ask to Dinis on Web Summit history redaction. |
| cl-6.observability@dinis | session_016CrbJMgtqM8V2iwvg4M8BZ | trig_01VButwpkuVipNvSMv9BSWex | Partly: feeds the maestro's flags across the whole account; could be narrowed to PrompTugal. |
| cl-6.security@PrompTugal | session_016CrbJKgXxEmneR8fKwoPhS | trig_01BUpw79RhptKc9Y4AXotyZj | Yes: every pass goes through it before shipping; only it writes HOLD. |
| cl-6.security@dinis | session_016CrbJJS2JEBgcWYnXZQGrE | none | Weakly: reviewed the hook kit for abp and decisions; overlaps cl-6.security@PrompTugal. |
| cl-6.router | session_016CrbJJ742C2CdXXkrRs1Zq | trig_01B8MTWwjZ1vgN9hW1mCN1tA | Unclear: cross-account routing; wakes four times a day; PrompTugal need not shown in what was read. |
| cl-6.dev@PrompTugal | session_016CrbJKEPqF3pNfbncgHqvy | trig_01PrmumHe2QqRkn2P6fridbx | Yes: gate, build and release of the website. |
| cl-6.data@PrompTugal | session_016CrbJJKUtCUXi5dhrb3Ahs | trig_011suoS9idWhUVuJnSyymFKb | Yes: first in the pipeline; data.promptugal.news feeds the section sites. |
| cl-6.librarian@dinis | session_016CrbJL9iaXQ1KjPkESLpRK | none | Not shown: tagged library and sovereignwebsite; blocked asking for push access or for 76eddf0 to be pushed. |

## 3. OTHER sessions: what to capture before archive

"Unpushed" is get_session's unpushed_work flag; "not reported" means the session predates the flag. Repository is session_context.sources.

| Session | Title | Wake to remove | needs_action | Unpushed | Repository | Capture note |
|---|---|---|---|---|---|---|
| session_016CrbJMEoSe4amZo797Zpta | cl-6.conductor@SovereignWebsite.dinis | trig_014R2LQTMRT45UGo1dkSk6sm | none (failed, weekly limit) | false | SovereignWebsite/Site__Agent__Conductor | Past 50% context; check its area's now.md is current, then archive. |
| session_016CrbJL9nXnBiLGoiXLGM2N | cl-6.onboarding@SovereignWebsite.dinis | trig_01BYRStUME6WitF5hXdQqvyt | none (failed, weekly limit) | false | SovereignWebsite/Site__Agent__Onboarding | CMS prototype review with b.security and b.onboarding is open; note state in restart.md. |
| session_016CrbJN8TyFQTFEyKbVKSXf | cl-6.design@dinis | trig_01416P7Eex8aKofuF3omm4iq | none (failed, weekly limit) | false | SovereignWebsite/Site__Agent__Design | Design proposals await b.design sign-off; record which are open. |
| session_016CrbJJe27HT4pDaUAkSFEi | cl-6.studio@SovereignWebsite.dinis | trig_01MxnBQhFUvNxeKkKSFXy8oL | none (failed, weekly limit) | false | SovereignWebsite/Site__Agent__Studio | Has a "Sovereign Story Deck" artifact; ran on Opus at about 75 USD; hand finished videos to whoever keeps social. |
| session_016CrbJLxxCM4FYbD8NdRvQV | cl-6.observability-sw@SovereignWebsite.dinis | trig_01Y5n5pmhDb1HmaBYHoeb5gC | answer plan.md section 5, then name the first pilot site | false | SovereignWebsite/Site__Agent__Observability | Pilot pieces pushed as 8dea414; open question goes to observability.b and Dinis. |
| session_016CrbJMyN2aLFYQ5HJR3HqP | cl-6.social@dinis | trig_01Uu1G7KTUa9mkV6hF1m7SYR | ElevenLabs Music licence for "Signed", then caption approval | not reported | SovereignWebsite/Site__Agent__Social and PrompTugal/promptugal__agent__social | Also has a PrompTugal source: decide whether PrompTugal keeps a social agent before archiving. |
| session_016CrbJKYfRDvxNCKWagJ9Sc | cl-6.accountant@dinis | none | none | false | SovereignWebsite/Site__Agent__Accountant | "Figures held"; check where the figures live (its predecessor asked for a non-public home). |
| session_016CrbJJBxxMtZtCXzFBB9Nf | cl-6.website@sgit.dinis | none | none | false | SGit-AI/SGit-AI__Website | Site map and report not yet done. |
| session_016CrbJL9HXMutDbCSwhPb6o | cl-6.conductor@SGSend.dinis | none | none | false | the-cyber-boardroom/SGraph-AI__App__Send (branch claude/sg-api-vault-map-016CrbJL9HXM) | Doc artifact "Vault behaviour policies: zones, grants and PKI"; keep its link. |
| session_016CrbJMcK18EPwejc2vhzB5 | cl-6.conductor@CBR.dinis | none | none | false | Site__Agent__Conductor, site__startups__the-cyber-boardroom | Waiting on cl-6.router to deliver a notice to startups.b. |
| session_016CrbJJApzXjpoWrGMpA4u9 | cl-6.conductor@sgit.dinis | none | none | false | SovereignWebsite/Site__Agent__Conductor | Fix on dev as 810cd75; server conditional write and batching decisions left to Dinis. |
| session_016CrbJKwZL7zgYhVwDosQsT | cl-6.strategy@dinis | none | none | false | SovereignWebsite/Site__Agent__Strategy | Nothing pending beyond push access confirmed. |
| session_016CrbJMrS4XKpxUPGCj2Yhf | cl-6.helm@dinis | none | go-ahead on its plan | false | SovereignWebsite/Site__Agent__Helm | Plan never approved; record it or drop it. |
| session_017CXhuyj9ChMBdZPAnKHWjR | @newsroom.accountant | trig_016WqCGyyrFtnuWkrTLWmgaP | reconnect GitHub for the repository | **true** (6 local dev commits, push 403) | SGit-AI/SGit-AI__Website__Newsroom | Six ledger commits exist only in its container; push or export them before archive. |
| session_01PdQjXrx1MREe3ozThw3YhX | ruv.sgit.ai | none | none | not reported | SGit-AI/SGit-AI__Website__Ruv | Summary says keys were delivered in an attached file and vault CI needs three repository secrets; confirm the owner has them. |
| session_01Pi4ycRPnDCg1ef8Yq7Jggj | newsroom.sgit.ai, write article | none | none | not reported | SGit-AI/SGit-AI__Website__Newsroom | Branch level with dev, clean. |
| session_01LciV6TkbKRgdxynAwMSM2f | @newsroom.ux | none | none | not reported | Newsroom and Newsroom__API | Released v0.12.110; "Design Lab Review" artifact. |
| session_01JhLQ6MiJuTv6FGLNT8TQ5P | api.newsroom.sgit.ai | none | none | not reported | Newsroom and Newsroom__API | Article and figures built, tests passed. |
| session_01Nb1u3Nndh7jfgY77debUL5 | @newsroom.vault | none | none | not reported | SGit-AI/SGit-AI__Website__Newsroom | Summary says a viewer private key sat in its scratchpad and test_wire was red on dev; confirm the key was saved before archive. |
| session_012upJe5DoHF9CNdwjQPdXqX | newsroom.sgit.ai, industry wire | none | none | not reported | SGit-AI/SGit-AI__Website__Newsroom | Parent of the newsroom accountant; nothing pending. |
| session_019h8FuSstSk1ANp93DrBbnz | sgit-ai cli, security review | none | provide an Anthropic key for the AI gate, then push to dev | not reported | SGit-AI/SGit-AI__CLI, sgit-ai__website__threat-modeling | Bug fixes on branch claude/youthful-feynman-bpunv5 not on dev. |
| session_01N1Caum5CvfVAJadKNFjGms | sgit.ai, fable, website refactor | none | none | not reported | SGit-AI/SGit-AI__Website | Seven decisions and a changelog open with the owner. |
| session_01A4h7R72BhZLGUsDJHhXdKj | abp.sgit.ai website (RiskMandate) | none | none | not reported | SGit-AI/SGit-AI__Website__ABP | 11 proposed graph edges on a claude/ branch. |
| session_01XTTKgGhMgDqdsP5VsVb4Ja | Store.sgit.ai website setup | none | none | not reported | SGit-AI/SGit-AI__Website__Store | Done. |
| session_01V6mCnsi8s9bhKR9fEXf5mj | Chrome extensions website setup | none | none | not reported | SGit-AI/SGit-AI__Website__Chrome-Extensions | Live, v0.1.0. |
| session_01KASUMZJTDuhWE94WbCTb2i | teams.sgit.ai | none | none | not reported | SGit-AI/SGit-AI__Website__Teams | Live. |
| session_01KkdKQ6SqC2QotHr3yTqGHj | threat-modeling.sgit.ai | none | feedback for next round | not reported | SGit-AI/SGit-AI__Website__Threat-Modeling | Nothing beyond feedback. |
| session_01TZTnHEguHSsBSZz1uZV3sc | twins.sgit.ai website setup | none | none | not reported | SGit-AI/SGit-AI__Website__Twins | On dev. |
| session_01TNJH9WHZNW8W93xKbhSSaR | nfrs.sgit.ai website setup | none | none | not reported | SGit-AI/SGit-AI__Website__NFRs | Live; three judgement calls flagged. |
| session_018SHXq9ZACYQoBwAcPCx79r | skills.sgit.ai | none | none | not reported | SGit-AI/SGit-AI__Website__Skills | v0.1.0 shipped. |
| session_01K7RDMzjU1Hn1tKGi3Nq9J3 | llms.sgit.ai | none | none | not reported | SGit-AI/SGit-AI__Website__LLMs | Phase 4 not shipped. |
| session_01Gz6w93DWdQBZ2zFaUnBjr9 | coding.sgit.ai | none | set Pages source to GitHub Actions | not reported | SGit-AI/SGit-AI__Website__Coding | Deploy failing on Pages setting. |
| session_0147nZcWQ2voSuNLDXLSJm5o | sg-compute.sgit.ai | none | none | not reported | SGit-AI/SGit-AI__Website__SG-Compute | Five open comms items. |
| session_01XDmacMr4K4EE4LBfvwBHei | open-source.sgit.ai | none | licence choice and OWASP account | not reported | SGit-AI/SGit-AI__Website__Open-Source | Two owner decisions open. |
| session_01VQyoZbkvqg93Y34GC3hQTb | standards.sgit.ai | none | none | not reported | SGit-AI/SGit-AI__Website__Standards | v0.1.4 on dev. |
| session_01GS1zAtN15b34h7WuGGFzhz | Infographic catalogue site | none | push infographic.png | not reported | SGit-AI/SGit-AI__Website__Infographics | Waiting on an image upload. |
| session_01WNChZghsVyvRfSLLzPPGXG | Vault concepts and usage review | none | none | not reported | SGit-AI/SGit-AI__Website__Graphs | Review only. |
| session_01P5WpSxLQU9mmySfVGzWP1P | newsroom.sgit.ai | none | none | not reported | SGit-AI/SGit-AI__Website__Newsroom | Three gate-missed defects flagged. |
| session_01XjdvUY91qaoukSGmhUoapq | sgit.ai, add vaults | none | none | not reported | SGit-AI/SGit-AI__Website | Vault created with scripts. |
| session_01W3trUgrmHp4cJxn7Eq5GZ2 | SG/API, Billing, @Architect | none | none | not reported | the-cyber-boardroom/SGraph-AI__App__Send | Billing research on a claude/ branch. |
| session_0185YtrnuFBpNBCmRAJBDuit | SG/Image-Builder, @Developer | none | none (asks which first) | not reported | SG-Compute/SG-Compute__Image-Builder | Open choice of next milestone. |
| session_01Sjad6xAk6QaudcACjRBQb4 | SG/Send, @Developer, v0.4 | none | continue or stop | not reported | the-cyber-boardroom/SGraph-AI__App__Send | Work on claude/review-secret-share-ui branch. |
| session_01TniR9qwpf1ipKPsySeppkF | SG/CLI, @Developer, Haiku | none | "want me to fix that?" | not reported | SGit-AI/SGit-AI__CLI | Discussion branch only. |
| session_01FFgQZfP8uWSibvnVpM5ow3 | SG/Website, @Dev Agent | none | none (asks to continue to phase 3) | not reported | sgraph-ai/SGraph-AI__Website | Two of three shells converted on a claude/ branch. |

The four OTHER scheduled tasks with no session of their own (trig_01HpWP4wn9pvaWDi2XC5AnQo Dinis Cruz Wire, trig_01EMyAt2FWwi2mCmzVPnrzm8 OWASP Wire, trig_011zoPuraUqDP1iQczeDj4rX Industry Wire, trig_01H41yFnc3ZmuahVDLaPkCYr newsroom morning run) write to sgit vaults and SGit-AI/SGit-AI__Website__Newsroom; their state lives in the vaults, so nothing needs capturing from a session, but their prompts hold vault keys.
