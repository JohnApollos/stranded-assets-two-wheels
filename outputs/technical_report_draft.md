# Superseded pre-redesign draft

The release-candidate manuscript is [publication_report.md](publication_report.md).
This earlier working draft is retained for reference and is not the PDF source.

# Stranded Assets on Two Wheels
## Modelling asset-finance collateral exposure to Kenya's proposed 15-year motorcycle retirement rule

**Independent working paper — release candidate, December 2026**  
**Author:** John Apollos Olal Onyango  
**Affiliation (biographical only):** BSc Data Science & Analytics, JKUAT SCIT  
**Project status:** scenario model and first-pass results generated; institution-level exposure is not observed.  
**Policy source:** EPRA, *Report on Promotion of Supply-Side Regulatory Measures for Electric Two- and Three-Wheelers* (10 December 2026), Recommendation 10.3(c).

> This is independent research by the author. It is not a supervised academic output and has not been reviewed or endorsed by any university, lender, regulator or employer. Comments and corrections are welcome and will be incorporated in versioned releases.

## Executive summary

EPRA's supply-side report recommends periodic roadworthiness inspection and a 15-year retirement rule for motorcycles. The recommendation does not specify an effective date or compensation mechanism. EPRA's fleet and emissions analysis is not a loan-book assessment. This study asks what the proposal could mean for vehicles that are financed, refinanced, or used as collateral, and what a forced loss of road-use value could mean for riders' replacement capacity.

The analysis applies EPRA's published 2010–2025 ICE registration cohorts and Weibull survival parameters to conditional rule-onset years of 2028, 2030, and 2032. The central 2025 operating-fleet estimate is 1,516,677.32, matching EPRA's rounded figure of 1,516,677. A 2030 onset produces a central estimate of 182,900 forced retirements in its first year—about 87.5% of EPRA's projected 2030 total new two-wheeler registrations (209,000) and 1.35 times its projected new electric two-wheeler registrations (135,900). This like-for-like comparison is a full-replacement hypothetical, not a purchase forecast. For scale only, the same backlog equals 1.20 times total 2025 new two-wheeler registrations and 7.54 times 2025 new electric registrations. The annual wave peaks after the primary 2030–2035 window, at about 81,846 in 2036; cumulative central retirements through 2036 are about 509,688. Because pre-2010 cohorts are omitted, the 2030 Weibull onset backlog is a lower bound conditional on the survival model.

The fixed-13-year sensitivity is a structural contrast: it assumes vehicles leave service before age 15 and therefore produces zero age-15 rule retirements. Under this EPRA sensitivity, a 15-year rule binds on nothing; the modeled bite in the Weibull cases rests on their survival tail. This is a finding about the sensitivity assumptions, not a probability that the policy has no effect.

The model's 2030 central estimate for the age-12–15 cohort is about 200,158 surviving motorcycles. The six asking listings provide a band-plausibility check only: their median is KSh 58,500, falling to KSh 55,000 when the modified 2014 TVS is excluded. At KSh 58,500 used value and KSh 10,000 scrap, modeled gross value at risk is about KSh 9.71 billion; the KSh 55,000 sensitivity is about KSh 9.01 billion. The existing KSh 70,000 assumption is above both observed medians and gives KSh 12.01 billion under the same scrap stress. KSh 0 scrap is shown separately as a theoretical total-loss-of-road-use-value bound, not a plausible scrap-price estimate. These figures are scenario estimates, not market valuations or lender losses.

The model also applies assumed credit shares of 5–15% and outstanding balances of KSh 60,000–120,000 to retirement counts. For the 2030 central onset-year backlog, this yields a first-year stranded-balance envelope of about KSh 549 million–3.292 billion. Applying the same assumptions to the central 2030–2035 total gives KSh 1.284–7.701 billion. Public sources reviewed do not disclose the motorcycle age and outstanding-balance distributions needed to measure any lender's actual exposure. These envelopes must not be interpreted as lender portfolio estimates, credit losses, or solvency assessments.

