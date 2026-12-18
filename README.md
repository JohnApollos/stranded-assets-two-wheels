# Stranded Assets on Two Wheels

**Independent research by John Apollos Olal Onyango.**

> This is independent research by the author. It is not a supervised academic output and has not been reviewed or endorsed by any university, lender, regulator or employer. Comments and corrections are welcome and will be incorporated in versioned releases.

This repository contains a reproducible cohort-survival model and a
scenario-bounded first-pass exposure analysis for the proposed 15-year
motorcycle retirement rule. It reproduces EPRA's 2025 operating ICE
two-wheeler fleet, estimates retirement volumes under three survival cases,
and produces explicitly assumption-based credit, residual-value, LTV, and
rider-affordability outputs. It does not measure a lender's actual exposure.

External public sources and a dated public asking/list-price snapshot have
also been retrieved and recorded in
[`SOURCES.md`](SOURCES.md), with structured observations in
`data/external_observations.csv` and
`data/market_price_observations.csv`. A KNBS-versus-EPRA registration comparison
is kept separately in `data/knbs_epra_registration_comparison.csv`; the two
series are not interchangeable without resolving their scope differences.
The 2025 actual and EPRA-projected 2030 market baselines and privacy-minimized
source extracts are in `data/policy_market_baselines.csv` and `data/snapshots/`.
Six used-bike asking prices are verified across three models and model years
2011–2014. They are used only to check scenario-band plausibility; the sample
does not support a market valuation or transaction-price estimate.
Generated tables, figures, and report exports belong in `outputs/`.

## Run

Requires Python 3.11 or later for the model; it has no third-party
dependencies. PDF rendering also requires Pandoc, XeLaTeX, ReportLab and
`svglib` for vector conversion of the project SVG figures.

```powershell
python -m unittest discover -s tests -t .
python run_analysis.py
```

`python run_analysis.py` validates the 2025 central fleet and generates all
scenario tables, the endpoint and inspection-first sensitivities, five
dependency-free SVG charts, and the 10,000-draw Monte Carlo outputs. The Monte
Carlo summary is conditional on survival case; the fixed-13-year sensitivity
is a separate structural case, not a probability-weighted draw.
`python stranded_assets.py` independently writes
`outputs/forced_retirement_scenarios.csv`. Both commands use only the Python
standard library.

Render the 12–14 page report and separate two-page consultation brief with
`python tools/render_report_pdf.py`. The outputs are
`outputs/stranded-assets-two-wheels_v1.0_2026-12.pdf` and
`outputs/consultation-brief_v1.0_2026-12.pdf`. The column-level data
dictionary and number-to-output audit are `outputs/data_dictionary.csv` and
`outputs/release_number_audit.csv`.

## Inputs and source

`data/ice_registrations.csv` contains the annual ICE two-wheeler registrations
from EPRA, *Report on Promotion of Supply-Side Regulatory Measures for
Electric Two- and Three-Wheelers* (10 December 2026), Table 4-1:

| Input | Value | EPRA reference |
|---|---:|---|
| Registration cohorts | 2010–2025; 2,464,990 total | Table 4-1 |
| Weibull shape, `b` | 1.27 | Annex A2; Section 3.7 |
| Weibull scale, `T` | 12.33 years | Annex A2; Section 3.7 |
| Published 2025 operating ICE 2W fleet | 1,516,677 | Table 4-18; Annex A4-2 |

Survival is calculated as `S(a) = exp(-((a / T) ** b))`, where `a` is age in
years. Operating fleet for year `t` is the sum of registrations by cohort
multiplied by the cohort's survival probability at age `t - registration_year`.
The 2025 calculation returns approximately 1,516,677.32, within 0.5 vehicle
of EPRA's rounded estimate and well inside the proposed ±2% validation gate.

## Retirement accounting

The onset year counts surviving vehicles in all available cohorts whose
calendar-year age is at least 15. Each subsequent year counts only the cohort
that newly reaches age 15. This prevents the onset backlog from being counted
again in every later year. Registration years not present in the input are not
imputed; projections beyond the available cohorts raise an error.

The onset-year central estimates match the proposal's indicative calculations:

| Rule onset | Estimated surviving vehicles already age 15+ |
|---:|---:|
| 2028 | 124,973 |
| 2030 | 182,900 |
| 2032 | 220,730 |

These are deterministic cohort estimates, not observed scrappage counts. They
use only the 2010–2025 registrations reported in Table 4-1; for Weibull cases,
the omitted pre-2010 cohorts make the reported onset backlog a lower bound
conditional on the survival model. No behavioural response, enforcement ramp,
or credit-book data are added. The calendar-year age convention is
`age = assessment_year - registration_year`.

