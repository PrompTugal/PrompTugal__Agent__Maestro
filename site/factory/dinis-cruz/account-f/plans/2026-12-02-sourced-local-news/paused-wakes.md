# Scheduled tasks paused, 2 Dec 2026 (about 03:05 UTC)

At Dinis Cruz's word in the maestro's session: "stop every other session that's doing any work, because we need to restart them all using this mode". Only `enabled` was changed; no prompt, cron, schedule or session was touched. Nothing was deleted, interrupted, archived or messaged.

Enabled before: 44. Paused: 36. Kept: 8. Failed: 0.

## Kept (still enabled)

| trigger id | name | cron or run_once_at | persistent_session_id | action |
|---|---|---|---|---|
| trig_01PTcZvKpGJXtm41fDpRYyTq | cl-6.maestro: watch the PrompTugal waves | 36 */2 * * * | session_016CrbJMLp6D3PQ3WZ2wNftL | kept (maestro) |
| trig_017xB1pS46WyBmQ2xBbyBoAU | Maestro: end of the 2-hour wake window | run_once_at 2026-12-03T07:05:00Z | session_016CrbJMLp6D3PQ3WZ2wNftL | kept (maestro; name lacks cl-6/PrompTugal) |
| trig_01MzAd3PsDG8FtCVSxpCyCHT | cl-6.abp@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 37 10 * * * | session_016CrbJLnbr219cU3eVRGxBW | kept (cl-6.abp) |
| trig_01BUpw79RhptKc9Y4AXotyZj | cl-6.security@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 47 9,20 * * * | session_016CrbJKgXxEmneR8fKwoPhS | kept (cl-6.security) |
| trig_01ECUikCbUxbsMXX7cjXDczq | cl-6.homepage@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 17 9,17 * * * | session_016CrbJMXdDTctjEP1uK8BNj | kept (cl-6.homepage) |
| trig_01HVPzHtZy7XccrPXwaFr9LF | London: morning data read | run_once_at 2026-12-02T06:30:00Z | session_016CrbJMiN8eUtML9vvvGCVt | kept (cl-6.conductor; name lacks cl-6/PrompTugal) |
| trig_011suoS9idWhUVuJnSyymFKb | cl-6.data@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 3 7,18 * * * | session_016CrbJJKUtCUXi5dhrb3Ahs | kept (old cl-6.data, London read) |
| trig_01VButwpkuVipNvSMv9BSWex | cl-6.observability@dinis wake | 23 11 * * * | session_016CrbJMgtqM8V2iwvg4M8BZ | kept (status only) |

No enabled task was bound to cl-6.editor (session_016CrbJMggC4y2hshcvCKav4).

## Paused (enabled set to false)

