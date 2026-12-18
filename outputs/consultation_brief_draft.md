# Superseded pre-redesign draft

The release-candidate brief is [consultation_brief.md](consultation_brief.md).
This earlier working draft is retained for reference and is not the PDF source.

# Consultation brief: motorcycle retirement, collateral, and rider transition

**Independent consultation brief — release candidate; not an institution-level credit assessment**  
**Author:** John Apollos Olal Onyango (BSc Data Science & Analytics, JKUAT SCIT; affiliation is biographical only)

## Why this issue needs consultation

EPRA's 10 December 2026 supply-side report recommends periodic roadworthiness
inspection and a 15-year motorcycle retirement rule. The recommendation does
not specify an effective date or a compensation mechanism. The report's fleet
and emissions modelling does not quantify loan balances secured on motorcycles
that may lose legal road-use value.

Kenya's motorcycle market includes asset finance, secondary-market purchases,
refinancing, and repossessed-unit resale. Public information reviewed for this
study does not disclose the age and outstanding-balance distribution of
lenders' motorcycle books. Institution-specific exposure therefore cannot be
measured from the available public evidence.

## What the first-pass model indicates

- The EPRA-based central model reproduces the 2025 operating ICE motorcycle
  fleet to within one vehicle before rounding.
- Under a conditional 2030 rule onset, the central Weibull case estimates
  about 182,900 forced retirements in year one: 87.5% of EPRA's projected
  209,000 total new two-wheeler registrations in 2030 and 1.35 times its
  projected 135,900 new electric registrations that year (Table 6-3). The
  like-for-like comparison is a full-replacement hypothetical, not a forecast
  of purchases. For scale only, the backlog is 1.20 times the 2025 total new
  market and 7.54 times 2025 new electric registrations. Omitted pre-2010
  registrations make the Weibull onset backlog a lower bound conditional on
  the survival model.
- The central wave peaks after the primary 2030–2035 window: annual
  retirements reach about 81,846 in 2036. Cumulative central retirements are
  about 427,842 through 2035 and 509,688 through 2036 (unrounded totals:
  about 427,840.8 and 509,687.18; cumulative calculations use unrounded
  model values).
- The estimated 2030 central age-12–15 cohort is about 200,158 bikes. At an
  sample-anchored KSh 58,500 used value (median across six listings) and
  KSh 10,000 scrap assumption, gross value at risk is about KSh 9.71 billion;
  using KSh 55,000 (median excluding the modified 2014 TVS) gives KSh 9.01
  billion. The existing KSh 70,000 assumption is above both observed medians
  and gives KSh 12.01 billion at the same scrap input. KSh 0 scrap is a
  theoretical total-loss bound, not a plausible scrap quote.
- Applying assumed credit shares and balances to the 2030 central onset
  backlog gives a scenario envelope of about KSh 549 million–3.292 billion.
  This is not a measured lender exposure or a loss estimate.
- The legacy replacement-price grid implies about 7.7–20.5 months of scenario
  net income. The KSh 205,000 electric-bike input is superseded for current
  price comparisons and retained only for traceability. The grid is not a
  rider-population affordability survey.
- A separate 16 December price snapshot found six usable used-bike asking
  listings across three models, spanning 2011–2014 at KSh 45,000–95,000;
  one additional ambiguous listing was excluded. Current new-ICE dealer listings are around
  KSh 199,500–207,200, and secondary reports of complete electric bikes at
  KSh 295,000–350,000. Against the same income assumptions, those ranges
  represent 2.7–9.5 months across all six used listings (2.7–7.5 excluding
  the modified unit), 11.6–20.7 months for new ICE, and 17.4–35.0 months for
  reported electric bikes. The used
  sample's role is only a plausibility check for scenario bands, not a market
  valuation or transaction-price estimate; the electric prices are secondary
  references, not verified current quotes.
- An endpoint-only check finds that a strict 15-year rule would exclude a last
  ICE cohort registered in 2035 by 2050. This does not reproduce EPRA's full
  fleet projection. A separate 0/1/2-year inspection-first transition
  sensitivity defers age-based retirement but does not estimate inspection
  failures.

The fixed-13-year EPRA sensitivity produces zero age-15 retirements by
construction: the rule binds on nothing under that structural assumption.
The Weibull cases' modeled impact depends on survival beyond age 15. This is
not a zero-impact forecast or probability-weighted result. Results
depend strongly on survival, onset date, resale value, credit penetration, and
loan-balance assumptions. Full definitions and scenario tables are in
`technical_report_draft.md` and the accompanying CSV outputs.

## Policy-design distinction

Sales mandates and performance standards affect the inflow of new vehicles;
an age-based retirement rule acts on the existing fleet and may extinguish
collateral value. EPRA's Table 5-1 compares these supply-side instruments.
Section 5.4.3 describes Nepal's 2001 blanket closure of new three-wheeler
registrations, which also blocked electric three-wheelers; this is a design
caution, not a directly equivalent retirement-policy precedent. EPRA Table
6-4's approximate 300 charging/swapping points in 2025 and 4,600 swap stations
needed by 2030 use different units and should not be compared as like-for-like
counts. Annex A9 sets out readiness conditions before enforcement.

## Questions for policymakers and stakeholders

1. What date defines the age of a motorcycle, and what is the proposed
   effective date?
2. How will motorcycles already beyond the threshold on the effective date be
   treated?
3. Is implementation intended to be immediate, phased, or preceded by
   roadworthiness enforcement?
4. What transition treatment applies to financed, refinanced, repossessed, and
   second-hand motorcycles?
5. Is any buy-back, scrappage, compensation, replacement-finance, or targeted
   rider-support option under consideration?
6. Which public agencies will publish annual aggregate data on registrations,
   vehicle age, outstanding finance, resale prices, deregistration, and
   scrappage?
7. How will replacement affordability, charging access, battery end-of-life,
   repair skills, and geographic access be assessed?

## Evidence needed before impact estimates can be considered lender-specific

- Aggregated loan counts and balances by motorcycle age, origination channel,
  remaining tenor, and repayment status.
- Observed repossession recovery and resale prices by vehicle age, condition,
  make/model, and region.
- Used-bike transaction prices and a current first-party electric-bike cash
  quote; the six asking listings only check scenario-band plausibility and
  cannot support a market valuation.
- Transaction prices and verified replacement costs, including comparable
  electric motorcycles.
- A transparent rule timeline, enforcement design, exemptions, and
  compensation/transition parameters.
- Rider income and work-cost data that distinguish gross receipts, fuel or
  charging, maintenance, debt service, and net take-home income.

This brief is a consultation input, not a solvency assessment, a prediction of
policy enactment, or a recommendation about any named lender.

> This is independent research by the author. It is not a supervised academic output and has not been reviewed or endorsed by any university, lender, regulator or employer. Comments and corrections are welcome and will be incorporated in versioned releases.