The retirement output extends through 2036, using the available 2021 cohort.
For a 2030 onset, central-case estimates are 182,900 in the onset year, then
31,073, 47,246, 42,567, 57,856, 66,200, and 81,846 in 2031–2036. This is
about 87.5% of EPRA's projected total 2030 new-bike market and 1.35 times its
projected electric volume. Cumulative central retirements are 427,842 through
2035 and 509,688 through 2036; 2036 is the post-primary-window annual peak.
These cumulative values sum rounded annual counts; exact cumulative values
are 427,840.8 and 509,687.18, respectively.
The low-survival Weibull case uses `T = 10` years and yields lower age-15
survivor counts. The fixed-13-year case sets survival to zero at age 13 and
above; its zero retirements at age 15 mean vehicles are assumed to leave
service before reaching the proposed rule threshold, not that no vehicles
would otherwise retire.

The central 2025 fleet validation passes. `run_analysis.py` generates
`outputs/2050_endpoint_check.csv`, a limited check of whether a strict
15-year cutoff would exclude the last ICE cohorts by 2050. The project does
not reproduce the full EPRA Table 6-2 projection: its forward sales path,
electric-sales denominator, and rule-application projection are not encoded.

## Scope and limitations

See `data/scenario_parameters.csv` for each scenario input and its status.
The model does not measure lender exposure, solvency, actual loan balances,
used-bike transaction prices, or population-wide rider affordability. Credit
penetration and outstanding balances are bounded scenarios because public
sources do not disclose loan-book age/balance profiles. The three credit
channels are reported separately and are not additive; the aggregate
5–15% credit-share envelope is a separate scenario. Channel C's tenor-to-life
ratio assumes uniform loan origination across a 15-year vehicle life and is
particularly assumption-sensitive.

Residual-value losses use assumed used and scrap-price bands, not a measured
price index. The six-listing sample provides only a plausibility check for
scenario bands; its medians are used as sensitivities, not market valuations.
LTV combinations are stress scenarios, not a share of actual loans. Rider
income inputs come from surveys and model conventions, not a nationally
representative income distribution. The Monte Carlo uses seeded, uniformly
selected discrete scenarios; percentiles describe that constructed envelope,
not probabilities of enactment or forecasts.

The national Weibull curve does not separately model commercial and private
motorcycles. The 15-year rule's effective date and implementation details are
not specified in the recommendation; onset years are conditional scenarios.
No behavioural response or roadworthiness failure rate is modeled. The
inspection-first sensitivity is a transparent 0/1/2-year deferral of the
age-based rule; it does not estimate inspection failures or withdrawals. The
onset-year backlog uses only registration cohorts available in EPRA's
2010–2025 series.

The 2050 endpoint check tests only whether a strict 15-year cutoff would
exclude the last ICE cohort if new ICE registrations cease by 2035. It does
not reproduce EPRA Table 6-2's annual sales path, surviving fleet totals, or
electric-fleet denominator.

The annual fan chart is stratified by each onset year and survival case; within
each stratum it samples aggregate credit shares and outstanding-balance bands
with equal discrete draw probabilities. Its annual quantiles are descriptive
scenario envelopes, not policy probabilities or predictive confidence
intervals. The affordability and LTV summary tables likewise report shares of
equally weighted constructed combinations, not shares of riders or actual
loans.

The checksum register in `outputs/source_hash_manifest.csv` is maintained
separately from `run_analysis.py`. Class A hashes cover retained,
privacy-minimized extracts and are re-verifiable; Class B hashes cover
response bodies that were not retained and attest only to what was observed
on the capture date. Local project-input checksums are classified separately.

The fixed-13-year sensitivity implies zero age-15 retirements by construction;
this is not a zero-impact forecast. No public source retrieved provides a
lender's motorcycle age and outstanding-balance distribution, so lender-level
stranded balances cannot be measured from these sources and remain scenario-
bounded, not institution-specific exposure or solvency findings.

Code is licensed under MIT; original report text and derived project outputs
are licensed under CC BY 4.0. Full license texts are in `LICENSE-MIT` and
`LICENSE-CC-BY-4.0`; `LICENSE` explains their scope.

## External data warning

The public sources establish useful terms, context and rider-economics
scenarios, but they do not disclose the age and outstanding-balance
distribution of lender motorcycle books. Several proposal claims are
secondary-source-only or disputed; see [`SOURCES.md`](SOURCES.md) before using
any external observation in an exposure calculation.