The legacy affordability grid compares reported gross daily income around KSh 1,000–1,100 with constructed net-income and operating-day assumptions. Its legacy replacement-cost assumptions imply 7.7–20.5 months of modelled net income, with 16 of 24 equally weighted combinations exceeding 12 months; the KSh 205,000 electric input is superseded for current price comparisons and retained only for traceability. A separate dated price snapshot uses six usable used-bike asking listings across three models (model years 2011–2014), current dealer list prices for new ICE models, and secondary reported prices for complete electric motorcycles. The six used listings imply 2.7–9.5 months (2.7–7.5 excluding the modified 2014 TVS), observed new-ICE prices 11.6–20.7 months, and reported complete-electric-bike prices 17.4–35.0 months. The six listings are used only as a plausibility check for scenario bands, not as market valuation evidence; these are price/income combinations, not a population estimate.

The central policy conclusion from this first-pass model is limited but material: under EPRA's projected 2030 market trajectory, a 2030 rule onset would require hypothetical replacement volume equal to about 88% of all projected new two-wheeler registrations and about 135% of projected new electric registrations that year. This is a scale collision within EPRA's own trajectory, not a forecast of purchases or capacity. Public data remain insufficient to quantify institution-specific credit exposure or actual replacement capacity. A defined transition schedule, age definition, treatment of secondary-market and refinanced bikes, and public monitoring data are necessary inputs to a credible impact assessment.

## 1. Policy question and evidence base

The proposal is a prospective regulatory change, not an enacted effective-date rule in the source materials reviewed. Onset years in this analysis are therefore conditional scenarios. The study treats the retirement rule as a constraint on continued road use at the chosen age threshold. It does not assume compensation, an exemption, or a particular enforcement ramp.

The policy distinction matters: sales mandates and performance requirements
act on the inflow of new vehicles, while an age-based retirement rule acts on
the existing stock and can extinguish road-use and collateral value for bikes
already in service. EPRA Table 5-1 compares these supply-side instruments.
Section 5.4.3 describes Nepal's 2001 blanket closure of new three-wheeler
registrations, which applied across petrol, diesel, and electric vehicles and
also blocked electric three-wheelers. This is a design-failure caution about
technology-neutral restrictions, not a directly equivalent age-retirement
policy precedent.

The fleet baseline uses EPRA's annual ICE motorcycle registrations from 2010 through 2025 and its central Weibull survival parameters (`b = 1.27`, `T = 12.33`). EPRA's sensitivity parameters are also represented as a lower-survival Weibull case (`T = 10`) and a deterministic fixed-13-year life. The central survival function is:

`S(a) = exp(-((a / T) ** b))`

where `a` is calendar-year vehicle age. Operating stock is calculated by applying survival to each registration cohort. The model reproduces EPRA's 2025 operating ICE two-wheeler fleet to less than one vehicle before rounding.

The source register includes public regulator reports, company disclosures, published product terms, survey evidence, statistical workbooks, and secondary coverage. Public market and lender evidence is used as context, not as a substitute for missing loan-book distributions. For example, advertised Mogo repayment terms of 52–78 weeks are used only for a separate tenor-timing sensitivity; Watu's reported uncollected logbooks are explicitly not treated as live loans; and the used-motorcycle asking-price sample remains small and is not transaction data. See `SOURCES.md` and the machine-readable source files for retrieval and reconciliation notes.

## 2. Methods and scenario design

### 2.1 Retirement schedules

For the rule-onset year, the model counts surviving vehicles in all available cohorts whose calendar-year age is at least 15. It counts only the newly threshold-crossing cohort in each later year. This avoids counting the onset backlog again in subsequent years. Cohorts before 2010 are absent, and no registrations after 2025 are imputed. For the Weibull cases, excluding pre-2010 cohorts makes the onset backlog a lower bound conditional on the survival model.

The central case is calibrated against EPRA's 2025 operating-fleet total and onset-year indicative retirement figures. The low-survival and fixed-13-year cases are sensitivity cases, not alternative estimates assigned empirical probabilities. The current schedule runs through 2036; the annual exposure fan-chart data extend scenario schedules through 2037 because the selected onset-year strata have differing horizons.

### 2.2 Residual value and LTV

For each onset year and survival case, the model counts survivors aged 12–15. It multiplies that count by used-value scenarios of KSh 40,000, 55,000, 58,500, 70,000, or 100,000 and contrasts the result with scrap values of KSh 0, 10,000, 20,000, or 40,000. KSh 55,000 and 58,500 are sample medians, respectively excluding and including the modified 2014 TVS listing; they are sensitivity anchors, not market valuations. KSh 70,000 remains an explicit scenario assumption and is above both sample medians. Value at risk is the difference between the assumed used and scrap values. Positive scrap values are unverified stress-test inputs; no representative scrap-price series was found. KSh 0 is retained only as a theoretical maximum-loss stress, assuming no road-use or residual value remains.

