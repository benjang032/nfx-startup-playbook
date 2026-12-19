---
title: Growth Metrics and Instrumentation
series: workshops
episode: 1
speakers: [James Currier]
video: https://youtu.be/2J7diwVjB8I
length: "1:01:54"
code: W1
published: 2026-12-15
recorded: 2016 (estimate)
topics: [metrics, retention, virality, product-market-fit, fundraising, speed]
---

# Growth Metrics and Instrumentation

**Takeaway:** You learn only as fast as you get data you trust. Put a few numbers in front of the whole team every day, know your answer to the seven metrics investors ask for, and treat retention as the default one.

## Contents

- Lessons
  - 1. Report progress as a number, not a feeling
  - 2. Without data you believe, you have learned nothing
  - 3. Use gut to choose the tests and metrics to judge them
  - 4. Budget serious engineering time for data
  - 5. Keep user events apart from the production database
  - 6. Do not force one analytics tool on everyone
  - 7. Give the team a daily email first, then other views
  - 8. Track what would change your direction, and show it
  - 9. Have an instant answer to the seven standard questions
  - 10. Aim for 6 to 7% growth a week
  - 11. Define retention around whoever should come back often
  - 12. Assume "conversion" means paying
  - 13. Report CAC by channel, with free traffic kept apart
  - 14. Earn CAC back in under six months
  - 15. Count LTV as money you keep
  - 16. Get monthly churn to 2 to 5% before calling it a SaaS business
  - 17. Use virality to cut CAC, not as a miracle
  - 18. Split K factor by source, so you hold the levers
  - 19. Ship many changes a day and look for huge gains
  - 20. Start with what you can measure today
  - 21. Find one to three channels and become expert in them
  - 22. Say what each funnel percentage is a share of
  - 23. Pick the A/B winner against the business goal
  - 24. Pitch results, not your testing system
  - 25. Use one headline metric, and about three in all
  - 26. Bolder tests need smaller samples
  - 27. If you wonder whether you have product-market fit, you do not
  - 28. Act hard and fast, and stop trying to look clever
  - 29. Push up to your ethical line, not past it
- Frameworks and checklists
- Do this
- Read with care

## Lessons

