---
title: "Consultation brief: motorcycle retirement, collateral and rider transition"
author: "John Apollos Olal Onyango"
date: "December 2026"
subject: "Consultation input on Kenya's proposed 15-year motorcycle retirement rule"
keywords:
  - Kenya
  - motorcycle retirement
  - asset finance
  - rider transition
---

\pdfbookmark[1]{Consultation brief}{consultation-brief}
\section*{Consultation brief}

**Stranded Assets on Two Wheels**  
Independent working paper \textperiodcentered\ Version 1.0 \textperiodcentered\ December 2026  
John Apollos Olal Onyango \textperiodcentered\ BSc Data Science \& Analytics candidate, JKUAT SCIT (biographical affiliation only)

This is independent research by the author and has not been reviewed or endorsed by any university, lender, regulator or employer. Comments and corrections are welcome and will be incorporated in versioned releases.

# Why consultation is timely

EPRA's 10 December 2026 supply-side report recommends periodic roadworthiness inspection and a 15-year motorcycle retirement rule. The recommendation states no effective date or compensation mechanism. Its fleet and emissions modelling does not quantify loan balances secured on motorcycles that may lose legal road-use value.

Kenya's motorcycle market includes asset finance, second-hand purchases, refinancing and resale of repossessed units. Public sources reviewed do not disclose the age and outstanding-balance distribution of lenders' motorcycle books. Institution-specific exposure therefore cannot be measured from available public evidence.

# What the first-pass model indicates

**Table 1. Selected results and evidence status**

| Result | Estimate | Status |
|---|---:|---|
| 2030 conditional onset backlog | 182,900 motorcycles | Cohort-derived scenario |
| Backlog / projected 2030 total new market | 87.5% | EPRA projection ratio; not capacity |
| Backlog / projected 2030 electric registrations | 1.35x | EPRA projection ratio; not a purchase forecast |
| 2030 age-12–15 surviving cohort | 200,158 motorcycles | Central Weibull scenario |
| 2030 onset-year credit balance envelope | KSh 549m–3.292bn | Assumed credit share and balances; not lender exposure |

Source: `outputs/release_number_audit.csv`. Definitions and full sensitivities: Annexes A–B of the report.

- The central 2030 backlog is 87.5% of EPRA's projected 209,000 total new two-wheeler registrations and 1.35 times projected electric registrations of 135,900. Full replacement is a scale illustration, not a forecast of purchases or capacity. Omitted pre-2010 registrations make the Weibull backlog a lower bound conditional on the survival model.
- The central annual wave reaches about 81,846 in 2036. Cumulative retirements are 427,842 through 2035 and 509,688 through 2036 using rounded annual display; cumulative totals are calculated from unrounded values.
- At sample-anchored used values of KSh 55,000–58,500 and assumed KSh 10,000 scrap value, gross value at risk for the estimated cohort is KSh 9.01–9.71 billion. The six asking listings are plausibility checks only, not market valuations.
- The fixed-13-year sensitivity yields zero age-15 retirements by construction. It is a structural contrast, not a probability-weighted no-impact result.

# Questions for policymakers and stakeholders

1. What record defines a motorcycle's age, and what is the proposed effective date?
2. How will motorcycles already beyond the threshold on that date be treated?
3. Will implementation be immediate, phased, inspection-first or linked to a replacement schedule?
4. What transition treatment applies to financed, refinanced, repossessed and second-hand motorcycles?
5. Are buy-back, scrappage, compensation, replacement-finance or targeted rider-support options under consideration?
6. Which agencies will publish annual aggregate vehicle-age, outstanding-finance, resale, deregistration and scrappage data?
7. How will replacement affordability, charging access, repair capacity, battery end-of-life and rural access be monitored?

# Evidence needed before lender-level estimates

- Loan counts and balances by vehicle age, origination channel, remaining tenor and repayment status.
- Repossession recovery and resale prices by vehicle age, condition, model and region.
- Transaction prices, rather than asking prices, and a current first-party electric-bike cash quote for comparable configurations.
- A transparent rule timeline, enforcement design, exemptions and transition or compensation parameters.
- Rider-income and operating-cost data that distinguish gross receipts, energy/fuel, maintenance, debt service and net take-home income.

These are requests for evidence, not recommendations about any named lender or policy instrument. The model does not assess legality, lender solvency or the distribution of impacts by county, gender or income group. Scenario results are not predictions of policy enactment, actual defaults or purchase behaviour.

**Full report:** `outputs/stranded-assets-two-wheels_v1.0_2026-12.pdf`  
**Reproducible outputs and provenance:** `outputs/README.md`, `outputs/release_number_audit.csv` and `SOURCES.md`  
**DOI:** [10.5281/zenodo.25373028](https://doi.org/10.5281/zenodo.25373028)  
**Code and data:** [public GitHub repository](https://github.com/JohnApollos/stranded-assets-two-wheels) · **Contact:** [johnapollosolal@gmail.com](mailto:johnapollosolal@gmail.com)