LTV scenarios compare balances of KSh 60,000, 90,000, or 120,000 against assumed used values and then against assumed scrap values. A zero denominator is treated as no remaining collateral value and flagged as a breach, rather than represented as a finite LTV. The resulting combination counts are not loan-level default or loss probabilities.

### 2.3 Credit and affordability

The aggregate credit envelope applies independent scenario shares of 5%, 10%, and 15% to forced-retirement counts, then applies balances of KSh 60,000, 90,000, and 120,000. It is not calibrated to the market share of any named lender. Three secondary sensitivities are separate and non-additive: secondary-market purchases, refinancing/repossessed units, and a mid-tenor timing share derived from 52–78 weeks divided by a 15-year vehicle life. The last assumes uniform loan origination across the vehicle's life and should be treated as particularly uncertain.

The legacy affordability grid combines daily gross income of KSh 1,000 or 1,100, a 50% or 70% net-income share, and 20 or 22 operating days per month. Its KSh 130,000/200,000 ICE and KSh 205,000 electric values are retained as a historical scenario set, not updated market quotations; the KSh 205,000 electric assumption is superseded for current comparisons. A second grid applies those same income assumptions to each eligible observation in `data/market_price_observations.csv`. Six usable direct used-bike listings span three models and model years 2011–2014; one additional ambiguous listing is excluded. These are mutable classifieds asking prices, not transactions; the sample is used only as a plausibility check for scenario bands. Dealer list prices and secondary electric-bike price reports are separate evidence classes. The income assumptions remain scenarios, not a representative rider budget survey.

The 10,000-draw Monte Carlo output reports survival-dependent measures
separately for the central, low-survival, and fixed-13-year cases. The
fixed-13-year result is a structural sensitivity, not a probability-weighted
draw. Replacement-affordability and LTV assumption-grid summaries are marked
not applicable to survival case. Percentiles summarize uniformly sampled
scenario inputs; they are not a probability forecast, confidence interval, or
probability of enactment. Annual fan-chart rows are conditional on each onset
year and survival case, with uncertainty only over the discrete credit-share
and outstanding-balance assumptions.

The inspection-first sensitivity defers age-based retirement by zero, one, or
two years after a selected policy-onset year. This brackets transition timing
only; it does not estimate roadworthiness inspection failures or withdrawals.
The endpoint check tests whether a strict age-15 cutoff would exclude the last
ICE registration cohort by 2050 if ICE registrations cease by 2035. It does not
reconstruct annual sales, fleet totals, or the full EPRA Table 6-2 projection.

## 3. Results

### 3.1 Forced retirements

| 2030 onset case | 2030 onset backlog | Cumulative forced retirements, 2030–2035 |
|---|---:|---:|
| Central Weibull | 182,900 | 427,842 |
| Low-survival Weibull (`T = 10`) | 115,879 | 281,573 |
| Fixed 13-year life | 0 | 0 |

The onset backlog varies with the assumed survival curve. The pre-2010 cohort omission makes the Weibull onset backlogs lower bounds conditional on the survival assumptions.

The central 2030 schedule counts 182,900 retirements in 2030, then 31,073 in 2031, 47,246 in 2032, 42,567 in 2033, 57,856 in 2034, 66,200 in 2035, and 81,846 in 2036. Annual counts are rounded for display; cumulative totals use unrounded CSV values. Through 2035, the rounded annual counts sum to 427,842 while the unrounded total is approximately 427,840.8; through 2036, the rounded annual counts sum to 509,688 while the unrounded total is 509,687.18. The 2036 estimate is the post-primary-window peak in the modeled schedule.

The fixed-13-year sensitivity is a structural finding, not a low-probability
outcome: under that assumption the proposed 15-year rule binds on zero
motorcycles because modeled survival ends at age 13. The Weibull cases' rule
impact depends on survival beyond the proposed cutoff.

### 3.1.1 Replacement-volume scale

