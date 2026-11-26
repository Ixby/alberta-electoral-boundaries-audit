# Interrogation of the site's definitions, facts and conclusions

2026-11-26 14:30 Alberta time (UTC−6) · claude-opus-5-5 · Wuff's request: "Interrogate our definitions, facts, conclusions."

Three independent read-only passes, one lens each, over the rendered English site against the repository's own sources and code. Definitions: 25 findings. Facts: about 200 claims checked, 186 held, 14 findings. Conclusions: 17 findings. I verified the heaviest claims myself before acting (listed with sources below). Working notes: the scratchpad `interrogate/` folder of the cloud session.

## Fixed (commit e085e30d)

- **The efficiency-gap line was not "set in advance" at +2.15%.** Registered: Option D, a fixed +4.10%, the ensemble's 95th percentile on election-day ballots (`preregistration/november_2026_scoring_spec.md` line 63; `findings/pre_registration_amendment_log.md` line 218). +2.15% is the same percentile on all ballots under rule P, both chosen after results were seen. Finding 7, the methods page, appendix G and the chart caption now say the rule was set in advance and its value was not.
- **The panel's "2 of 5" depends on a post-results amendment.** Read as first written, the neighbour-drain test (S5) flags the panel's map under rule P, making 3 of 5, a match on the lines half (`findings/advance_vote_profile/scorecard_p.md` line 68). Amendment 14 set S5 aside after that was seen. Disclosed beside every 2 of 5.
- **The panel's one fairness flag** (50-50 test, 97.25th) rests mostly on comparing 91 ridings with 87: 45 of 91 is 49.45%, 43 of 87 is 49.43%, and about 9 in 100 computer-drawn maps give exactly 43 of 87. Stated.
- **Two different "five structural tests"** were treated as one: the April comparisons (spread, Calgary zone, flagged boundaries, Airdrie, city-and-town lines) and the registered June set (S1 spread by median, S2 splits, S3 city-and-town lines, S5 drain, S6 named patterns). City-and-town lines "settled nothing" in April but S3 flags the minority map (72%) and the panel's (74%) against the 76% midpoint. Both readings now stated.
- Amendments: eight, Nov 2–10; 11 to 14 after results (methods page said seven).
- *Lalande*: the Supreme Court upheld the ruling that struck the law down (appeal dismissed), not "struck it down".
- April 16 quote: verbatim, so no brackets; Hansard p. 1506.
- Elections Alberta timing: staff said 12 to 18 months is "reasonable"; the Chief Electoral Officer said "If we start at the end of the sitting and we have 91, we can deliver" (Legislative Offices committee, Nov 5; transcript archived in `evidence/legislature/`). The site had said "at least a year and a half".
- 1,345 submissions is the audit's sum of 198 and 1,147 (final report p. 14).
- Definitions: percentile counts ties as half (midrank); election-day votes are split evenly across voting areas at 986 of 1,216 stations; the EBCA's rules address the commission; the four chains all start from the 2019 map; the Calgary zone list was drawn with 2023 winners in view; the newer checks (li10, li12, li13b) are labelled as Amendment 12 placement, not rule P.
- **Airdrie 85,805 checked and kept.** The facts pass called it untraced and suggested the provincial list's 85,505. The City's own 2024 census counted 85,805, which agrees with its 2025 count (90,044, up 4,239). Still needed: an archived copy of the City's release (both copies returned 403 to the cloud session).

## Your calls

1. **The headline.** "Alberta's new 91-riding map is mostly fair." The June spec says a score built on a reconstruction "is reported as provisional and explicitly excluded from the headline; the official-shapefile re-run is the headline" (spec line 29). The test also asks whether the map repeats the minority's pattern, not whether it is fair. With S5 as first written, the lines half would match. Recommendation in the chat.
2. **The efficiency gap's original miss.** On the line registered in advance (+4.10%, election-day ballots) the minority map's +4.02% missed (p94.54). It passes only after two not-blind changes. Your rule says no election-day results on the site; this is the record of what the pre-set test said, not a result relied on. Finding 7's "This one missed, and it stays a miss" (c7_experts) and its lesson "the line was set before the answer was known, so the answer was allowed to be 'no'" (c7_gun) are now wrong either way. Recommendation in the chat.
3. **The kicker "Alberta Gerrymander:".** Both the definitions and conclusions passes say it reads as the site calling the process a gerrymander, against the site's own rule (glossary: "calls no map a gerrymander"; norms page: "I do not adopt the Opposition's conclusion").
4. **The Author's View.** "Sixty seats" (election-day; 57 on all ballots), "fewer than a hundred in a million" (retired count; 192 of 1,010,000 on the efficiency gap), "fixed in June" (amended eight times since). p8 promised that if the panel's map landed in the neutral range "this site will say so within 72 hours"; on provisional results it did. Your text; suggested numbers in the earlier `ab/authors_suggested.json`.
5. **"The kind you have to aim to draw"** (c6_show). You ruled to keep it. Both passes flag it independently; the conclusions pass adds that a declared non-partisan aim (rural weighting under the ±25% band) could produce the same outlier. Left as ruled.

## Analyses that would answer the strongest critiques (need the PC)

- **Rural weighting.** Rerun the computer-drawn maps under the minority's own urban/rural deviation profile (rural ridings −12% on average), or split its lean into a riding-size part and a line-placement part. Until then the site cannot tell partisan aim from rural weighting.
- **Reconstruction error.** Perturb the panel reconstruction within its measured error and report how often each flag flips (P4 rests on one seat; S1 3,557 against 3,382.5; S3 74.3% against 76.0%).
- **Newer checks on rule P.** li10, li12 and li13b were computed on the Amendment 12 file; rule P flips Banff-Canmore-Diamond Valley.
- **Explorer with the 91-riding map.** The tiler reads four community-name files in `C:\tmp`.

## Medium findings not yet applied (rewordings; say go and I apply them)

- Lethbridge and Banff: "population did not require it" rather than "the reasons don't match"; the Red Deer comparison skips the panel's stated reason (towns around Lethbridge too small for their own ridings); the site's own regional redraws find the commission majority's south the unusual layout.
- Recommendation 5: "31 of 41 kept"; sort the ten changes into forced and discretionary; attribute departures to the panel, not the government's April words.
- Safeguards scorecard: items depend on each other (responsiveness follows from hearings and drafts); the registered reading (Amendment 7 Part 5) differs from the one shown; no other process is scored for a base rate.
- Legal: hedge "no grounds to sue over a map's effect on parties" (*Figueroa*); the 1994 Alberta Court of Appeal judgment is unread; `mind.li5`'s trigger may already be met.
- Airdrie "cracking" framing in c1_show and happened.li1: lead with the test's "not cracking" before the outnumbered-pieces point.
- Finding 11: render its note that only the minority's reasons were tested.
- Bratt correspondence (c14_found, norms): archive it with permission or say it cannot be checked.
- Lower-severity definition items: flag/pass direction, "too close to call" (registered definition differs), S6 name, Zone A described three ways, registered vs exploratory entries, mean-median and declination direction in the glossary, "On a fair map both parties waste about the same" (benchmark is the computer-drawn median).

## What held up best (conclusions pass)

- The commission minority's map leans toward the UCP past nearly all computer-drawn maps on all four measures, under both placement rules and against 87- and 89-riding sets.
- Provisionally, the panel's map does not repeat that lean (efficiency gap p18, declination p17, no flag against same-size sets).
- The process facts come from primary sources, and the site keeps "lawful?" apart from "customary?".
