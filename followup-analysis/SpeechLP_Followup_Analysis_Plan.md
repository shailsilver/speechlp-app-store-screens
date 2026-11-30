# Follow-up Analysis Plan: Practice Amount and Accuracy in SpeechLP

**Status:** Written before any new results were examined. Version 1.0, December 2026.
**Prepared by:** Mari Gottlieb, M.A., CCC-SLP, for the SpeechLP study team.
**Builds on:** Silver et al. (2026), *Children's Articulation Practice in SpeechLP Across Two Months*, https://doi.org/10.5281/zenodo.23932485

## Why we are doing this

The first study compared month 1 with month 2 for 101 children. A reviewer asked two things. First, why so many children were left out: 559 of the 672 children with 60 days of data had no practice in month 2. Second, whether we could show something closer to ESSA Tier 3, which calls for a correlational study "with statistical controls for selection bias."

This plan answers both, using the same data. It has three parts:

- **Step 0:** describe who was left out, and check sample sizes.
- **Analysis A:** is more practice associated with bigger gains, after accounting for starting accuracy, age, sound, time, and app version? This includes many children the first study left out.
- **Analysis B:** among children who came back after day 60, do those who practiced in month 2 score higher than those who took a break?

These are observational analyses. They can show associations, not causes.

## Data and eligibility (same as the first study)

- **Source:** the same cached practice-event extract and source window as Silver et al. (2026): January 22, 2026 (inclusive) to October 8, 2026 (exclusive), America/Toronto time.
- **Card eligibility:** the same filters. Exclude internal, staff, demo, and test accounts; clinician-role accounts; screening and coverage games; records with a missing app version; version 3.x records; and cards with ambiguous or multiple target-sound settings.
- **Profiles and time:** the same definitions. A profile is a family account plus a normalized child-profile label. Day 0 is the profile's first eligible card, and days are 24-hour elapsed intervals.
- **Outcome:** a card is "accepted" if the app accepted any attempt during it, as in the first study.

## Step 0: Who was left out, and sample sizes

1. Compare the 101 included profiles with the 559 profiles that had no month-2 practice. Use month-1 data only:
   - age band (2–5, 6–8, 9–12, unknown)
   - month-1 sessions, practice days, and cards (median, IQR)
   - month-1 accepted-card accuracy (profile-weighted mean)
   - whether the child was linked to an SLP in SpeechTherapist.app
   - subscription or trial status at day 30, if available
2. Of the 559, count how many practiced again after day 60, in bands of days 60–89, 90–119, and 120+. Count how many of those practiced at least one of the same sounds they practiced in month 1.
3. Report the number of profiles and profile-sound pairs that qualify for Analyses A and B, overall and by age band.

## Analysis A: Practice amount and change in accuracy (primary)

**Who is included:** all eligible profiles, not only those that practiced in month 2. The analysis uses each profile's first 60 days (day 0 up to day 60). It does not require 60 days of observation, only that the cards fall inside the source window.

**Unit:** a profile and one target sound (a "pair").

**Blocks for each pair:**

- **Starting block:** the first 5 eligible cards on that sound.
- **Later block:** the last 5 eligible cards on that sound before day 60.
- **Qualifying rule:** a pair needs at least 10 cards on the sound. The later block must not overlap the starting block, and its first card must come from a later session than the starting block's last card.

**Practice amount (the main predictor):** the number of eligible cards on that sound between the end of the starting block and the start of the later block. Use log(1 + cards).

**Outcome:** whether each card in the later block was accepted.

**Controls:**

- starting-block accuracy on that sound
- age band
- target sound
- days between the two blocks, to separate time and maturation from practice
- app version group of the later block (major scoring versions; see below)
- platform (iOS or web), if recorded

**Model:** mixed-effects logistic regression at the card level.

`accepted ~ log1p(cards_between) + start_accuracy + age_band + sound + days_between + version_group + platform + (1 | profile)`

**What to report:**

- the odds ratio for practice amount, with a 95% CI
- predicted later-block accuracy at the 25th and 75th percentiles of practice amount, holding the other variables at their means or reference levels
- the number of profiles, pairs, and cards analyzed

If the mixed model does not converge, use a logistic regression with standard errors clustered by profile, and say so.

**Pre-specified sensitivity checks (report all of them):**

1. Use 3-card blocks instead of 5.
2. Restrict to the 101 profiles from the first study.
3. Exclude profiles aged 2–3.
4. Restrict to cards from a single version group, using the group with the most cards.
5. Add month-1 total sessions, across all sounds, as an extra control.

## Analysis B: Practicing in month 2 vs. taking a break (secondary)

**Who is included:** profiles with observation through day 120, meaning day 0 plus 120 days falls inside the source window. Each profile must have practiced a given sound in month 1 (days 0–29) and practiced that same sound again between days 60 and 119.

**Groups:**

- **Continued:** at least one eligible card, on any sound, during days 30–59.
- **Break:** no eligible cards at all during days 30–59.

**Outcome:** acceptance of the first 5 eligible cards on that sound on or after day 60.

**Controls:**

- month-1 accuracy on that sound
- log(1 + month-1 cards on that sound)
- age band
- sound
- days from day 0 to the first return card
- version group at return
- platform

**Model:** the same mixed-effects logistic structure as Analysis A, with group as the main predictor.

**Run rule:** run Analysis B only if each group has at least 30 profiles. Otherwise, report the counts only.

**What to report:** the odds ratio for continued vs. break with a 95% CI, the predicted accuracy for each group, and the counts.

## Rules for both analyses

- **App version groups:** define these before running anything, from release notes on speech recognition and scoring changes (for example, 1.x, 2.0–2.x before the model update, and 2.x after the model update). Record the grouping in the output.
- **No changes after results:** don't change these definitions after seeing results. Any extra analysis is labeled exploratory.
- **Report everything:** report all results, whichever direction they go.
- **Privacy:** output aggregate results only. Suppress any cell based on fewer than 5 profiles. Don't output names, emails, account IDs, or profile keys.
- **Reproducibility:** use bootstrap seed 20261014 wherever resampling is used, and record software and package versions.

## What these results can and can't show

A positive association in Analysis A would mean children who practiced a sound more tended to score higher on it later, after accounting for where they started, their age, the sound, elapsed time, and app version. It would not prove that practice caused the change. Children who practice more may differ in other ways.

The outcome is still the app's own score, which has not yet been validated against SLP ratings. Results should be described as preliminary until the scoring validation study is complete.

## Output requested

1. **Step 0 tables:** included vs. left-out comparison, return counts, and qualifying sample sizes.
2. **Analysis A:** main model estimates, predicted accuracies, sample sizes, and every sensitivity check.
3. **Analysis B:** estimates and counts, or counts only if the run rule isn't met.
4. **Methods note (one page):** version groups used, any convergence fallbacks, and any deviation from this plan with the reason.