EPRA Table 6-3 projects 209,000 total new two-wheeler registrations and
135,900 new electric two-wheeler registrations in 2030 under its central
market/LT-LEDS trajectory. The 2030 onset backlog of about 182,900 is 87.5%
of the projected total new market and 1.35 times projected electric volume.
These same-year projected denominators are the primary comparison. For scale
only, EPRA Table 4-13 records 152,772 total and 24,260 electric new
registrations in 2025; relative to those actuals, the backlog is 1.20 times
the total market and 7.54 times electric registrations. The annual wave peaks
after the primary 2030–2035 window at about 81,846 in 2036, and cumulative
central retirements reach about 509,688 over 2030–2036.

| Central 2030-onset scenario | Forced retirements | Comparison with total market | Comparison with electric market |
|---|---:|---:|---:|
| 2030 onset backlog | 182,900 | 0.875× of projected 2030 total market | 1.35× projected 2030 E2W |
| 2025 actual scale illustration | 182,900 | 1.20× | 7.54× |
| 2030–2035 cumulative | 427,842 | — | — |
| 2030–2036 cumulative | 509,688 | — | — |

This is a full-replacement hypothetical for communicating volume only. It
does not predict that every rider buys a new motorcycle, or that annual
replacement demand could be met. EPRA Table 6-4 reports approximately 300
charging/swapping points in 2025 and approximately 4,600 swap stations needed
by 2030; the terms "points" and "stations" are different units and these
counts are not directly comparable. Annex A9's pre-enforcement readiness
conditions are therefore important context, not proof of implementation
capacity.
The row-level comparison is in `outputs/replacement_volume_vs_market.csv`.

### 3.2 Collateral value and LTV stress

For a 2030 onset under central survival, the age-12–15 cohort is estimated at approximately 200,158 vehicles. The asking-price sample's KSh 58,500 median (all six usable listings) and KSh 55,000 median (excluding the modified 2014 TVS) are used as sample-anchored sensitivities alongside the KSh 70,000 scenario. The KSh 70,000 assumption is above both medians. At KSh 10,000 assumed scrap value:

| Used-value basis | Assumed used value per bike | Value at risk at KSh 10,000 scrap | Positive-scrap range (KSh 10,000–40,000) | KSh 0 scrap theoretical bound |
|---|---:|---:|---:|---:|
| Sample median excluding modified TVS | KSh 55,000 | KSh 9.01bn | KSh 3.00–9.01bn | KSh 11.01bn |
| Sample median including modified TVS | KSh 58,500 | KSh 9.71bn | KSh 3.70–9.71bn | KSh 11.71bn |
| Existing scenario assumption | KSh 70,000 | KSh 12.01bn | KSh 6.00–12.01bn | KSh 14.01bn |

For comparison, at KSh 70,000 used value the other positive scrap stresses
produce KSh 10.01bn at KSh 20,000 scrap and KSh 6.00bn at KSh 40,000 scrap.

The KSh 0 case is the theoretical maximum within this assumed KSh 70,000
pre-policy value and known cohort: it assumes all road-use value disappears
and no salvage value remains. It is not a plausible scrap quote. The positive
scrap assumptions are also not observed values. This is gross cohort-level
collateral/rider-asset repricing under assumed values; it is not an observed
market revaluation, a loss-given-default estimate, or a lender balance. In
the 60 equally weighted LTV assumption combinations, 48 exceed 100% LTV
before repricing and all 60 are over 100% or have zero collateral value after
the assumed scrap repricing. These are counts of constructed combinations,
not actual-loan prevalence.

### 3.3 Credit-balance scenarios

For the 2030 central onset-year backlog, applying the low aggregate assumptions (5% credit share, KSh 60,000 balance) gives about KSh 549 million of balance associated with retiring vehicles. The high assumptions (15%, KSh 120,000) give about KSh 3.292 billion. Over 2030–2035, applying those same ends of the scenario grid to 427,842 retirements gives approximately KSh 1.284–7.701 billion.

The seeded 10,000-draw outputs report each survival case separately; the
six-year aggregate stranded-balance percentiles are conditional on that
survival case and summarize the discrete onset, credit-share, and balance
assumptions. They are not probability forecasts. The fixed-13-year case is
reported as a separate structural sensitivity. Channel-specific outputs are
separate and non-additive because overlap is not known.

| Survival case | Six-year stranded-balance p05 | p50 | p95 |
|---|---:|---:|---:|
| Central Weibull | KSh 1.284bn | KSh 3.127bn | KSh 7.701bn |
| Low-survival Weibull (`T = 10`) | KSh 0.845bn | KSh 2.037bn | KSh 5.068bn |
| Fixed 13-year life (structural sensitivity) | KSh 0 | KSh 0 | KSh 0 |

