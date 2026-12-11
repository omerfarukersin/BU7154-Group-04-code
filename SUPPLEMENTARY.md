# Supplementary tables and figures: What Predicts Successful Airbnb Bookings? Evidence from Edinburgh and Istanbul (BU7154 Group 04)

These tables and figures support the report, which refers to them as Table S1, Figure S1 and so on. Most values come from the result files that the executed notebooks write to results/. The published benchmarks are in docs/benchmarks/, and the download details come from the team's data log.

## Model tables

Every value is copied from the named result file. IRR or OR (95% CI), p. Standard errors are clustered by host, and continuous predictors are per within-city SD. Further files: OLS against NB (results/[city]/ols_vs_nb.csv), the Poisson Model A (model_a_poisson_irr.csv and model_a_st_poisson_irr.csv), the frozen Model B variants (model_b_irr.csv, model_b_full_irr.csv, model_b_nospread_irr.csv) and the replication matrix (results/comparison/replication_matrix.csv). The R re-estimate (the glm.nb function of R's MASS package) covers four specifications, the all-listings and short-term Model A in both cities, with a largest coefficient difference of about 0.0001. Model A in both samples, both hurdle parts and every pooled version converged in both cities.

**Note on Sengupta et al.'s Tables 6 and 7.** In Sengupta et al.'s Table 7 (Asia-Pacific), the NB column shares all 22 standard errors and 15 of 22 coefficients with Table 6 (Australia), and the hurdle-Poisson column partly, while the fit statistics differ. We therefore benchmark only against the hurdle-NB columns.

Table S1: Model A, short-term listings (primary, Edinburgh 6,275 and Istanbul 17,114 listings)

| Predictor | Edinburgh | Istanbul |
|---|---|---|
| Superhost | 1.88 (1.68-2.11), p < 0.001 | 1.83 (1.56-2.15), p < 0.001 |
| Host tenure (per SD) | 2.20 (2.05-2.35), p < 0.001 | 1.78 (1.65-1.92), p < 0.001 |
| Host size, log listings (per SD) | 0.75 (0.70-0.80), p < 0.001 | 0.71 (0.61-0.82), p < 0.001 |
| Capacity (per SD) | 0.94 (0.89-1.00), p 0.051 | 1.00 (0.94-1.07), p 0.942 |
| Amenities (per SD) | 1.27 (1.20-1.35), p < 0.001 | 1.79 (1.64-1.97), p < 0.001 |
| Entire home | 1.41 (1.22-1.63), p < 0.001 | 1.87 (1.53-2.28), p < 0.001 |
| Log price (per SD) | 0.83 (0.78-0.89), p < 0.001 | 0.52 (0.47-0.58), p < 0.001 |
| Price missing | 0.67 (0.58-0.78), p < 0.001 | 0.69 (0.48-1.00), p 0.052 |

Per-SD sizes depend on the estimator: a Poisson pseudo-maximum-likelihood (PML) fit gives Istanbul amenities 1.38 against the NB's 1.79, so city comparisons rest on signs, significance and the pooled model (Section 4.7).

Table S2: Model A, all listings with the long-stay control (pre-registered, Edinburgh 6,310 of 6,342 and Istanbul 27,232 listings)

| Predictor | Edinburgh | Istanbul |
|---|---|---|
| Superhost | 1.88 (1.68-2.11), p < 0.001 | 1.71 (1.46-2.01), p < 0.001 |
| Host tenure (per SD) | 2.19 (2.05-2.35), p < 0.001 | 1.87 (1.75-1.99), p < 0.001 |
| Host size, log listings (per SD) | 0.75 (0.70-0.80), p < 0.001 | 0.77 (0.67-0.89), p < 0.001 |
| Capacity (per SD) | 0.94 (0.89-1.00), p 0.053 | 0.88 (0.84-0.93), p < 0.001 |
| Amenities (per SD) | 1.27 (1.20-1.35), p < 0.001 | 2.10 (1.94-2.26), p < 0.001 |
| Entire home | 1.42 (1.23-1.64), p < 0.001 | 1.86 (1.60-2.16), p < 0.001 |
| Log price (per SD) | 0.83 (0.77-0.88), p < 0.001 | 0.70 (0.65-0.76), p < 0.001 |
| Price missing | 0.67 (0.58-0.78), p < 0.001 | 1.15 (0.99-1.34), p 0.068 |
| Long stay (30+ nights) | 0.17 (0.09-0.33), p < 0.001 | 0.13 (0.11-0.16), p < 0.001 |

Table S3: Model A+, text and profile terms (short-term listings, core terms in results/[city]/model_aplus_st_irr.csv)

| Predictor | Edinburgh | Istanbul |
|---|---|---|
| Description length (per SD) | 1.02 (0.94-1.11), p 0.669 | 1.14 (1.06-1.23), p < 0.001 |
| Readability, LIX (per SD) | 1.02 (0.97-1.06), p 0.520 | 0.95 (0.90-1.00), p 0.048 |
| Promotional words (per SD) | 1.05 (1.00-1.10), p 0.034 | 0.99 (0.94-1.04), p 0.700 |
| Description positive tone (per SD) | 0.90 (0.86-0.94), p < 0.001 | 0.93 (0.89-0.99), p 0.012 |
| Description negative tone (per SD) | 0.99 (0.95-1.03), p 0.627 | 1.05 (0.97-1.14), p 0.234 |
| No host description | 1.18 (0.52-2.67), p 0.699 | not in model |
| Profile photo | 1.20 (0.96-1.50), p 0.117 | 2.10 (1.59-2.79), p < 0.001 |
| Identity verified | 1.06 (0.65-1.73), p 0.802 | 1.19 (0.82-1.73), p 0.358 |
| Host 'about' text | 0.95 (0.83-1.07), p 0.391 | 1.10 (0.92-1.33), p 0.288 |
| English description | 1.31 (0.56-3.09), p 0.531 | 0.53 (0.34-0.84), p 0.006 |

Table S4: Model B specification block, guest-side IRR (p). The four revised specifications (exposure since the first review on English-reviewed listings, 3+ reviews, zero-truncated NB and all three ratings) share most of their listings, so agreement shows robustness to specification rather than independent replication. B_full = the full Model B with all three ratings

| City and specification | Listings | Communication | Cleanliness | Share positive (VADER) | Negativity (VADER) | Overall rating |
|---|---|---|---|---|---|---|
| Edinburgh: B frozen (spread + flag) | 5,887 | 1.03 (0.344) | 0.95 (0.024) | 1.04 (0.093) | 1.05 (0.012) | - |
| Edinburgh: B frozen without spread | 5,887 | 1.19 (< 0.001) | 0.81 (< 0.001) | 1.19 (< 0.001) | 1.13 (0.047) | - |
| Edinburgh: B_full frozen (all 3 scores) | 5,887 | 1.06 (0.106) | 0.99 (0.707) | 1.04 (0.052) | 1.04 (0.039) | 0.92 (0.082) |
| Edinburgh: B revised: exposure, English-reviewed | 5,813 | 1.12 (0.003) | 0.97 (0.419) | 1.06 (0.031) | 1.08 (0.004) | - |
| Edinburgh: B revised: 3+ reviews | 5,513 | 1.09 (0.069) | 0.95 (0.158) | 1.05 (0.133) | 1.09 (0.012) | - |
| Edinburgh: B revised: zero-truncated NB | 5,813 | 1.14 (0.002) | 0.98 (0.561) | 1.07 (0.040) | 1.10 (0.003) | - |
| Edinburgh: B_full revised (all 3 scores) | 5,813 | 1.13 (0.003) | 1.00 (0.923) | 1.06 (0.024) | 1.08 (0.008) | 0.96 (0.355) |
| Istanbul: B frozen (spread + flag) | 17,571 | 0.98 (0.410) | 1.11 (< 0.001) | 1.05 (< 0.001) | 0.97 (0.059) | - |
| Istanbul: B frozen without spread | 17,571 | 1.09 (< 0.001) | 1.12 (< 0.001) | 1.16 (< 0.001) | 0.95 (< 0.001) | - |
| Istanbul: B_full frozen (all 3 scores) | 17,571 | 0.99 (0.560) | 1.11 (< 0.001) | 1.05 (< 0.001) | 0.97 (0.057) | 0.99 (0.751) |
| Istanbul: B revised: exposure, English-reviewed | 11,596 | 1.31 (< 0.001) | 1.31 (< 0.001) | 1.03 (0.088) | 1.01 (0.477) | - |
| Istanbul: B revised: 3+ reviews | 10,617 | 1.47 (< 0.001) | 1.34 (< 0.001) | 1.02 (0.342) | 1.02 (0.323) | - |
| Istanbul: B revised: zero-truncated NB | 11,596 | 1.45 (< 0.001) | 1.38 (< 0.001) | 1.04 (0.057) | 1.02 (0.352) | - |
| Istanbul: B_full revised (all 3 scores) | 11,596 | 1.14 (0.004) | 1.09 (0.104) | 1.02 (0.387) | 1.03 (0.202) | 1.43 (< 0.001) |

Agreement across the four revised specifications (significant, in the paper's direction): communication 3 of 4 in Edinburgh and 4 of 4 in Istanbul, cleanliness 0 and 3 of 4, share positive 3 (all weak) and 0 of 4, and VADER negativity significant with the wrong sign in 4 of 4 in Edinburgh and in none in Istanbul. The replication matrix takes the three scores from B_full revised, but the block governs, so Istanbul cleanliness counts as supported although it is not significant in B_full revised (p = 0.104).

Table S5: Hurdle model, short-term listings: Part 1 logit OR, average marginal effect on P(any review) in percentage points, and Part 2 zero-truncated NB IRR (Edinburgh 6,275 and 5,864 listings, Istanbul 17,114 and 13,372). AMEs for 0/1 predictors are discrete changes. Both parts converged

| City and predictor | Part 1 OR | Part 1 AME, points (95% CI) | Part 2 IRR |
|---|---|---|---|
| Edinburgh: Superhost | 3.65 (2.32-5.74), p < 0.001 | +5.6 (+3.8 to +7.4) | 1.81 (1.63-2.01), p < 0.001 |
| Edinburgh: Host tenure (per SD) | 2.14 (1.68-2.74), p < 0.001 | +3.9 (+2.5 to +5.4) | 2.12 (1.99-2.25), p < 0.001 |
| Edinburgh: Host size, log listings (per SD) | 0.64 (0.52-0.79), p < 0.001 | -2.3 (-3.5 to -1.1) | 0.77 (0.72-0.82), p < 0.001 |
| Edinburgh: Capacity (per SD) | 0.84 (0.71-0.99), p 0.037 | -0.9 (-1.8 to -0.0) | 0.95 (0.89-1.00), p 0.059 |
| Edinburgh: Amenities (per SD) | 2.19 (1.71-2.80), p < 0.001 | +4.0 (+2.8 to +5.3) | 1.20 (1.14-1.27), p < 0.001 |
| Edinburgh: Entire home | 1.96 (1.26-3.04), p 0.003 | +3.8 (+1.0 to +6.5) | 1.34 (1.18-1.53), p < 0.001 |
| Edinburgh: Log price (per SD) | 0.70 (0.60-0.81), p < 0.001 | -1.9 (-2.6 to -1.1) | 0.86 (0.81-0.91), p < 0.001 |
| Edinburgh: Price missing | 1.17 (0.61-2.26), p 0.631 | +0.8 (-2.3 to +3.9) | 0.65 (0.57-0.73), p < 0.001 |
| Istanbul: Superhost | 2.32 (1.73-3.12), p < 0.001 | +10.5 (+7.0 to +14.0) | 1.65 (1.41-1.93), p < 0.001 |
| Istanbul: Host tenure (per SD) | 1.59 (1.41-1.79), p < 0.001 | +6.1 (+4.6 to +7.6) | 1.64 (1.54-1.76), p < 0.001 |
| Istanbul: Host size, log listings (per SD) | 0.60 (0.52-0.68), p < 0.001 | -6.8 (-8.7 to -4.9) | 0.76 (0.66-0.89), p < 0.001 |
| Istanbul: Capacity (per SD) | 1.16 (1.03-1.29), p 0.011 | +1.9 (+0.4 to +3.4) | 0.96 (0.90-1.01), p 0.112 |
| Istanbul: Amenities (per SD) | 2.29 (2.02-2.60), p < 0.001 | +10.9 (+9.5 to +12.4) | 1.48 (1.36-1.61), p < 0.001 |
| Istanbul: Entire home | 2.25 (1.87-2.71), p < 0.001 | +11.6 (+8.8 to +14.5) | 1.61 (1.33-1.94), p < 0.001 |
| Istanbul: Log price (per SD) | 0.44 (0.38-0.52), p < 0.001 | -10.7 (-12.6 to -8.8) | 0.64 (0.59-0.70), p < 0.001 |
| Istanbul: Price missing | 0.62 (0.43-0.90), p 0.013 | -6.8 (-12.5 to -1.1) | 0.70 (0.52-0.95), p 0.020 |

Table S6: Hurdle model, all listings with the long-stay control (pre-registered): Part 1 logit OR and Part 2 zero-truncated NB IRR (Edinburgh 6,310 and 5,887 listings after excluding blank minimum stays, Istanbul 27,232 and 17,571). This table is the source of the OR of 0.15 for long stays in the report's R1

| City and predictor | Part 1 OR | Part 2 IRR |
|---|---|---|
| Edinburgh: Superhost | 3.67 (2.33-5.77), p < 0.001 | 1.81 (1.63-2.01), p < 0.001 |
| Edinburgh: Host tenure (per SD) | 2.15 (1.69-2.73), p < 0.001 | 2.12 (1.99-2.25), p < 0.001 |
| Edinburgh: Host size, log listings (per SD) | 0.64 (0.52-0.79), p < 0.001 | 0.77 (0.72-0.82), p < 0.001 |
| Edinburgh: Capacity (per SD) | 0.83 (0.71-0.97), p 0.023 | 0.95 (0.90-1.00), p 0.064 |
| Edinburgh: Amenities (per SD) | 2.21 (1.74-2.82), p < 0.001 | 1.21 (1.15-1.27), p < 0.001 |
| Edinburgh: Entire home | 1.93 (1.25-2.99), p 0.003 | 1.35 (1.19-1.54), p < 0.001 |
| Edinburgh: Log price (per SD) | 0.70 (0.61-0.82), p < 0.001 | 0.85 (0.80-0.91), p < 0.001 |
| Edinburgh: Price missing | 1.15 (0.62-2.13), p 0.660 | 0.65 (0.57-0.74), p < 0.001 |
| Edinburgh: Long stay (30+ nights) | 0.09 (0.03-0.26), p < 0.001 | 0.24 (0.13-0.47), p < 0.001 |
| Istanbul: Superhost | 2.20 (1.66-2.92), p < 0.001 | 1.61 (1.38-1.87), p < 0.001 |
| Istanbul: Host tenure (per SD) | 1.61 (1.48-1.75), p < 0.001 | 1.68 (1.59-1.78), p < 0.001 |
| Istanbul: Host size, log listings (per SD) | 0.73 (0.64-0.83), p < 0.001 | 0.80 (0.69-0.92), p 0.002 |
| Istanbul: Capacity (per SD) | 0.99 (0.93-1.06), p 0.869 | 0.89 (0.84-0.94), p < 0.001 |
| Istanbul: Amenities (per SD) | 2.30 (2.14-2.47), p < 0.001 | 1.54 (1.44-1.66), p < 0.001 |
| Istanbul: Entire home | 2.00 (1.77-2.26), p < 0.001 | 1.64 (1.41-1.91), p < 0.001 |
| Istanbul: Log price (per SD) | 0.66 (0.61-0.71), p < 0.001 | 0.77 (0.72-0.83), p < 0.001 |
| Istanbul: Price missing | 1.16 (1.01-1.33), p 0.035 | 1.09 (0.94-1.26), p 0.246 |
| Istanbul: Long stay (30+ nights) | 0.15 (0.13-0.18), p < 0.001 | 0.21 (0.17-0.25), p < 0.001 |

## Robustness and pooled models

Table S7: Robustness grid, IRRs. No mark = p < 0.01, w = weak (0.01 ≤ p < 0.05), † = p ≥ 0.05, '-' = not in that model, n/a = not applicable (the blank-minimum-stay check exists only in Edinburgh). That check adds the 32 Edinburgh listings with no minimum stay (30 private rooms and 2 entire homes, from 9 hosts), classified by their calendar average minimum stay. The holds counts are in the report's Table 6: Edinburgh's are out of at most 9 checks and Istanbul's out of at most 8, a non-significant primary counts checks significant in either direction, and the absolute-price swap is reported but not counted

| City and predictor | Primary (short-term) | All listings + long stay | Last-12-month reviews | Price vs neighbourhood, signed | Price vs neighbourhood, absolute | Without 5 largest hosts | Some availability | Complete-case price | Neighbourhood fixed effects | Without superhost | Blank minimum stay included, calendar average |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Edinburgh: Superhost | 1.88 | 1.88 | 2.01 | 1.88 | 1.86 | 1.86 | 1.86 | 1.86 | 1.95 | - | 1.85 |
| Edinburgh: Host tenure (per SD) | 2.20 | 2.19 | 1.21 | 2.16 | 2.19 | 2.21 | 2.23 | 2.22 | 2.07 | 2.28 | 2.15 |
| Edinburgh: Host size, log listings (per SD) | 0.75 | 0.75 | 0.88 | 0.75 | 0.74 | 0.73 | 0.74 | 0.75 | 0.73 | 0.72 | 0.75 |
| Edinburgh: Capacity (per SD) | 0.94 † | 0.94 † | 1.01 † | 0.98 † | 0.89 | 0.95 † | 1.00 † | 1.01 † | 0.97 † | 0.91 | 0.93 w |
| Edinburgh: Amenities (per SD) | 1.27 | 1.27 | 1.20 | 1.29 | 1.25 | 1.26 | 1.31 | 1.31 | 1.31 | 1.36 | 1.26 |
| Edinburgh: Entire home | 1.41 | 1.42 | 1.40 | 1.42 | 1.18 w | 1.37 | 1.52 | 1.71 | 1.31 | 1.33 | 1.33 |
| Edinburgh: Log price (per SD) | 0.83 | 0.83 | 0.74 | - | - | 0.83 | 0.78 | 0.76 | 0.76 | 0.84 | 0.85 |
| Edinburgh: Price missing | 0.67 | 0.67 | 0.56 | 0.69 | 0.61 | 0.67 | 0.85 † | - | 0.70 | 0.67 | 0.65 |
| Edinburgh: Price relative to the neighbourhood, signed (per SD) | - | - | - | 0.76 | - | - | - | - | - | - | - |
| Edinburgh: Price relative to the neighbourhood, absolute (per SD) | - | - | - | - | 0.96 † | - | - | - | - | - | - |
| Istanbul: Superhost | 1.83 | 1.71 | 1.98 | 1.80 | 1.66 | 1.91 | 1.82 | 1.82 | 1.69 | - | n/a |
| Istanbul: Host tenure (per SD) | 1.78 | 1.87 | 1.14 | 1.75 | 1.75 | 1.78 | 1.77 | 1.77 | 1.71 | 1.78 | n/a |
| Istanbul: Host size, log listings (per SD) | 0.71 | 0.77 | 0.82 w | 0.71 | 0.70 | 0.78 | 0.70 | 0.70 | 0.74 | 0.67 | n/a |
| Istanbul: Capacity (per SD) | 1.00 † | 0.88 | 1.03 † | 0.97 † | 0.87 | 1.00 † | 1.01 † | 1.01 † | 1.02 † | 0.98 † | n/a |
| Istanbul: Amenities (per SD) | 1.79 | 2.10 | 1.61 | 1.74 | 1.63 | 1.83 | 1.80 | 1.81 | 1.77 | 1.94 | n/a |
| Istanbul: Entire home | 1.87 | 1.86 | 1.89 | 1.81 | 1.57 | 1.86 | 1.90 | 1.90 | 2.00 | 2.04 | n/a |
| Istanbul: Log price (per SD) | 0.52 | 0.70 | 0.54 | - | - | 0.53 | 0.52 | 0.52 | 0.56 | 0.55 | n/a |
| Istanbul: Price missing | 0.69 † | 1.15 † | 0.46 | 0.69 w | 0.55 | 0.67 w | 0.37 | - | 0.71 w | 0.70 † | n/a |
| Istanbul: Price relative to the neighbourhood, signed (per SD) | - | - | - | 0.57 | - | - | - | - | - | - | n/a |
| Istanbul: Price relative to the neighbourhood, absolute (per SD) | - | - | - | - | 0.74 | - | - | - | - | - | n/a |

Table S8: Pooled model, city interactions (Istanbul IRR ÷ Edinburgh IRR) in four versions. Differences are claimed only if they survive every version. The frozen pre-registered version uses within-city z-scores on all listings (joint Wald χ² = 152.3, df = 9, p < 0.001)

| Predictor | Natural units, short-term (primary, n 23,389) | Natural units, all listings (n 33,542) | z-scores, short-term | z-scores, all listings (frozen) |
|---|---|---|---|---|
| Superhost | 0.972, p 0.777 | 0.910, p 0.345 | 0.972, p 0.778 | 0.910, p 0.345 |
| Host tenure | 0.989, p 0.451 | 1.004, p 0.784 | 0.808, p < 0.001 | 0.848, p < 0.001 |
| Host size | 0.954, p 0.491 | 1.026, p 0.700 | 0.944, p 0.494 | 1.032, p 0.695 |
| Capacity | 1.031, p 0.142 | 0.972, p 0.156 | 1.065, p 0.152 | 0.938, p 0.124 |
| Amenities | 1.016, p < 0.001 | 1.025, p < 0.001 | 1.412, p < 0.001 | 1.637, p < 0.001 |
| Entire home | 1.326, p 0.025 | 1.315, p 0.010 | 1.327, p 0.025 | 1.314, p 0.011 |
| Log price | 0.631, p < 0.001 | 0.915, p 0.250 | 0.630, p < 0.001 | 0.848, p 0.001 |
| Price missing | 1.035, p 0.866 | 1.714, p < 0.001 | 1.035, p 0.866 | 1.714, p < 0.001 |
| Long stay | - | 0.776, p 0.453 | - | 0.776, p 0.452 |

Table S9: Price relative to the neighbourhood across cities, natural units, short-term listings, one version only ([PH] = post hoc)

| Predictor | Edinburgh IRR | Istanbul IRR | City interaction |
|---|---|---|---|
| Price relative to the neighbourhood, signed [PH] | 0.76 | 0.57 | ×0.85, p 0.066 |
| Price relative to the neighbourhood, absolute [PH] | 0.96 | 0.74 | ×0.65, p 0.001 |

Sengupta et al.'s regions also differ on value for money (coefficients: Europe +0.046, Asia-Pacific −1.280, both reported as significant), which we did not pre-register or test.

## Text and GenAI tables

Table S10: Text and exploratory variables (all listings)

| Variable | Construction | Tier | Edinburgh mean | Istanbul mean |
|---|---|---|---|---|
| log_desc_words | log(1 + words) of the host's own description | H | 4.06 | 3.64 |
| desc_lix | words per sentence + 100 × share of words longer than six letters | H | 46.10 | 42.51 |
| promo_rate | promotional words per 100 words | H | 1.73 | 1.32 |
| desc_pos / desc_neg | VADER proportions, English descriptions | H | 0.20 / 0.01 | 0.19 / 0.01 |
| profile_pic | host_has_profile_pic = t | H | 0.97 | 0.92 |
| identity_verified | host_identity_verified = t | H | 0.98 | 0.98 |
| host_about | host_about text present | E | 0.56 | 0.41 |
| legal_disclosure | description is only Airbnb's legal text (treated as no description) | E | 0.021 | 0.0004 |
| licensed | a licence or permit number is present | E | 0.30 | 0.54 (includes placeholder-like numbers) |

Table S11: Shared codebook for both cities, frozen before any model: the course protocol's ten Dublin topics plus C, B and E from the theme discovery on 50 pilot descriptions per city. Breadth = number of topics mentioned (0-13)

| Code | Topic | Definition |
|---|---|---|
| L | Location and neighbourhood | Named areas, landmarks, local amenities (shops, cafés, sights) |
| T | Transport and access | Buses, trams, metro, ferries, trains, airport, walking/driving minutes, how to get in |
| S | Space, rooms and beds | Rooms, size, layout, beds, bathrooms, capacity |
| K | Kitchen and food | Kitchen, appliances, cooking, breakfast, food provided |
| W | Work and connectivity | Wi-Fi, desk or workspace, TV/streaming |
| P | Parking and car | Parking, garage, driveway, car access, EV charging |
| O | Outdoor space and views | Garden, balcony, terrace, sea/Bosphorus/castle/city views |
| H | Host household and pets | Who lives there; the home's own residents and pets |
| R | Rules and restrictions | Who may book, minimum stays, what is not allowed, house rules, access limits stated as rules |
| G | Guest type | Who the place suits (families, couples, business travellers, groups, solo) |
| C | Character, heritage and design | Historic building, period features, decor, renovation, design style, condition |
| B | Building services and security | Concierge, reception, 24-hour security, lift, gym, pool, cleaning or housekeeping service |
| E | Events and festivals | Festivals (e.g. the Fringe), concerts, conferences, sports or seasonal events |

Flags (1 = present, 0 = absent, coded only from what is in the text): template, template_only, caveat, host_on_site, operator, long_stay and licence_mention (a licence, permit or registration number, or regulatory compliance). Depth: 1 (generic or promotional) to 5 (several concrete details).

Table S12: GenAI description codes by group (not interpreted: Edinburgh's operator style and Istanbul's caveat flag, which fail the kappa rule, and Istanbul's host-on-site flag and licence mentions, which cannot be assessed; the report's Table C2)

| City and group | Depth (1-5) | Breadth (topics) | Template % | Caveat % | Operator % | Long-stay text % | Words |
|---|---|---|---|---|---|---|---|
| Edinburgh, never reviewed | 3.20 | 4.14 | 13.3 | 19.3 | 7.3 | 15.3 | 61.1 |
| Edinburgh, reviewed | 3.72 | 4.61 | 8.0 | 10.0 | 3.3 | 4.7 | 67.5 |
| Istanbul, never reviewed | 2.56 | 2.76 | 38.0 | 0.0 | 19.3 | 11.3 | 37.3 |
| Istanbul, reviewed | 3.15 | 3.67 | 28.0 | 6.0 | 15.3 | 4.0 | 49.8 |

Among the reviewed coded listings, depth does not predict the number of reviews either (IRR 0.94, p = 0.61, n = 148 in Edinburgh, and 0.99, p = 0.97, n = 150 in Istanbul).

**Coding notes (judgement calls recorded during the GenAI coding).** Duplicated festival-glamping listings in Edinburgh were coded identically. Visitor-levy mentions were coded licence_mention = 1 in one batch and 0 in another, and hostels and B&Bs were treated as operators in one batch only (drift between coding runs, left uncorrected and reported). About 35 Istanbul template-only items were coded from the title alone. A Bosphorus boat-tour offer and a home-for-sale text were coded on what they say, and an instruction-like line inside one pilot description was treated as data, not as an instruction.

Table S13: Hidden complaints, GenAI coding against VADER (300 reviews per city, VADER 'not positive' = compound below 0.05; complaint codes human-validated, the report's Table C2)

| | Edinburgh: VADER not positive | Edinburgh: positive | Istanbul: VADER not positive | Istanbul: positive |
|---|---|---|---|---|
| GenAI: problem reported | 6 | 34 | 7 | 57 |
| GenAI: no problem | 2 | 258 | 8 | 228 |

Complaints by severity: Edinburgh 34 minor and 6 serious, Istanbul 54 minor and 10 serious. Complaint reviews are about twice as long (84.2 against 40.1 words in Edinburgh, 74.6 against 33.9 in Istanbul) and come from lower-rated listings (4.76 against 4.86, Mann-Whitney p = 0.008, and 4.70 against 4.78, p = 0.002). VADER word-list check (Prompt 6 in the report's Table C1, and whole-word matching on 100,000 English reviews per city): for 'stop', the share of reviews containing the word that match the transit-stop pattern (bus, tram, train, metro, subway, tube or ferry stop) is 85.8% in Edinburgh and 72.9% in Istanbul. For 'drop' (a bag drop or drop-off) it is 76.6% and 51.6%, and for 'no' (no problem, no issues, no complaints) 22.7% and 16.9%.

## Translation tables

Table S14: Translation log (Istanbul, guided notebook Cell 8b)

| Item | Value |
|---|---|
| Tool and model | the large language model used for the GenAI coding (named in the report) |
| Date | 26 November 2026 |
| Population | 204,936 non-English reviews of three or more words written since 1 January 2024 (50.2% of 408,201 reviews in that window) |
| Sample | 2,000, seeded random draw |
| Languages | Turkish 1,040, German 254, French 214, Arabic 117, Russian 94, Spanish 89, Italian 33, Korean 28, other |
| Prompt | summarised in the report's Table C1: faithful tone, intensity, politeness and every complaint, with nothing added or softened and review text treated as data |
| Process checks | 10 batches of 200, each validated for count and ID order, all passed. One partly garbled Korean review was partly left in brackets |
| Native-speaker check | 58 translations prepared for checking, 40 Turkish plus 3 each from French, Spanish, Russian, German, Arabic and Italian, to be scored for adequacy, tone and preserved complaints (the check sheet is held privately). Result: a native Turkish-speaking team member rated all 40 Turkish translations. The meaning is fully kept in 38 and kept with a small loss in 2 (mean 2.95 of 3), the tone is kept in 40, and all 7 complaints in the originals survive. The 18 non-Turkish translations were not checked. |

Table S15: Sentiment of translated reviews against English originals (Istanbul, reviews since 2024)

| | English originals | Translated sample |
|---|---|---|
| Reviews | 175,167 | 2,000 |
| Share positive (VADER compound ≥ 0.05) | 96.3% | 91.6% |
| Mean compound | 0.80 | 0.68 |
| Mean negative proportion | 0.013 | 0.020 |

Share positive by source language: Turkish 92.0%, German 92.5%, French 93.0%, Arabic 82.9%, Russian 87.2%, Spanish 94.4%, Italian 90.9%, Korean 96.4%. The translated reviews touch 1,633 listings, change the share of positive reviews for 1,018 and give a first sentiment score to only 41. The mean listing-level share is 0.9363 with English reviews only and 0.9355 with the translations added.

**English-only re-fit (listing-level check).** Restricting the pre-registered Model B to listings with at least one English review moves Istanbul's share of positive reviews from 1.05 (p < 0.001) to 1.00 (p = 0.77), so the sentiment association depends on which reviews a listing has, not on translation.

## Data detail

Table S16: Data log detail, Edinburgh and Istanbul (the report's Table A1 gives the items the brief asks for)

| Item | Edinburgh | Istanbul |
|---|---|---|
| Files | listings.csv.gz and reviews.csv.gz, detailed versions (download links in the README) | as Edinburgh |
| SHA-256 (listings / reviews) | 1a3faf60…8c3980 / c4ca4b0a…317532 | 31f2e042…8d21 / e66d7b1f…efa3 |
| Model rows (hosts) | all listings 6,310 (3,723), short-term 6,275 (3,705), frozen Model B 5,887 (3,593) | all listings 27,232 (9,967), short-term 17,114 (3,550), frozen Model B 17,571 (5,845) |
| Long stay | 35 listings (0.6%) need 30+ nights. No separate slope test was run | 10,118 listings need 30+ nights, 9,087 of them exactly 100. Equal slopes for long-stay and short-term listings rejected (Wald χ² = 203.6, df = 8, p < 0.001, AIC 175,176 with common slopes and 174,113 with interactions) |
| Minimum stay blank | 32 listings (30 private rooms and 2 entire homes, from 9 hosts), all reviewed and with a price, flagged and left missing, so every model excludes them except the Table S7 check | none |
| Language mix | see the report's Table 2 | English 50.5%, Turkish 22.3%, German 5.5%, French 5.1%, Russian 3.4%, Arabic 2.6% |
| Data quirks | - | 1 listing has an overall rating of 0 (one review), kept as recorded, with an effect on the mean under 0.001. 22 listings have a first review after the snapshot date, so exposure is clipped at zero |

Table S17: Predictor pairs with an absolute correlation above 0.5, and variance inflation factors (VIFs)

| Predictor pair or check | Value |
|---|---|
| The three review scores | 0.66-0.89 |
| Share of positive reviews with the review scores | 0.53-0.59 |
| Share of positive reviews with review negativity | −0.61 in Edinburgh, −0.68 in Istanbul |
| Overall rating with review negativity | −0.57 and −0.54 |
| Log price with capacity, and with entire home | Edinburgh 0.53 and 0.51 |
| Host tenure with the review spread | Edinburgh 0.50 |
| Description length with no description | Edinburgh −0.80 |
| Variance inflation factors | Every VIF in Models A and A+ is below 3. The overall rating's higher VIFs in Model B are in Section 3.6 of the report (B_full in Table S4) |

## Figures

![Figure S1: Calendar quarter of the latest review, reviewed Istanbul listings with minimum stays under 30 nights or exactly 100 (descriptive)](figures/report/fig9_istanbul_last_review_timing.png)

![Figure S2: First-look charts, Edinburgh: median reviews by superhost status, amenities quintile, price quintile and host tenure (all listings, guided notebook Cell 7)](figures/supplementary/descriptive_panels_edinburgh.png)

![Figure S3: First-look charts, Istanbul: median reviews by superhost status, amenities quintile, price quintile and host tenure (all listings, guided notebook Cell 7)](figures/supplementary/descriptive_panels_istanbul.png)

![Figure S4: Share of reviews written in English by year, Edinburgh and Istanbul (py3langid)](figures/report/fig1_language_by_year.png)
