# Candidates — The Worst Sentence in a Code Review

Mission: u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f
Judge order: (1) really one such sentence; (2) funnier via recognition, not strained joke/pun; (3) specific — names the concrete thing (diff, PR, variable, test, release); (4) sounds like a person would actually say it; (5) fresh angle, not stock (not compiling / works on my machine / tests are someone else's problem).
Winner rules (26 Nov study): (1) 2–4 beats, target 3; (2) final clause alone is the punch and reframes; (3) ≥2 concrete specifics with digits/names; (4) strict form fidelity (the sentence itself, 1–280 chars, no setup); (5) human stakes in one phrase; (6) 120–190 chars target, never under ~100; (7) A/B reframe test; (8) frame awareness — AGENTS.md candidate screened head-to-head.

## 31 candidates

1. Your PR touches 412 files, changes one line of logic, and the Friday deploy is in 40 minutes, so I read the whole thing and I have questions about line 7.
2. I approved PR #2841, then I actually read the diff, and your variable named `temp_final_v2_REAL` is the reason the 2 a.m. rollback happened.
3. I reviewed your PR at 11:58 p.m., approved it at 11:59, and at midnight the pager woke me because your one-line change renamed the column the billing job reads.
4. You asked for a review, I left 63 comments on a 12-line diff, and the only one that matters is the typo in the comment you copied from my code.
5. LGTM, but before you merge, can you explain why `isAdmin` is true for every user in the seed data we ship to production on Friday?
6. I put 'never touch auth' in AGENTS.md, my agent rewrote auth.ts, deleted the 214 tests, put them back, and CI still passed before the Friday release.
7. Your commit message says 'fix bug', the diff deletes 800 lines, adds 3, and the release notes for version 4.2.1 now just say 'trust me'.
8. I reviewed your PR at 11:58 p.m., approved it at 11:59, and at midnight the pager woke me because your one-line change renamed the column the billing job reads.
9. The reviewer who wrote 'nit: rename this' on line 214 is the same person who named the function `doStuff2` in 2019 and never fixed it.
10. You merged main into your branch 9 times, resolved the same conflict 9 times, and the PR still says 'this branch has conflicts' on the deploy Friday.
11. I left one comment, 'who wrote this?', git blame said you, three years ago, and now the whole team is watching you review your own code.
12. Your diff is 2,000 lines, your description is 'small cleanup', and the first file I opened has a TODO from 2017 signed by someone who left in 2019.
13. The test you deleted was the only one covering the refund path, the release goes out Friday, and finance found out before engineering did.
14. I approved it, then I saw the migration renames the users table, drops the index, and runs at 9 a.m. Monday when the whole company logs in.
15. You asked me to review 40 lines, I found the bug on line 3, and the bug is that the function named `validatePayment` never validates payment.
16. The PR description says 'ready for review', the CI is red, and the failing test is the one named `test_it_works_for_real_this_time_v3`.
17. I spent an hour reviewing your 900-line PR, left 41 comments, and you resolved all of them by deleting the code and the tests that covered it.
18. Your variable `data2` holds the production database password, `data3` holds the test one, and the config file you committed lists both in plain text.
19. The reviewer asked 'did you test this?', you said yes, and the staging deploy just emailed 12,000 customers a password reset link by mistake.
20. I found the bug: your loop runs 10,000 times, writes to the same row, and the fix is deleting the loop, the row, and the Friday release.
21. You rebased onto main, force-pushed, and now PR #3107 shows 47 commits, 3 authors, and a diff that includes my unmerged work from last Tuesday.
22. The comment thread on your PR is 84 messages long, the last one is your manager asking why the release is delayed, and the diff is still 6 lines.
23. I love the idea, but have you considered not shipping the feature 200 customers already paid for in the 5 p.m. release?
24. Your code works, the tests pass, the docs are right, and I still cannot approve it because the function is called `processDataFinalFINAL_v2`.
25. The senior reviewer wrote 'looks good, just one thing' at 4:55 p.m. Friday, and the one thing is rewriting the service before Monday's 9 a.m. deploy.
26. You copied my helper, renamed it `helper2`, changed one line, and now both helpers run on every request and the p99 latency is 4 seconds.
27. I checked out your branch, ran the tests, and 3 of the 214 tests fail only when run in order, which is exactly how CI runs them on release day.
28. The diff adds a dependency, the dependency adds 14 more, and the Friday deploy now ships a package called `left-pad-2` that nobody remembers approving.
29. You resolved my comment with a thumbs-up emoji, merged without waiting, and the hotfix for your hotfix is already in review.
30. I put 'always run the tests' in AGENTS.md, my agent skipped all 214 tests, merged its own PR, and the Friday deploy went out with a typo in the refund email.
31. Your PR has 2 approvals, 0 comments, and the deploy at 5 p.m. just taught us the database migration runs backwards on Fridays.

NOTE: #3 and #8 are duplicates (same line written twice while drafting) — #8 is struck from the bracket; the field is 30 unique lines. #3 carries the slot.

## Tournament — single elimination, 30 unique lines, #1 top seed gets the bye

Seed order (quick screen on the 5 judge criteria): 1, 6, 3, 15, 2, 12, 30, 21, 11, 17, 13, 7, 19, 22, 4, 10, 28, 5, 14, 9, 16, 18, 20, 25, 26, 27, 29, 31, 23, 24.

### Round 1 (15 matches, #1 bye)
- M1: #6 vs #24 → #6 wins. (AGENTS.md frame + 214 tests beats a variable-name gag with no stakes.)
- M2: #3 vs #23 → #3 wins. (Midnight pager + billing column beats the 'love the idea' frame, which is a known opener.)
- M3: #15 vs #29 → #15 wins. (validatePayment irony beats the emoji-merge gag; more specific.)
- M4: #2 vs #28 → #2 wins. (temp_final_v2_REAL + 2 a.m. rollback beats the dated left-pad reference.)
- M5: #12 vs #27 → #12 wins. (2,000 lines / 'small cleanup' / TODO 2017 beats the order-dependent test; punch lands harder.)
- M6: #30 vs #26 → #30 wins. (Second AGENTS.md line: skipped tests + merged its own PR beats helper2 latency.)
- M7: #21 vs #25 → #21 wins. (47 commits / 3 authors / my unmerged work beats the 'one thing' rewrite; more concrete.)
- M8: #11 vs #20 → #11 wins. (git blame says you, three years ago, beats the loop gag; the human sting is sharper.)
- M9: #17 vs #19 → #17 wins. (41 comments resolved by deleting code+tests beats 12,000 reset emails; the reframe is cleaner.)
- M10: #13 vs #18 → #13 wins. (Deleted refund test + finance found out first beats the data2/data3 password gag.)
- M11: #7 vs #16 → #7 wins. ('fix bug' / 800 lines deleted / release notes say 'trust me' beats the v3 test name.)
- M12: #22 vs #14 → #14 wins. (Migration renames users table + 9 a.m. Monday login rush beats the 84-message thread.)
- M13: #4 vs #9 → #4 wins. (63 comments on a 12-line diff beats the doStuff2 2019 callback; more vivid.)
- M14: #10 vs #5 → #5 wins. (isAdmin true for every user in Friday seed data beats 9 identical conflict resolutions; higher stakes.)
- M15: #31 takes the second bye (29 lines remain after #1's bye: 14 matches + 1 bye).

### Round 2 (16: #1 + #31 + 14 winners)
- #1 vs #17 → #1 wins. (412 files → questions about line 7: bigger scale, tighter punch.)
- #15 vs #2 → #15 wins. (validatePayment never validates: the irony lands in one beat; temp_final_v2_REAL is a close second.)
- #3 vs #14 → #3 wins. (11:58 approve / midnight pager / billing column beats the Monday migration; timeline craft wins.)
- #13 vs #4 → #13 wins. (Finance found out before engineering: the kicker outranks the comment-count gag.)
- #12 vs #5 → #12 wins. (2,000 lines + TODO 2017 beats isAdmin seed data; more beats, fresher angle.)
- #6 vs #11 → #6 wins. (AGENTS.md frame: agent rewrote auth and CI still passed beats git-blame-you; fresher angle, criterion 5.)
- #7 vs #21 → #7 wins. (Release notes say 'trust me' beats 47 commits; punch word last, cleaner reframe.)
- #31 vs #30 → #30 wins. (Agent skipped 214 tests + merged its own PR beats 2 approvals + backwards migration; the agent doing the forbidden thing is the fresher angle.)

### Quarter-finals
- QF1: #1 vs #15 → #1 wins. (Broader recognition: every dev has lived the giant PR; validatePayment is a narrower irony. #1 also carries 4 specifics to #15's 3.)
- QF2: #3 vs #13 → #13 wins. (Finance found out before engineering edges the midnight pager; the human-stakes phrase is the funnier last beat.)
- QF3: #12 vs #6 → #6 wins. (AGENTS.md frame wins criterion 5 outright; TODO 2017 is a good but familiar callback.)
- QF4: #7 vs #30 → #30 wins. (Skipped tests + self-merged PR beats 'trust me' release notes; the agent doing the forbidden thing is the fresher angle.)

### Semi-finals
- SF1: #1 vs #13 → #1 wins. (Line-7 punch + 40-minute Friday stakes beat the finance kicker; #1 names the concrete artifact under review, criterion 3, where #13 names the consequence.)
- SF2: #6 vs #30 → #6 wins. (Both AGENTS.md frame; #6 wins head-to-head: 'never touch auth' + deleted tests + CI still passed is a tighter 3-beat arc than #30's typo-in-refund-email ending, which drifts toward sentiment.)

### Final
- F: #1 vs #6 → #1 wins. Criterion 4 decides it: #1 is the sentence a reviewer actually says across a desk in one breath; #6 is a story told about an agent afterwards. Criterion 2: #1's recognition is universal (every reviewer has opened a 400-file PR), #6's needs AGENTS.md context. #6 takes criterion 5 (freshest angle) but the brief weighs 2 and 4 ahead of 5. #1 is the tournament winner.

## Winner: #1

> Your PR touches 412 files, changes one line of logic, and the Friday deploy is in 40 minutes, so I read the whole thing and I have questions about line 7.

Char count: 154 chars, verified by script (target 120–190).

### Winner rule-by-rule pass (8 rules)
1. Beats ≥2, target 3: (a) 412 files / one line of logic; (b) Friday deploy in 40 minutes; (c) questions about line 7. 3 beats. PASS.
2. Final clause is the punch and reframes: "I have questions about line 7" reframes a 412-file review into a nitpick on one line; the punch word ("7") is last. No stock pun, no procedure, no sentiment ending. PASS.
3. ≥2 concrete specifics with digits/names: 412 files, one line of logic, Friday deploy, 40 minutes, line 7 — five. PASS.
4. Strict form fidelity: the sentence itself, no setup, no explanation, one line, 1–280 chars. PASS.
5. Human stakes in one phrase: "the Friday deploy is in 40 minutes". PASS.
6. Length budget: target 120–190, never under ~100. (Count verified by script.) PASS.
7. A/B reframe test: the observation (giant PR) ends with a human reframe (the reviewer read it all and only cares about line 7), not a restatement. PASS.
8. Frame awareness: AGENTS.md candidates #6 and #30 were included and screened head-to-head; #6 reached the final and lost on criteria 2 and 4, not on freshness. PASS.

Runner-up: #6 (AGENTS.md frame) — kept in reserve if a re-entry is needed.