The zero fixed-13-year row follows from the model's zero age-15 survivor
assumption; it is not mixed into the Weibull percentiles.

### 3.4 Rider replacement affordability

Across the modelled income grid, monthly net income ranges from KSh 10,000 to KSh 16,940. Replacement costs therefore represent approximately:

- ICE at KSh 130,000: 7.7–13.0 months of modelled net income.
- ICE at KSh 200,000: 11.8–20.0 months.
- Electric at KSh 205,000: 12.1–20.5 months (legacy assumption, superseded
  for current price comparisons).

Sixteen of the 24 equally weighted combinations exceed 12 months: 1/8 for the low ICE price, 7/8 for high ICE, and 8/8 for electric. These figures flag a replacement-affordability question but do not estimate the fraction of riders who could or could not finance a replacement.

### 3.5 Retrieved asking and listed prices

The price snapshot captured six usable Jiji asking listings across three
models and model years 2011–2014 at KSh 45,000, 53,000, 55,000, 62,000,
75,000, and 95,000. The pages
were captured on 16 December 2026; displayed posting labels are retained
separately from capture date. One additional 2012 listing at KSh 54,000 was
excluded because its description ambiguously mentions a second motorcycle.
This remains a small, mutable asking-price sample, not transaction evidence
or an age-price index. The TVS listing states a new 150cc engine on a 125cc
model and is flagged for that mismatch. Across the six usable listings the
median asking price is KSh 58,500; excluding the modified 2014 TVS gives a
KSh 55,000 median. The sample's role is only to check whether the scenario
band is plausible; it is not a market valuation, transaction-price estimate,
or representative price index. The KSh 70,000 scenario is above both sample
medians. Seller-profile tenure labels refer to account age, not listing age.
Car & General product pages captured new TVS HLX prices of KSh
199,500 (150-4G), KSh 204,600 (150 5 Gear), and KSh 207,200 (150X 5G),
inclusive of VAT as displayed. A dealer comparison article also reports KSh
195,960 for the Bajaj Boxer BM 150UG. A separate September 2026 article
reports approximate Roam Air single-battery cash prices of KSh 295,000–350,000;
a specialist newsletter reported KSh 296,000 for the Roam Air Gen 2 in 2025.

Against the same eight constructed monthly-net-income cases, the six usable
used asking prices range from 2.7–9.5 months. The new ICE list-price observations
range from 11.6–20.7 months; seven or eight of the eight income combinations
for each model exceed 12 months. The reported complete-electric-bike prices
range from 17.4–35.0 months, with all eight combinations exceeding 12 months
for each observation. The separate Roam/Fortune Credit offer of KSh 25,000
deposit plus KSh 527 daily for 24 months includes insurance, health cover,
charging access, and motorcycle/battery ownership; it is not treated as a
cash price. All figures need seller confirmation and should not be read as
population-level affordability.

## 4. Interpretation for consultation

The model supports asking for an explicit transition and data plan before an age-based rule is finalized. Consultation should clarify:

1. The vehicle-age definition, the effective date, and treatment of bikes already older than the threshold on that date.
2. Whether compliance is immediate, phased, roadworthiness-first, or linked to a replacement/retirement schedule.
3. Treatment of secondary-market purchases, refinanced vehicles, repossessed units, and loans whose tenor crosses the retirement date.
4. Whether any compensation, buy-back, scrappage, replacement-finance, or targeted rider-support mechanism is contemplated.
5. How lenders, NTSA, EPRA, and other agencies could publish aggregated age, outstanding-balance, resale, deregistration, and scrappage statistics without disclosing borrower data.
6. How electric replacement cost, charging access, repair capacity, battery end-of-life requirements, and rural/low-income rider access will be monitored.

These are questions for the consultation, not conclusions that any one policy instrument is required. This analysis does not assess legality, lender solvency, or the distributional effect by county, gender, income group, or lender.

## 5. Limitations and release gates

The principal limitation is the absence of public lender-level motorcycle age and outstanding-balance distributions. This prevents measurement of actual collateral exposure, mid-tenor balances, loan defaults, or recovery shortfalls. Aggregate credit shares and balance bands are transparent scenario inputs only.

