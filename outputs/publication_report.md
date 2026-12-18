---
title: "Stranded Assets on Two Wheels"
subtitle: "Modelling asset-finance collateral exposure to Kenya's proposed 15-year motorcycle retirement rule"
author: "John Apollos Olal Onyango"
date: "December 2026"
subject: "Independent scenario analysis of Kenya's proposed motorcycle retirement rule"
keywords:
  - Kenya
  - motorcycle retirement
  - asset finance
  - collateral
  - residual value
  - scenario analysis
---

\begin{titlepage}
\thispagestyle{fancy}
\vspace*{2.6cm}
\begin{center}
{\sffamily\bfseries\LARGE STRANDED ASSETS ON TWO WHEELS\par}
\vspace{0.7cm}
{\sffamily\large Modelling asset-finance collateral exposure to Kenya's proposed\\
15-year motorcycle retirement rule\par}
\vspace{1.8cm}
{\Large John Apollos Olal Onyango\par}
\vspace{0.25cm}
{\small ORCID: \href{https://orcid.org/0009-0009-5664-0465}{0009-0009-5664-0465}\par}
\vspace{0.35cm}
{\small BSc Data Science \& Analytics candidate, JKUAT SCIT\par}
\vspace{1.2cm}
{\small Independent working paper · Version 1.0 · December 2026\par}
\vspace{0.45cm}
{\small DOI: \href{https://doi.org/10.5281/zenodo.25373028}{10.5281/zenodo.25373028}\par}
{\small Code and data:\\
\url{https://github.com/JohnApollos/stranded-assets-two-wheels}\par}
{\small Contact: \href{mailto:johnapollosolal@gmail.com}{johnapollosolal@gmail.com}\par}
\vspace{1.1cm}
\begin{minipage}{0.84\textwidth}
\small
This is independent research by the author and has not been reviewed or endorsed by any university, lender, regulator or employer. Comments and corrections are welcome and will be incorporated in versioned releases.
\end{minipage}
\vspace{0.8cm}

{\small Text: CC BY 4.0 · Code: MIT\par}
\end{center}
\end{titlepage}

\setcounter{page}{2}
\newpage
\pdfbookmark[1]{Abstract}{abstract}
\section*{Abstract}

On 10 December 2026, Kenya's Energy and Petroleum Regulatory Authority (EPRA) recommended periodic roadworthiness inspection and a 15-year motorcycle retirement rule. The recommendation states no effective date or compensation mechanism, and EPRA's fleet and emissions modelling does not quantify loan-book exposure. This paper estimates potential effects on financed motorcycles, collateral values and rider replacement affordability using registration cohorts, EPRA survival parameters, published market projections, six used-bike listings and explicit credit/value scenarios. Under the central survival case, a conditional 2030 onset produces 182,900 first-year retirements, equivalent to 87.5% of EPRA's projected 2030 total new two-wheeler registrations and 1.35 times projected electric registrations. The estimated 2030 age-12–15 survivor cohort is 200,158. At sample-anchored used values of KSh 55,000–58,500 and assumed KSh 10,000 scrap value, gross cohort value at risk is KSh 9.01–9.71 billion. Assumed credit shares of 5–15% and balances of KSh 60,000–120,000 yield a 2030 onset-year balance envelope of KSh 549 million–3.292 billion. These are scenario results, not measured lender exposures, default losses or solvency findings. The central 2030–2035 retirement total is 427,842, with cumulative counts computed before rounding. Six asking listings are plausibility checks, not market valuations. No public source provides lender motorcycle-age and outstanding-balance distributions; lender-level balances therefore cannot be measured. Results inform consultation on transition timing, treatment of financed and second-hand bikes, and public monitoring data.

**Keywords:** Kenya; motorcycle retirement; asset finance; collateral; residual value; scenario analysis.

\begin{center}
\fbox{\begin{minipage}{0.92\linewidth}
\textbf{How to cite}\\
Onyango, J. A. O. (2026). \textit{Stranded assets on two wheels: Modelling asset-finance collateral exposure to Kenya's proposed 15-year motorcycle retirement rule} (Version 1.0). Independent working paper. \href{https://doi.org/10.5281/zenodo.25373028}{https://doi.org/10.5281/zenodo.25373028}.
\end{minipage}}
\end{center}

\newpage
\pdfbookmark[1]{Executive summary}{executive-summary}
\section*{Executive summary}

EPRA's supply-side report recommends inspection and retirement at 15 years but gives no effective date or compensation mechanism. This paper models onset years 2028, 2030 and 2032 as conditional scenarios. It asks how a rule could strand collateral, reprice residual values and affect replacement affordability; it does not assess any institution's solvency.

The central Weibull model reproduces EPRA's rounded 2025 operating ICE two-wheeler fleet of 1,516,677 to less than one vehicle before rounding. A conditional 2030 onset gives a 182,900-bike first-year backlog. That equals 87.5% of EPRA's projected 2030 total new market and 1.35 times projected electric registrations. This is a hypothetical full-replacement comparison, not a purchase forecast or estimate of capacity. The central annual wave reaches 81,846 in 2036; cumulative retirements are 427,842 through 2035 and 509,688 through 2036 when displayed counts are rounded.

The 2030 central estimate for surviving motorcycles aged 12–15 is 200,158. At sample-anchored used values of KSh 55,000 and KSh 58,500 and assumed KSh 10,000 scrap value, gross value at risk is KSh 9.01 billion and KSh 9.71 billion, respectively. These asking-price medians are plausibility anchors only. The KSh 70,000 scenario is above both sample medians and gives KSh 12.01 billion at the same scrap assumption.

**Table 1. Headline results and epistemic status**

| Headline result | Estimate | Epistemic status |
|---|---:|---|
| 2030 central onset backlog | 182,900 motorcycles | Cohort-derived estimate; conditional onset and survival scenario |
| Backlog / projected 2030 total new market | 87.5% | Scenario ratio using EPRA projection; not replacement capacity |
| 2030 age-12–15 surviving cohort | 200,158 motorcycles | Cohort-derived estimate under central Weibull survival |
| Value at risk, KSh 58,500 used / KSh 10,000 scrap | KSh 9.71 billion | Assumption band anchored to asking-price sample |
| 2030 onset-year credit balance envelope | KSh 549 million–3.292 billion | Scenario envelope; not lender exposure |
| LTV combinations over 100% pre / post repricing | 48/60 / 60/60 | Equally weighted constructed combinations; not actual-loan prevalence |

Source: `outputs/release_number_audit.csv`; underlying fields and filters are identified there.

The credit envelope applies assumed credit shares of 5–15% and balances of KSh 60,000–120,000. It is not calibrated to a lender. The model's fixed-13-year sensitivity yields zero age-15 retirements by construction; it is a structural contrast, not a probability that the policy has no effect. The core limitation is the absence of public lender motorcycle-age and outstanding-balance distributions. Consultation should clarify the age definition, effective date, transition treatment for financed and second-hand bikes, and public data needed for a lender-specific assessment.

\newpage
# Policy question and evidence base

The proposal is a prospective regulatory recommendation, not an enacted effective-date rule in the materials reviewed. EPRA Recommendation 10.3(c) proposes periodic roadworthiness inspection and a 15-year retirement rule. The report's Table 6-2 models the rule from 2030 in its fleet projections, but the recommendation itself does not state an implementation date or compensation mechanism. This analysis therefore treats 2028, 2030 and 2032 as conditional onset scenarios rather than policy forecasts.

The policy question is distinct from an electric-sales mandate. Sales standards act on new inflows; an age-based retirement rule acts on vehicles already in service and may extinguish lawful road-use value. For a financed motorcycle, that value can affect collateral coverage, repossession recovery and refinancing options. Secondary-market purchases and resale of repossessed units can carry credit beyond the original first-owner loan. EPRA itself describes reduced asset financing, refinancing of repossessed units and secondary-market growth during the 2022–2024 ICE market contraction.

The cohort input contains 2,464,990 ICE motorcycle registrations from 2010 through 2025. EPRA estimates 1,516,677 operating ICE two-wheelers in 2025; the registered 12–15-year age band contains 535,499 entries and the above-15 band 126,675. Registration counts are not current active-loan counts. EPRA notes limited deregistration and scrappage data and the absence of a statutory age-based end-of-life rule. Those gaps limit any conversion from fleet exposure to lender exposure.

The evidence base combines EPRA registration and survival tables, EPRA's projected 2030 market denominators, published finance terms, public replacement-price observations, and survey-based rider economics. Advertised Mogo terms (52–78 weeks) are used only in a separate tenor-timing sensitivity. Watu's reported 70,000 uncollected logbooks are not treated as live loans: the cited report says they were returned to customers who had repaid. The six usable classified asking prices are not transactions and are used only to check scenario-band plausibility.

EPRA's report refers to an empirical 3.02 L/100 km motorcycle fuel-economy result and a 2.93–3.15 urban/peri-urban range. Stratford and Booysen's exact article is identified by DOI `10.1016/j.aftran.2026.100114`; its fuel-economy measure is citation context only and is not an input to this collateral model.

\newpage
# Methods and scenario design

## Cohort survival and retirement schedule

For registration cohort \(c\) and assessment year \(y\), age is \(a=y-c\). The central survivor estimate is registrations in cohort \(c\) multiplied by the EPRA Weibull survival function:

$$
S(a)=\exp\left[-(a/T)^b\right], \qquad b=1.27,\quad T=12.33.
$$

The onset-year backlog sums surviving vehicles in available cohorts whose calendar-year age is at least 15. In each later year the schedule counts only the newly threshold-crossing cohort, avoiding repeat counting of the onset backlog. The model uses EPRA's lower-survival Weibull sensitivity (\(T=10\)) and deterministic fixed-13-year sensitivity as structural alternatives. The fixed-life case has no age-15 survivors by definition. It is not assigned a probability.

Registration cohorts before 2010 are unavailable and post-2025 registrations are not imputed. The Weibull onset backlog is consequently a lower bound conditional on the specified cohorts and survival model. Fleet calibration checks the 2025 operating ICE two-wheeler count against EPRA's published figure.

## Residual value, LTV and credit balance

For each onset year and survival case, the model counts survivors aged 12–15 and multiplies by used-value scenarios KSh 40,000, 55,000, 58,500, 70,000 and 100,000. The KSh 55,000 and KSh 58,500 inputs are the median asking prices for five listings excluding, and six listings including, a modified 2014 TVS. These are sample anchors, not market valuations. Scrap assumptions are KSh 0, 10,000, 20,000 and 40,000. Positive scrap values are unverified stresses; KSh 0 is a theoretical total-loss-of-road-use-value bound, not a plausible scrap quote. Gross value at risk is cohort count multiplied by the difference between assumed used and scrap values.

LTV comparisons use outstanding-balance scenarios of KSh 60,000, 90,000 and 120,000 against assumed pre-policy used values and post-policy scrap values. A zero collateral denominator is classified as zero remaining collateral and a breach; it is not shown as a finite LTV. The 60 combinations are equally weighted assumption combinations, not actual loans or default probabilities.

The aggregate stranded-balance envelope applies credit shares of 5%, 10% and 15% to forced-retirement counts, then balances of KSh 60,000, 90,000 and 120,000. Secondary-market, refinancing/repossessed-unit and mid-tenor outputs are separate and non-additive because channel overlap is unknown. The mid-tenor sensitivity uses the 52–78-week advertised range divided by a 15-year vehicle life and assumes uniform loan origination across vehicle age. This is an especially uncertain timing proxy, not observed loan seasoning.

\newpage
## Rider affordability and uncertainty

The legacy affordability grid combines daily gross income of KSh 1,000 or KSh 1,100, net-income shares of 50% or 70%, and 20 or 22 operating days per month. It retains historical replacement assumptions of KSh 130,000 and KSh 200,000 for ICE and KSh 205,000 for electric motorcycles. The electric assumption is superseded for current price comparisons and remains only for traceability. The separate dated snapshot applies the same income grid to six used-bike listings, current new-ICE dealer prices and secondary electric-bike price reports. Used-bike asking prices are a small plausibility check; the electric prices are secondary references, not verified current quotes.

The 10,000-draw Monte Carlo output uses a fixed seed and samples discrete scenario inputs. Its percentiles are conditional on each survival case and are not confidence intervals, probability forecasts or probabilities of enactment. Replacement-affordability and LTV grids are independent assumption summaries and are not treated as survival draws. The fixed-13-year case is reported separately as a structural sensitivity.

An inspection-first sensitivity defers age-based retirement by zero, one or two years. It does not estimate inspection failures or withdrawals. The endpoint check tests only whether a strict age-15 cutoff excludes the final ICE cohort by 2050 if ICE registrations end by 2035; it does not reproduce EPRA's full 2050 fleet projection.

**Rounding convention.** Annual counts are rounded for display; cumulative totals are computed from unrounded CSV values. Thus rounded annual counts sum to 427,842 through 2035 and 509,688 through 2036, compared with unrounded cumulative estimates of 427,841.66 and 509,687.18.

\newpage
# Results

## Forced-retirement scenarios

**Table 2. Onset-year backlog by survival case**

| Conditional onset year | Central Weibull | Low-survival Weibull (\(T=10\)) | Fixed 13-year life |
|---:|---:|---:|---:|
| 2028 | 124,973 | 81,035 | 0 |
| 2030 | 182,900 | 115,879 | 0 |
| 2032 | 220,730 | 136,298 | 0 |

Source: `outputs/forced_retirement_scenarios.csv`; onset year, year equal to onset, and survival-case filters. Epistemic status: cohort-derived scenario estimates.

Figure 1 compares annual forced-retirement schedules under the three conditional onset years. In the central 2030-onset schedule, annual counts after the onset backlog are 31,073 in 2031, 47,246 in 2032, 42,567 in 2033, 57,856 in 2034, 66,200 in 2035 and 81,846 in 2036. The post-window peak occurs in 2036. The omitted pre-2010 cohorts make the Weibull onset backlog a lower bound conditional on the survival assumptions. The fixed-13-year case is a structural result: the rule binds on zero vehicles because the assumed fleet has no survivors at age 15.

![Conditional forced-retirement schedules by onset and survival case. Takeaway: onset backlogs and later annual waves vary materially with survival assumptions. Source: outputs/forced_retirement_scenarios.csv.](forced_retirement_scenarios.svg){ width=82% }

## Replacement-market scale and residual values

The central 2030 backlog is 87.5% of EPRA's projected 209,000 total new two-wheeler registrations and 1.35 times its projected 135,900 electric registrations for 2030. These projected-2030 denominators are the primary comparison. The same backlog is 1.20 times total 2025 registrations and 7.54 times 2025 electric registrations, shown only for scale. Every comparison assumes full replacement solely to communicate magnitude; none predicts purchases, demand, or available supply. Figure 2 visualizes the same-year projected-market comparison.

![Central 2030-onset retirements against EPRA's projected new-bike market. Takeaway: the backlog approaches the total projected market and exceeds projected electric registrations. Source: outputs/replacement_volume_vs_market.csv.](replacement_scale_vs_2030_market.svg){ width=74% }

Central 2030 survivors aged 12–15 total 200,158. Table 3 compares sample medians with the KSh 70,000 scenario; Figure 3 spans the used/scrap assumptions. Positive scrap values are stresses, not observed prices.

**Table 3. Selected residual-value scenarios**

| Used-value anchor | Used value | At risk at KSh 10,000 scrap | Positive-scrap range |
|---|---:|---:|---:|
| Median, TVS excluded | KSh 55,000 | KSh 9.01 billion | KSh 3.00–9.01 billion |
| Median, TVS included | KSh 58,500 | KSh 9.71 billion | KSh 3.70–9.71 billion |
| Scenario assumption | KSh 70,000 | KSh 12.01 billion | KSh 6.00–12.01 billion |

Source: `outputs/residual_value_scenarios.csv`; 2030 onset, central survival, ages 12–15. Scenario estimates; zero scrap is excluded from the positive-scrap range.

![Residual-value sensitivity. Takeaway: value at risk depends on both used-value and scrap assumptions. Source: outputs/residual_value_scenarios.csv.](residual_value_sensitivity.svg){ width=72% }

\newpage
## Credit exposure, LTV and replacement affordability

For the central 2030-onset backlog, a 5% credit share and KSh 60,000 balance give KSh 549 million; a 15% share and KSh 120,000 balance give KSh 3.292 billion. Across 2030–2035 the same endpoints give KSh 1.284–7.701 billion. These are scenario bounds, not measured loan balances. Figure 4 shows percentiles conditional on onset and survival; sampled inputs are not empirical probabilities.

Conditional six-year balance percentiles (p05/p50/p95) are KSh 1.284/3.127/7.701 billion for central survival and KSh 0.845/2.037/5.068 billion for low survival. The fixed-13-year values are zero by construction. Source: `outputs/monte_carlo_summary.csv`, measure `six_year_aggregate_stranded_balance_kes`; 10,000 seeded draws, conditional scenario percentiles rather than a forecast.

![Annual stranded-balance fan conditional on onset and survival case. Takeaway: scenario bands quantify assumption sensitivity, not lender-specific exposure. Source: outputs/annual_exposure_fan_chart.csv.](annual_credit_exposure_fan_chart.svg){ width=80% }

Of 60 constructed LTV combinations, 48 exceed 100% before repricing and all 60 are over 100% or have zero collateral afterward; these are not shares of actual loans. Sixteen of 24 legacy affordability combinations exceed 12 months of modelled net income. The dated price grid gives 2.7–9.5 months for the six used listings (2.7–7.5 excluding the modified TVS), 11.6–20.7 months for new ICE and 17.4–35.0 months for reported electric bikes. Figure 5 compares these scenario intervals; listings are not population evidence.

![Price-to-income scenario ranges. Takeaway: used listings are plausibility checks, not valuations. Source: outputs/market_price_affordability.csv.](market_price_affordability.svg){ width=70% }

\newpage
# Interpretation for consultation

The model's most policy-relevant comparison is a scale collision, not a demand forecast: under EPRA's projected 2030 market trajectory, the conditional first-year backlog is 87.5% of total new two-wheeler registrations and 1.35 times projected electric registrations. A forced-retirement date therefore matters independently of the electrification sales path. A long and predictable transition could change age composition, resale values, credit terms and replacement choices before the threshold is reached; this model does not estimate those behavioural responses.

Consultation could clarify:

1. What date defines motorcycle age: first registration, manufacture, first use, or another verifiable record?
2. What is the effective date, and how are motorcycles already beyond the threshold treated?
3. Is implementation immediate, phased, inspection-first, or linked to a replacement schedule?
4. What transition treatment applies to financed, refinanced, repossessed and second-hand motorcycles?
5. Are buy-back, scrappage, compensation, replacement-finance or targeted rider-support options under consideration?
6. Which agencies will publish annual aggregate data on vehicle age, outstanding finance, resale prices, deregistration and scrappage?
7. How will replacement affordability, charging access, repair skills, battery end-of-life and rural access be monitored?

The policy design should distinguish sales requirements from retirement restrictions. EPRA's Table 5-1 compares supply-side instruments; its account of Nepal's 2001 blanket closure of new three-wheeler registrations is a technology-neutral design caution, not a directly equivalent age-retirement precedent. EPRA's approximate 300 charging/swapping points in 2025 and 4,600 swap stations needed in 2030 refer to different units and are not directly comparable.

Before any lender-level estimate, the evidence base would need aggregated loan counts and balances by vehicle age, origination channel, remaining tenor and repayment status; repossession recoveries by age and condition; observed transaction prices; and a transparent rule timeline. Such disclosure can be aggregated without publishing borrower data. Rider-income evidence should separate gross receipts, energy/fuel, maintenance, debt service and take-home income.

This study is consultation input only. It does not determine legal authority, recommend a specific instrument, or assess a named lender.

\newpage
# Limitations and threats to validity

**Binding data constraint.** No public source retrieved provides a lender's motorcycle age and outstanding-balance distribution. Therefore lender-level stranded balances cannot be measured from these sources; they must remain scenario-bounded and must not be presented as institution-specific exposure or solvency findings.

Other material limitations:

- **Cohort coverage:** registration cohorts before 2010 are absent, while post-2025 registrations are not imputed. Weibull onset backlogs are lower bounds conditional on available cohorts and survival assumptions.
- **Survival model:** the Weibull parameters and fixed-life case are adopted from EPRA; the model does not validate survival against longitudinal deregistration data. The fixed-13-year result is structural, not a probability-weighted no-impact outcome.
- **Policy timing and response:** no effective date, enforcement ramp, exemptions or compensation mechanism is specified. The model does not estimate rider, lender, dealer or manufacturer responses.
- **Credit exposure:** credit shares and balances are assumptions, not portfolio observations. Secondary-market, refinancing and tenor channels may overlap and are not additive.
- **Value and recovery:** six asking listings do not establish an age-price curve or transaction price. No representative motorcycle scrap-price series or repossession recovery dataset was found. Positive scrap values are unverified scenarios.
- **Affordability:** daily income, net-income shares and operating days are scenario inputs informed by limited published evidence, not a nationally representative rider budget distribution. Price-to-income months are not loan eligibility or purchase forecasts.
- **Scope of EPRA comparison:** the model does not reconstruct EPRA Table 6-2's full 2050 fleet projection or annual forward sales path. The endpoint check tests only the strict age-cutoff implication.
- **Conditional Monte Carlo:** uniform discrete input sampling is a reproducibility device, not an empirical probability distribution, confidence interval or enactment likelihood.

These limitations mean that headline monetary amounts describe constructed cohort scenarios, not expected losses, lender capital needs or solvency. Results should be updated if public age-specific registration, transaction, loan-balance or recovery data become available.

\newpage
# Reproducibility and references

From the repository root, reproduce the model and render the PDFs with
`python -m unittest discover -s tests -t .`, `python run_analysis.py` and
`python tools/render_report_pdf.py`.

The analysis uses Python's standard library. The publication renderer uses Pandoc, XeLaTeX and `svglib` to convert the project's five SVG figures to vector PDF intermediates; it does not embed third-party PDFs. Outputs, source classifications, parameter values, retrieval notes and claim-to-output mappings are indexed in `outputs/README.md`, `data/source_register.csv`, `data/scenario_parameters.csv` and `outputs/release_number_audit.csv`. The deterministic source extracts and hashes are documented in `SOURCES.md` and `outputs/source_hash_manifest.csv`.

## References

Energy and Petroleum Regulatory Authority (EPRA). (2026, 10 December). *Report on promotion of supply-side regulatory measures for electric two- and three-wheelers*. [Public report](https://www.epra.go.ke/sites/default/files/2026-12/PSSR-Report.pdf). Primary source for registration cohorts, survival parameters, retirement recommendation and projected market denominators.

Onyango, J. A. O. (2026). *Stranded assets on two wheels: Modelling asset-finance collateral exposure to Kenya's proposed 15-year motorcycle retirement rule* (Version 1.0). Independent working paper. [https://doi.org/10.5281/zenodo.25373028](https://doi.org/10.5281/zenodo.25373028).

Stratford, H., & Booysen, M. J. (2026). On-road fuel economy of Nairobi boda-boda motorcycle taxis from fill-to-fill telematics. *African Transport Studies, 4*, 100114. [https://doi.org/10.1016/j.aftran.2026.100114](https://doi.org/10.1016/j.aftran.2026.100114). Citation context only; the reported fuel-economy measure is not a model input. EPRA cites this work in the report text and table notes but does not provide a complete entry in Chapter 11.

Mbutura et al. (2025). *Nairobi Motorcycle Transit Comparison Dataset: Fuel vs. Electric Vehicle Performance Tracking (2023).* Mendeley Data. [https://doi.org/10.17632/nv3rkn24zv.1](https://doi.org/10.17632/nv3rkn24zv.1). Public dataset metadata and CC BY 4.0 status verified; dataset not downloaded or used as a model input.

Viffa Consult. (2025). *Kenya's new boda-boda boom: The case for reforming Kenya's motorcycle taxi industry*. [Report](https://www.viffaconsult.co.ke/wp-content/uploads/2025/05/BODA-BOOM-REPORT-UPDATED-.pdf). Survey-based rider-economics context; sampling and self-report limitations apply.

Kenya Institute for Public Policy Research and Analysis (KIPPRA). (2022, 23 August). *Five strategies to regulate the boda-boda transport subsector in Kenya*. [Article](https://kippra.or.ke/five-strategies-to-regulate-the-boda-boda-transport-subsector-in-kenya/). Historical fuel-spend context only.

Mogo Kenya. (n.d.). *Boda boda financing*. [Product terms](https://www.mogo.co.ke/boda-boda). Advertised 52–78-week terms used only as a timing sensitivity, not a loan-book distribution.

Car & General. (n.d.). *HLX 150-4G, HLX 150 5 Gear and HLX 150X 5G product listings*. [Product pages](https://cargen.com/product/hlx-150-4g/). Dealer list prices captured 16 December 2026; mutable, not transaction prices.

\newpage
# Annex A. Parameter and scenario register

The table distinguishes source parameters from analyst-selected scenario bands. Status labels describe inputs; they do not imply probability.

| Parameter | Values | Classification / interpretation |
|---|---|---|
| Rule-onset years | 2028, 2030, 2032 | Conditional scenario; not an enacted date |
| Retirement age | 15 years | EPRA Recommendation 10.3(c) |
| Weibull shape \(b\) | 1.27 | EPRA central parameter |
| Weibull scale \(T\) | 12.33 years | EPRA central parameter |
| Low-survival Weibull scale | 10 years | EPRA sensitivity |
| Fixed service life | 13 years | EPRA deterministic structural sensitivity |
| Aggregate credit share | 5%, 10%, 15% | Analyst scenario; not observed prevalence |
| Secondary-market channel share | 3%, 6%, 10% | Analyst scenario; may overlap other channels |
| Refinance/repossessed channel share | 2%, 4%, 7% | Analyst scenario; may overlap secondary-market channel |
| Advertised loan term | 52–78 weeks | Mogo product-page range; not lender-wide |
| Outstanding balance | KSh 60,000; 90,000; 120,000 | Analyst scenario; no public age-specific balance data |
| Used value per motorcycle | KSh 40,000; 55,000; 58,500; 70,000; 100,000 | Scenario grid; 55,000/58,500 sample-anchored; 70,000 above both medians |
| Scrap value per motorcycle | KSh 0; 10,000; 20,000; 40,000 | Unverified stresses; zero is theoretical total-loss bound |
| Daily gross income | KSh 1,000; 1,100 | Survey-informed scenario, not population estimate |
| Net-income share | 50%, 70% | Analyst assumption |
| Operating days per month | 20, 22 | Analyst assumption |
| Legacy ICE replacement cost | KSh 130,000; 200,000 | Historical scenario grid; current comparison uses dated listings |
| Legacy electric replacement cost | KSh 205,000 | Superseded for current comparison; retained for traceability |
| Inspection-first grace | 0, 1, 2 years | Timing sensitivity; no failure rate imputed |
| Monte Carlo draws / seed | 10,000 / 20261216 | Reproducibility setting; not a probability forecast |

Source: `data/scenario_parameters.csv`; price anchors additionally use `outputs/used_price_sample_summary.csv`.

\newpage
# Annex B. Output-file index

All paths below are relative to `outputs/`.

**Cohort and market**

- `forced_retirement_scenarios.csv` — annual schedules by onset and survival case.
- `fleet_validation.csv` — 2025 model-to-EPRA fleet check.
- `replacement_volume_vs_market.csv` — projected-2030 primary comparison and 2025 scale context.
- `residual_value_by_cohort.csv` — surviving cohort counts by age.
- `2050_endpoint_check.csv` — strict age-cutoff endpoint consistency check.

**Collateral, credit and affordability**

- `residual_value_scenarios.csv` — gross value-at-risk scenario grid.
- `ltv_scenarios.csv`; `ltv_summary.csv` — constructed pre-/post-repricing LTV combinations.
- `credit_exposure_scenarios.csv` — aggregate and channel-specific balance envelopes.
- `monte_carlo_summary.csv` — conditional discrete-scenario percentiles.
- `annual_exposure_fan_chart.csv` — annual conditional balance bands for Figure 4.
- `affordability_scenarios.csv`; `affordability_summary.csv` — legacy replacement-cost grid.
- `market_price_affordability.csv`; `market_price_affordability_summary.csv` — dated price/income outputs for Figure 5.
- `used_price_sample_summary.csv` — six-listing medians and modified-TVS sensitivity.
- `roadworthiness_first_sensitivity.csv` — zero-, one- and two-year transition deferral.

**Audit, figures and release files**

- `release_number_audit.csv` — headline claim-to-output traceability.
- `source_hash_manifest.csv` — source, extract and project-input checksum classes.
- `forced_retirement_scenarios.svg` — vector Figure 1.
- `replacement_scale_vs_2030_market.svg` — vector Figure 2.
- `residual_value_sensitivity.svg` — vector Figure 3.
- `annual_credit_exposure_fan_chart.svg` — vector Figure 4.
- `market_price_affordability.svg` — vector Figure 5.
- `stranded-assets-two-wheels_v1.0_2026-12.pdf` — fourteen-page report release candidate.
- `consultation-brief_v1.0_2026-12.pdf` — separate two-page consultation brief.

The index covers generated files in `outputs/`; field definitions are in `data_dictionary.csv`. It is not an additional data source.