### 1. Report progress as a number, not a feeling
[0:41](https://youtu.be/2J7diwVjB8I?t=41) He taught a founder who kept saying things were better to go to the board and give a figure with a period, such as 17.8% growth in four days.

### 2. Without data you believe, you have learned nothing
[1:22](https://youtu.be/2J7diwVjB8I?t=82) An experiment with no data, or data someone doubts, teaches nothing. Fix accuracy first. [53:12](https://youtu.be/2J7diwVjB8I?t=3192) If people still ask whether a server outage spoiled the numbers, you are not there.

### 3. Use gut to choose the tests and metrics to judge them
[2:02](https://youtu.be/2J7diwVjB8I?t=122) List about 50 ideas, pick the best five on instinct, try them, then decide with the numbers.

### 4. Budget serious engineering time for data
[2:02](https://youtu.be/2J7diwVjB8I?t=122) His rough guess is 20 to 40% of the team's time goes on getting data, [2:43](https://youtu.be/2J7diwVjB8I?t=163) and all of it for some teammates. [53:12](https://youtu.be/2J7diwVjB8I?t=3192) Each reporting project needs upkeep after it ships, [53:53](https://youtu.be/2J7diwVjB8I?t=3233) so the effort stacks as the system grows.

### 5. Keep user events apart from the production database
[3:24](https://youtu.be/2J7diwVjB8I?t=204) Once the product is live, add a user events record beside production. [4:05](https://youtu.be/2J7diwVjB8I?t=245) Point reports and daily emails at that, so nobody breaks the live database. [2:43](https://youtu.be/2J7diwVjB8I?t=163) Either capture everything, since storage is cheap, or guess a list and revise it. Either works. [5:27](https://youtu.be/2J7diwVjB8I?t=327) Expect to guess wrong on around 20% and wait two weeks for the missing data.

### 6. Do not force one analytics tool on everyone
[4:05](https://youtu.be/2J7diwVjB8I?t=245) NFX tried a standard list and dropped it, because people are attached to their tools and [4:46](https://youtu.be/2J7diwVjB8I?t=286) new ones appear every six months. They keep a shared sheet of what each team uses and how well it works instead. [49:05](https://youtu.be/2J7diwVjB8I?t=2945) Off-the-shelf tools rarely fit together, so expect to write custom glue code, and more of it as you grow.

### 7. Give the team a daily email first, then other views
[6:09](https://youtu.be/2J7diwVjB8I?t=369) How you look at data changes what you decide. He uses four views:
- [6:09](https://youtu.be/2J7diwVjB8I?t=369) A live web report, for the people who love data.
- [6:49](https://youtu.be/2J7diwVjB8I?t=409) Open-ended queries. [8:10](https://youtu.be/2J7diwVjB8I?t=490) Find one person who enjoys digging and will arrive on Monday with a surprise.
- [6:49](https://youtu.be/2J7diwVjB8I?t=409) A daily email on what happened yesterday. [8:10](https://youtu.be/2J7diwVjB8I?t=490) It teaches everyone to talk in numbers.
- [7:29](https://youtu.be/2J7diwVjB8I?t=449) A big office screen, which also impresses visitors, recruits, investors and press. [8:51](https://youtu.be/2J7diwVjB8I?t=531) One by the entrance is enough.

### 8. Track what would change your direction, and show it
[9:31](https://youtu.be/2J7diwVjB8I?t=571) Ask which numbers, if they came out large, would send the business somewhere else. Track those. His rule: "the only metrics that move you are the ones you see." [10:12](https://youtu.be/2J7diwVjB8I?t=612) People forget to display data in a way that prompts action.

### 9. Have an instant answer to the seven standard questions
[10:53](https://youtu.be/2J7diwVjB8I?t=653) Growth rate, retention, conversion, CAC, LTV, churn and K factor. [12:54](https://youtu.be/2J7diwVjB8I?t=774) Choose definitions in advance, because a pause reads as bad news even if the number is good. [11:33](https://youtu.be/2J7diwVjB8I?t=693) Go straight at retention in an investor meeting. At Tickle, which had almost none, the team dodged the question and the meeting was effectively over. [23:10](https://youtu.be/2J7diwVjB8I?t=1390) You are not building for investors, he says, but their questions are worth learning because they have watched many companies fail and succeed.

### 10. Aim for 6 to 7% growth a week
[13:35](https://youtu.be/2J7diwVjB8I?t=815) That is roughly 30% a month, for users or for revenue if you have it. [14:16](https://youtu.be/2J7diwVjB8I?t=856) He calls it the bare minimum, and says many companies from his program grow 30 to 40% a month. [11:33](https://youtu.be/2J7diwVjB8I?t=693) People usually ask about top-line users, [12:13](https://youtu.be/2J7diwVjB8I?t=733) but retained users matter most to your business.

### 11. Define retention around whoever should come back often
[14:16](https://youtu.be/2J7diwVjB8I?t=856) Pick a period that fits the product, such as still active on day 31, or still paying after four weeks. [14:58](https://youtu.be/2J7diwVjB8I?t=898) A home buyer returns every seven years, so a property platform should report its agents instead: for example, 80% still using it 30 days later. [12:54](https://youtu.be/2J7diwVjB8I?t=774) An enterprise seller can use repeat purchase: 36% bought again within 36 months. [15:40](https://youtu.be/2J7diwVjB8I?t=940) Read it from cohort triangle charts. He wants founders to treat that as their job.

### 12. Assume "conversion" means paying
[16:21](https://youtu.be/2J7diwVjB8I?t=981) People use the word loosely, but the person asking usually wants to know how many buy. [17:43](https://youtu.be/2J7diwVjB8I?t=1063) In his game 2.7% paid, each worth about $60 on average (he gives no period), and 0.03% of people made up 60% of revenue. He says that pattern is common in games.

### 13. Report CAC by channel, with free traffic kept apart
[19:06](https://youtu.be/2J7diwVjB8I?t=1146) If you pay $10 per customer on Facebook and a third of traffic is free, do not quote a blended $6.50. Show how much is free, how much is paid, and what the paid part costs. [19:47](https://youtu.be/2J7diwVjB8I?t=1187) $5,000 of ads that bring 100 paying customers is a $50 CAC. [18:25](https://youtu.be/2J7diwVjB8I?t=1105) Be open about it in a pitch. Elsewhere, share it only with someone who will trade something useful.

### 14. Earn CAC back in under six months
[20:28](https://youtu.be/2J7diwVjB8I?t=1228) Investors accepted 12 months about three years earlier, then moved to six. Some companies in the previous class did it in 32, 18 or even 8 days. [21:08](https://youtu.be/2J7diwVjB8I?t=1268) One strong company could not raise with an 11-month payback. At four months its valuation doubled and the money came in. [20:28](https://youtu.be/2J7diwVjB8I?t=1228) The other rule: CAC no more than a third of lifetime value.

### 15. Count LTV as money you keep
[21:49](https://youtu.be/2J7diwVjB8I?t=1309) A $1,400 RV rental is GMV. At a 10% take you earn $140, and LTV counts only that. [22:29](https://youtu.be/2J7diwVjB8I?t=1349) $30 a month in profit over 20 months is a $600 LTV, which can pay salaries, rent and marketing.

### 16. Get monthly churn to 2 to 5% before calling it a SaaS business
[23:50](https://youtu.be/2J7diwVjB8I?t=1430) Churn is the share of payers who stop each period. [24:32](https://youtu.be/2J7diwVjB8I?t=1472) At 2% a month you can spend hard on marketing. The best SaaS companies run at 1.5 to 3%.

### 17. Use virality to cut CAC, not as a miracle
[26:35](https://youtu.be/2J7diwVjB8I?t=1595) With a K factor of 0.5, ten people bought at $3 become 15, so each costs $2. [27:15](https://youtu.be/2J7diwVjB8I?t=1635) Above 1.0 growth explodes, but that is now very rare. 0.4 to 0.5, perhaps 0.6, is typical from built-in invites. [27:56](https://youtu.be/2J7diwVjB8I?t=1676) Even 0.4 can support fast growth with no marketing spend when free channels add to it. [25:54](https://youtu.be/2J7diwVjB8I?t=1554) Measure over 24 to 48 hours, three days at most, though [26:35](https://youtu.be/2J7diwVjB8I?t=1595) later returners can be included. [28:37](https://youtu.be/2J7diwVjB8I?t=1717) His untested idea for market networks: send invites through a tool customers already use, such as QuickBooks, where one user might be worth $14,000 rather than Tickle's 14 cents.

### 18. Split K factor by source, so you hold the levers
[29:58](https://youtu.be/2J7diwVjB8I?t=1798) Do not call everyone you did not pay for viral. [30:39](https://youtu.be/2J7diwVjB8I?t=1839) Track each flow: say 0.12 from direct invites, 0.24 from social posts, and a separate unknown group. [31:21](https://youtu.be/2J7diwVjB8I?t=1881) Then a tweak shows up in its own number. [32:02](https://youtu.be/2J7diwVjB8I?t=1922) If you ship a word-of-mouth feature and the unknown group jumps that day, [32:42](https://youtu.be/2J7diwVjB8I?t=1962) you can credit the feature, or a press story.

### 19. Ship many changes a day and look for huge gains
[33:24](https://youtu.be/2J7diwVjB8I?t=2004) Do not slow to one change a day for clean attribution. Early on you want a 10,000% improvement. A 40% gain is not worth caring about, and even 400% is the low end. [34:46](https://youtu.be/2J7diwVjB8I?t=2086) With little traffic, do not wait for a clean split. Waiting costs $4,000 a day in salaries; buying enough traffic for a test costs about $200.

### 20. Start with what you can measure today
[34:46](https://youtu.be/2J7diwVjB8I?t=2086) If you can measure only a few things, put them in the daily email now. [35:27](https://youtu.be/2J7diwVjB8I?t=2127) Then add one at a time. Better instruments mean more experiments and faster learning.

### 21. Find one to three channels and become expert in them
[36:48](https://youtu.be/2J7diwVjB8I?t=2208) Break down where users come from. [37:28](https://youtu.be/2J7diwVjB8I?t=2248) Most companies end up with one main channel. List the options, rule some out by logic, test the rest, and jump on a strong signal. [38:10](https://youtu.be/2J7diwVjB8I?t=2290) Platforms keep changing, so follow the small details of yours.

### 22. Say what each funnel percentage is a share of
[38:10](https://youtu.be/2J7diwVjB8I?t=2290) Funnel talk causes team fights. [38:52](https://youtu.be/2J7diwVjB8I?t=2332) Step-to-step conversion [39:32](https://youtu.be/2J7diwVjB8I?t=2372) and share of all visitors are different numbers from the same data. [40:12](https://youtu.be/2J7diwVjB8I?t=2412) He mixed them up on stage, and said an investor meeting would punish that. Draw it on a board.

### 23. Pick the A/B winner against the business goal
[41:35](https://youtu.be/2J7diwVjB8I?t=2495) People who click one version may behave differently later. [42:17](https://youtu.be/2J7diwVjB8I?t=2537) The version that came third on clicks can win on upgrades because of the mindset it creates. An ad can also win clicks from people who wanted something you do not offer. [42:58](https://youtu.be/2J7diwVjB8I?t=2578) Choose the path that serves your goal now; investors increasingly want revenue growth. Give this to whoever enjoys complexity.

### 24. Pitch results, not your testing system
[44:19](https://youtu.be/2J7diwVjB8I?t=2659) Channel, funnel and test data are for running the company. [45:00](https://youtu.be/2J7diwVjB8I?t=2700) Investors look at the final numbers. An analyst may dig in at a B round, and unusual skill can help if it is central to winning, but [45:40](https://youtu.be/2J7diwVjB8I?t=2740) it rarely persuades anyone to invest.

### 25. Use one headline metric, and about three in all
[49:45](https://youtu.be/2J7diwVjB8I?t=2985) Have an answer to the one-metric question even if you find it silly. [50:27](https://youtu.be/2J7diwVjB8I?t=3027) If unsure, choose retention. The focus changes every few months. [51:09](https://youtu.be/2J7diwVjB8I?t=3069) Many more than three blurs focus. Look daily, weekends included, and hold a weekly review where everyone can go to the board.

### 26. Bolder tests need smaller samples
[51:49](https://youtu.be/2J7diwVjB8I?t=3109) After about 120 ad clicks, results change little. 20 to 30 is too few unless the rate is near zero or very high. About 300 people is enough for a first-user experience. [52:30](https://youtu.be/2J7diwVjB8I?t=3150) A radical change shows itself with less traffic, so it is faster and cheaper.

### 27. If you wonder whether you have product-market fit, you do not
[56:35](https://youtu.be/2J7diwVjB8I?t=3395) Keep cycling through customer, channel, language and benefit until it is obvious. [53:53](https://youtu.be/2J7diwVjB8I?t=3233) A few delighted users are encouraging, [54:33](https://youtu.be/2J7diwVjB8I?t=3273) but not proof.

### 28. Act hard and fast, and stop trying to look clever
[57:16](https://youtu.be/2J7diwVjB8I?t=3436) He calls this violence is excellence: do something, push hard, get data. [57:57](https://youtu.be/2J7diwVjB8I?t=3477) School rewards brilliance; a company rewards performance. If a plan sounds like a lot of work, find an easier one.

### 29. Push up to your ethical line, not past it
[59:22](https://youtu.be/2J7diwVjB8I?t=3562) Do nothing you would hate to see on a newspaper front page. [58:40](https://youtu.be/2J7diwVjB8I?t=3520) He says Facebook pushed extremely hard, but at the right time and with judgement. [59:22](https://youtu.be/2J7diwVjB8I?t=3562) He accepts a 1998 eToys test that took orders and then claimed the card failed, [1:00:03](https://youtu.be/2J7diwVjB8I?t=3603) because nobody was charged, but says colleagues could fairly object. [1:01:25](https://youtu.be/2J7diwVjB8I?t=3685) Friends of his were hit by the FTC, and he warns that news of an investigation hurts even if you did nothing wrong. [1:00:44](https://youtu.be/2J7diwVjB8I?t=3644) Still, he thinks most accomplished people are too gentle, and says that cost him repeatedly.

## Frameworks and checklists

**Growth rate and investor reaction** [13:35](https://youtu.be/2J7diwVjB8I?t=815)

| Monthly growth | Reaction he describes |
|---|---|
| 20% | No meeting needed |
| 30% | Will meet |
| 50% | Interested |
| 80 to 100% | Wants to meet now |

**Paying conversion** [16:21](https://youtu.be/2J7diwVjB8I?t=981) [17:02](https://youtu.be/2J7diwVjB8I?t=1022)

| Product | Share who pay |
|---|---|
| Skype | 7% |
| Ning | 4% (did not become a business) |
| Dropbox | 4% |
| His online game | 2.7% |
| Evernote | 2% |
| Typical online game | 1.5% |
| Pandora | 0.5% |

**CAC and LTV** [19:47](https://youtu.be/2J7diwVjB8I?t=1187) [22:29](https://youtu.be/2J7diwVjB8I?t=1349)

| Company | CAC | LTV |
|---|---|---|
| University of Phoenix | $4,000 | $16,000 |
| Mafia Wars | $3 | $8 |
| Vinted | $4 paid, $1.90 blended | not given |
| Tickle | not given | $0.14 |

**Churn to customer lifetime** [23:50](https://youtu.be/2J7diwVjB8I?t=1430) [24:32](https://youtu.be/2J7diwVjB8I?t=1472): 25% a month is 4 months (dating sites such as Match.com run three to four); 5% is 20 months; 2% is 50 months. His figures follow 1 divided by monthly churn.

**K factor** [25:13](https://youtu.be/2J7diwVjB8I?t=1513) [25:54](https://youtu.be/2J7diwVjB8I?t=1554): new arrivals produced, divided by people you started with. 100 land, 60 register, 20 import contacts and message 20 friends each, 400 emails go out, 100 are opened, 50 click. K is 0.5.

**Metrics tooling by stage** [45:40](https://youtu.be/2J7diwVjB8I?t=2740)

| Level | Stage | What you need |
|---|---|---|
| 1 | Very start | Basic tools and the daily email [46:21](https://youtu.be/2J7diwVjB8I?t=2781) |
| 2 | MVP live | Better tools to measure traction [46:21](https://youtu.be/2J7diwVjB8I?t=2781) |
| 3 | Growing, about to raise | Sophisticated tracking, above all retention [46:21](https://youtu.be/2J7diwVjB8I?t=2781) |
| 4 | Just before the A round | Complete, reliable dashboard and your own analysis [47:03](https://youtu.be/2J7diwVjB8I?t=2823) |
| 5 | Later | Automated and integrated [47:03](https://youtu.be/2J7diwVjB8I?t=2823) |

**Signs of product-market fit**
- Social network: high organic growth with 30 to 85% retention [54:33](https://youtu.be/2J7diwVjB8I?t=3273)
- Two-sided market: 6 to 7% weekly growth in retained users and transactions, much of it organic. Listings on both sides and a few sales are not enough [54:33](https://youtu.be/2J7diwVjB8I?t=3273)
- Market network: organic growth and transactions [55:14](https://youtu.be/2J7diwVjB8I?t=3314)
- Sean Ellis poll: ask users how disappointed they would be to lose the product. 40% or more saying very disappointed means you are close [55:14](https://youtu.be/2J7diwVjB8I?t=3314) [55:54](https://youtu.be/2J7diwVjB8I?t=3354)

**Signs the data culture works** [52:30](https://youtu.be/2J7diwVjB8I?t=3150) [53:12](https://youtu.be/2J7diwVjB8I?t=3192): reports are automatic, numbers are trusted, and junior people decide with them.

## Do this
1. Send a daily email with the few numbers you can measure now. Add one at a time.
2. Write one-line definitions and current values for the seven metrics. Practise saying them without a pause.
3. Build a cohort triangle chart for the customers who should return most often.
4. Split CAC into free and paid by channel, then work out payback in months.
5. Draw your funnel with both percentages at each step: of the previous step, and of all visitors.
6. Recheck the test against your stated goal and inspect downstream effects.
7. Run the 40% disappointment poll with current users.

## Read with care
- **Date.** The upload is from December 2026, but he speaks of 2016 as the present [46:21](https://youtu.be/2J7diwVjB8I?t=2781), and of product launches in the coming July to September [3:24](https://youtu.be/2J7diwVjB8I?t=204). Investor thresholds date from then.
- **Tools are dated.** His low-effort picks [47:44](https://youtu.be/2J7diwVjB8I?t=2864) [48:24](https://youtu.be/2J7diwVjB8I?t=2904): Kissmetrics and Google Analytics for retention and virality; Optimizely and "Cubit" (caption spelling) for A/B tests; Omniture and Alexa for SEO; starter packages from Salesforce or Oracle for CRM; HootSuite and Buffer for social; HubSpot and Customer.io for marketing automation. Several teams tried Unbounce and dropped it. Check each still exists.
- **Speaker.** This transcript only says James, who ran Tickle. Other notes in this collection identify him as James Currier.
- **Funnel slip.** His counts are 9,232 visitors, 8,233 sign-up clicks, 4,032 sign-ups and 300 upgrades [38:52](https://youtu.be/2J7diwVjB8I?t=2332). Editor's arithmetic: step rates are 89%, 49% and 7.4%; shares of all visitors are 89%, 44% and 3.2%. He swaps some of these aloud.
- **Garbled or unclear.** Tickle's IQ test figures, 1.3% and 0.9% [17:02](https://youtu.be/2J7diwVjB8I?t=1022), do not fit their stated bases. The lab where he launched about four companies a year is captioned "Google Labs" [3:24](https://youtu.be/2J7diwVjB8I?t=204), which may be a mishearing. The $30 in the LTV example is worked back from his $600 over 20 months.
- **Asserted only.** The benchmarks have no source or date. The product-market fit retention band has no time period. He says he does not know whether the 40% poll is valid [55:54](https://youtu.be/2J7diwVjB8I?t=3354). The peak K factor of 3.2 for about 45 days [27:56](https://youtu.be/2J7diwVjB8I?t=1676) [29:18](https://youtu.be/2J7diwVjB8I?t=1758) cannot mean daily growth of 3.2 times for that long (editor's view).
- **LTV.** He defines it as profit but uses net revenue in the RV example. Editor's view: use gross profit.
- **Samples.** Editor's view: these sizes catch only large effects. Four out of four buying, which he half accepts [51:09](https://youtu.be/2J7diwVjB8I?t=3069), is a hint, not proof.
- **Fake checkout.** Editor's view: lying to a buyer carries legal and trust risk. Saying the item is not available yet gives nearly the same signal.
- **Mixed message.** He says investors will ask about channels, funnels and A/B tests [36:08](https://youtu.be/2J7diwVjB8I?t=2168), then that this data rarely reaches them [44:19](https://youtu.be/2J7diwVjB8I?t=2659). Know the numbers, but do not lead with them.
- **Missing slides.** The A/B path chart and tool maps are not shown.