| trigger id | name | cron or run_once_at | persistent_session_id | action |
|---|---|---|---|---|
| trig_011QWNCb9UJePt6ch2B3m3ZU | cl-6.lvt@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 19 8,19 * * * | session_016CrbJNN24HrY1YZsjNUqUf | paused |
| trig_01HVGDVFPTkioZA8omehwzaR | cl-6.algarve@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 9 8,19 * * * | session_016CrbJLkrvrPeXkpLXEteXb | paused |
| trig_01VTaakNA2yfbvYDL1D99gTv | cl-6.synthetic@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 13 9 * * * | session_016CrbJNHyDRTXXSTY3HSNZ4 | paused |
| trig_01GgAmnVEMcxEFFJMRDEgCRk | cl-6.ontologist@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 33 8 * * * | session_016CrbJMXuLsMb1JSmCNukZg | paused |
| trig_01TXJUPxHdcHWw1yBcGNQSxD | cl-6.checker@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 13 8,19 * * * | session_016CrbJLsPahH5toDcB2n9Q5 | paused |
| trig_01E7vLmUeBJyAXDBiPYM6B1M | cl-6.observability@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 53 10 * * * | session_016CrbJLiX2ghArnoFcxXyc1 | paused |
| trig_012B6XT7Vkkpmqk9rrr9PPcQ | cl-6.correspondent@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 57 8,19 * * * | session_016CrbJNZdJWYa56WquGDySr | paused |
| trig_012GUdc2NWmrvxwzL8BH5EdE | cl-6.backup@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 3 21 * * * | session_016CrbJNUYx6YHF2yed4teVT | paused |
| trig_016ctshagcKYGvPp4eEbDMiV | cl-6.journalist@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 57 7,18 * * * | session_016CrbJLKhavAwkyS5igaMpF | paused |
| trig_01YMCjEivXcsPYrnQF51YPZC | cl-6.place.lisboa@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 49 7,18 * * * | session_016CrbJKoZ7vUiankknn223D | paused |
| trig_01NErNHpfbGgFSYPQUXYDTes | cl-6.place.faro@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 45 7,18 * * * | session_016CrbJL47y97pABEuT8LvN8 | paused |
| trig_018USHWY7C8NyN4aeqqjC8tm | cl-6.place.loule@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 41 7,18 * * * | session_016CrbJJWHXbX15VWQrNLGtu | paused |
| trig_01FNWjGgdweqSK7KSWwTquuu | cl-6.higgsfield@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 7 10 * * * | session_016CrbJJfRgyAeteFYZzUnwC | paused |
| trig_014pK49vn6kabE173BsW7qmg | cl-6.video@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 47 9,17 * * * | session_016CrbJJoEF5W5sDcpX4tMWj | paused |
| trig_01QDQyGEyf5JJBFgYWNWJw73 | cl-6.social@PrompTugal.dinis wake | 47 8 * * 1,3,4,5 | session_016CrbJKedr1BCfqRXVjqNjh | paused |
| trig_01JkWz1fjbLfzWDfNwoh3CxH | cl-6.devops@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 7 8 * * * | session_016CrbJK7qgEKhvrRXNs9wCo | paused |
| trig_01D5MtHfannrGaaAtzxdNxDo | cl-6.data.london@PrompTugal.dinis wake | 23 6,17 * * * | session_016CrbJMrN6VztFm2YVXmp3b | paused |
| trig_01VWwNuhgsJs23ehwqaaq1HT | cl-6.place.london@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 25 7,18 * * * | session_016CrbJKifSCoGBhUJDMMjpN | paused |
| trig_015ypwpPefevdtENVZEDCnzy | cl-6.sherpa@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 27 9 * * * | session_016CrbJMWWVdEEuaqxoSn7QC | paused |
| trig_012auZgn85HEyMaAPePWFMQh | cl-6.civic@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 27 7,18 * * * | session_016CrbJMSWe1qtqBQrSeeHQf | paused |
| trig_01EV8f5CcTmfE42EAZsYDmM4 | cl-6.programme@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 43 7 * * * | session_016CrbJLwnkTq2kxfioHp6py | paused |
| trig_0196r9ot5LnA6ZA8ypiiZdiR | cl-6.investors@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 33 9 * * * | session_016CrbJJDSkkAQSxQ7VDxwzv | paused |
| trig_01Cmw7hF4jyh5s6FZ7AN7Qwe | cl-6.reviewer@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 3 8,19 * * * | session_016CrbJMGozMvJhLHPUTvy9j | paused |
| trig_01LpNeHrddaRcvCRFx2nqC5N | cl-6.researcher@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 33 7,18 * * * | session_016CrbJMo1RxSSek8dG1KAgr | paused |
| trig_01Fe63aCQnUdHrbXLFXPUzPR | cl-6.historian@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 23 20 * * * | session_016CrbJLLxVYAM8QwqHBV7aM | paused |
| trig_01U7fFURKna58sdsLpLWfFz1 | cl-6.translator@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 3 20 * * * | session_016CrbJHy25niw9qrWwrVc9S | paused |
| trig_01JDRVAhQjG7FvLbaetH38UH | cl-6.rights@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 53 8 * * * | session_016CrbJJ4rKxNqiEKKhAaWAT | paused |
| trig_01QizYvq9Nbm5cBVLpnwJfV4 | cl-6.analyst@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 53 7 * * * | session_016CrbJKUGGAH6r8MhbuAxyV | paused |
| trig_0119oATabct3wgv5SmUxp7Xq | cl-6.curator@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 47 7,18 * * * | session_016CrbJLsMrLvFQSaXufU7Xs | paused |
| trig_01DU5xzAo9hTm28eYEyt7Jj2 | cl-6.telemetry@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 13 21 * * * | session_016CrbJKQ8xgNBKsWaaetm7x | paused |
| trig_01Kd394FywmXcuXD5yMTgzMi | cl-6.weather@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 17 7,18 * * * | session_016CrbJMaWr7p8W8MaDmhsYG | paused |
| trig_01TpCMKY9LH8BmcovKAjixSp | cl-6.designer@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 23 8 * * * | session_016CrbJKnk1brEbFLeWGxmxT | paused |
| trig_01HfKscFoa5SG6YQjcfg92mV | cl-6.customers@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 43 8 * * * | session_016CrbJKeq1CbrSckUAYEf2f | paused |
| trig_0132oarAUsN5cwmgTAbj3GGk | cl-6.places@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 23 7 * * * | session_016CrbJJcoCJnQM6GGY1xC5K | paused |
| trig_01XzFezTDTtLxgbfxCZyxppf | cl-6.startups@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 13 7 * * * | session_016CrbJHzEkmE5jEdT2WpVzC | paused |
| trig_01PrmumHe2QqRkn2P6fridbx | cl-6.dev@PrompTugal.dinis wake | CRON_TZ=Europe/Lisbon 37 7,18 * * * | session_016CrbJKEPqF3pNfbncgHqvy | paused |

After the table: at about 03:06 UTC the maestro turned trig_01D5MtHfannrGaaAtzxdNxDo (cl-6.data.london) and trig_01VWwNuhgsJs23ehwqaaq1HT (cl-6.place.london) back on, for Dinis's London meetings today. Turning cl-6.rights' wake (trig_01JDRVAhQjG7FvLbaetH38UH) back on was refused by the maestro session's permission check: it stays paused until Dinis says or the next maestro asks again.
