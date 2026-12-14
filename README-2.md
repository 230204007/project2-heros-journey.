# Hero's Journey | Early engagement and retention risk
Data Analytics Project 2 — Task 2 | Aryngazy Abdurakhman

## Business problem and evidence
Inconsistent exercise is a documented industry problem that Hero's Journey explicitly addresses. Its own attendance breakdown shows 441 of 1,000 repeat-assessed Almaty members train fewer than three times weekly. This is not a churn rate or evidence of failed retention at Hero's Journey. Expansion makes monitoring early engagement commercially relevant. The internal management decision concerns coach allocation and renewal revenue risk (the company serves consumers, not a literal B2B transaction).

## Process and bottleneck
Acquisition → membership → onboarding → **first 28 days: attendance habit formation** → ongoing training → renewal. The early stage is a candidate bottleneck, not a verified capacity constraint. Four possible drivers: scheduling/access barriers, unclear training plan, insufficient follow-up, and personal motivation or health constraints. Prioritize early attendance as an observable signal, not a causal diagnosis.

## Prespecified hypotheses
A: H0 mean sessions in days 29–56 equal across below-target and met-target groups; H1 means differ (expected lower below target). Welch t-test, two-sided. B: H0 inactivity proportions equal for members with and without an early missed week; H1 differ. Pearson chi-square. Alpha .05; both remain significant with Bonferroni .025. One row per synthetic member. Inactivity means fewer than four sessions in days 29–56, not cancellation or nonrenewal.

## Results (simulation only)
A: 664 below target, 836 met target; 7.00 vs 13.63 sessions, gap 6.63; t=-31.45, p=1.76e-166. B: 53/383 (13.84%) vs 88/1117 (7.88%); gap 5.96 percentage points; chi-square=11.90, p=.000563. Both H0 rejected within the simulated model. These differences are partly built into the generator and cannot establish actual company effects. No causal or financial inference.

## Theory of Constraints and next decision
Identify early disengagement with actual cohort logs; exploit existing coach alerts; subordinate marketing/onboarding to coach capacity; elevate with additional coaching only after a randomized pilot; repeat after measuring the next constraint. Pilot random assignment of missed-week members to standard care versus enhanced contact, measure 56-day inactivity and actual renewal, compare proportions and cost per incremental renewal. Do not change staffing based solely on simulation.

## Reproduction
Install requirements, run `python analysis.py` or run all cells in `analysis.ipynb` from repo root. Script regenerates raw data, cleans it and performs both tests and plots. Seed 42. Raw 1,520 rows; clean 1,500 unique members; 11 columns. Duplicate IDs keep last record; city case/whitespace normalized; missing program coded Unknown; dates parsed; counts validated, no outliers removed. All rows synthetic. See dictionary and data note.

## Sources (accessed 2026-12-15)
1. Hero's Journey, official method: https://herosjourney.fit/about (12 sessions in 28 days).
2. Hero's Journey, official results: https://herosjourney.kz/ (133/308/559 of 1,000 repeat-assessed members in weekly attendance bands below 2, 2–3, and 3+).
3. Digital Business, 13 Jan 2025: https://digitalbusiness.kz/2025-01-13/osnovatel-heros-journey-rasskazal-o-planah-na-amerikanskom-rinke/ (habit formation and reported revenue growth from $1m to $3m).
4. Forbes Kazakhstan: https://forbes.kz/articles/put-geroya-osnovatel-kazahstanskih-fitnes-klubov-vyhodit-na-rynokssha (reported attendance 2–2.5 times conventional gyms and expansion).