Other important limits are: no pre-2010 registration cohorts (so Weibull
onset-backlog estimates are lower bounds); no behavioural, enforcement, or
new-sales response; no measured roadworthiness failure rate; no observed
age-specific transaction prices or complete-motorcycle scrap prices; only six
usable direct used-bike listings that serve only as a band-plausibility check,
not a representative sample; a survey-based rider income reference rather than a
nationally representative distribution; and no full reproduction of EPRA
Table 6-2's 2050 fleet projection. The model does not reconstruct the forward
ICE sales path or electric-fleet denominator.

No public source retrieved provides a lender's motorcycle age and
outstanding-balance distribution. Therefore lender-level stranded balances
cannot be measured from these sources; they must remain scenario-bounded and
must not be presented as institution-specific exposure or solvency findings.

The endpoint-only strict-cutoff consistency check is now generated in
`outputs/2050_endpoint_check.csv`: a last ICE cohort no later than 2035 is at
least age 15 in 2050 and cannot remain under a strict rule with no exemptions.
This confirms only the age-threshold implication; it does not reproduce the
EPRA projection.

The author completed a self-review of the model, generated outputs, framing,
and provenance before preparing this release candidate. An optional first-
party electric-bike cash quote is not a release gate. The six-listing sample
is used only to check band plausibility. Extracts for Jiji listings and EPRA
market baselines are retained and hashed under `data/snapshots/`. Two source
retrievals failed; for response bodies not retained locally, a hash attests
only to the response observed on the capture date and is not independently
re-verifiable. The manifest distinguishes retained-extract hashes from
response-body hashes. Scenario envelopes are not lender assessments.

## 6. Reproducibility

From the project root, run:

```powershell
python -m unittest discover -s tests -t .
python run_analysis.py
```

The analysis uses the Python standard library. `python run_analysis.py`
generates the numerical tables and five SVG figures in `outputs/`. Input
classifications and model conventions are recorded in
`data/scenario_parameters.csv`; sources and reconciliation notes are in
`SOURCES.md` and `data/`. The `outputs/data_dictionary.csv` documents every
input and output CSV column. `outputs/release_number_audit.csv` maps numerical
claims in the executive summary and consultation brief to the regenerated
output fields, filters, and calculations. Render the release PDF with
`python tools/render_report_pdf.py` when the optional ReportLab package is
available.

### Source references

- `EPRA_PSSR_2026`: registration cohorts (Table 4-1), operating fleet (Table
  4-18), survival parameters (Annex A2/A4-3), retirement recommendation
  (Recommendation 10.3(c)), policy projection context (Table 6-2), projected
  2030 market denominators (Table 6-3), 2025 registration baselines (Table
  4-13), policy instruments (Table 5-1),
  infrastructure readiness context (Table 6-4), Nepal precedent (§5.4.3),
  and readiness gate (Annex A9).
- `MOGO_TERMS`: advertised 52–78 week term range; used only for the separate
  tenor-timing sensitivity, not as a lender-wide loan distribution.
- `VIFFA_BODA_BOOM`: survey-based rider economics context; the survey's
  sampling and self-report limitations are retained.
- `JIJI_2012_BOXER` and `JIJI_USED_AGE_BAND_2026`: six usable asking-price
  observations across three models, plus one ambiguous excluded listing;
  details and privacy-minimized extracts are in `data/snapshots/`. These are
  only a plausibility check for scenario bands, not valuation or
  transaction-price evidence.
- `CARGEN_HLX_PRICE_LIST`: dealer product prices for current TVS HLX variants,
  captured 16 December 2026; mutable and subject to confirmation.
- `XTRA_ROAM_PRICE_2026` and `MOBILITY_RISING_EV_PRICE`: secondary complete-bike
  electric price references with configuration and source-quality caveats.
- `ROAM_FORTUNE_CREDIT_2025`: a bundled finance offer, not an electric-bike
  cash-price observation.
- `KRA_VAT_ACT_2026` and EPRA's PSSR: conflicting tax descriptions are
  documented in `SOURCES.md`; tax treatment is not used as a model input.

The source IDs, public URLs, dates, and retrieval notes are recorded in
`data/source_register.csv`; structured observations and known contradictions
are recorded in `data/external_observations.csv` and `SOURCES.md`.

Class A in the manifest means a retained extract plus its hash, which a third
party can re-verify. Class B means a response-body hash where the body was not
retained; it attests only that the response was observed on the capture date
and cannot be re-verified from this repository. Local project-input checksums
are classified separately.
