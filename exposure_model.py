"""Scenario-bounded residual-value, credit, LTV, and affordability analysis."""

from __future__ import annotations

import csv
import random
from pathlib import Path
from statistics import median
from typing import Iterable, Mapping

from stranded_assets import (
    SURVIVAL_CASES,
    SurvivalCase,
    forced_retirement_schedule,
    survival_probability_for_case,
)


ONSET_YEARS = (2028, 2030, 2032)
RETIREMENT_AGE = 15
VALUE_BANDS_KES = (40_000, 55_000, 58_500, 70_000, 100_000)
SCRAP_VALUE_BANDS_KES = (0, 10_000, 20_000, 40_000)
POSITIVE_SCRAP_VALUE_BANDS_KES = tuple(
    value for value in SCRAP_VALUE_BANDS_KES if value > 0
)
OUTSTANDING_BALANCE_BANDS_KES = (60_000, 90_000, 120_000)
AGGREGATE_CREDIT_SHARES = (0.05, 0.10, 0.15)
CHANNEL_A_SHARES = (0.03, 0.06, 0.10)
CHANNEL_B_SHARES = (0.02, 0.04, 0.07)
LOAN_TENOR_WEEKS = (52, 78)
DAILY_GROSS_INCOME_KES = (1_000, 1_100)
NET_INCOME_SHARES = (0.50, 0.70)
OPERATING_DAYS_PER_MONTH = (20, 22)
REPLACEMENT_COSTS_KES = {
    "ice_low": 130_000,
    "ice_high": 200_000,
    "electric": 205_000,
}
ROADWORTHINESS_GRACE_YEARS = (0, 1, 2)
MARKET_PRICE_OBSERVATIONS_PATH = (
    Path(__file__).parent / "data" / "market_price_observations.csv"
)
POLICY_MARKET_BASELINES_PATH = (
    Path(__file__).parent / "data" / "policy_market_baselines.csv"
)
MONTE_CARLO_ITERATIONS = 10_000
MONTE_CARLO_SEED = 20_261_216


def _survivors_in_age_band(
    cohorts: Mapping[int, int],
    assessment_year: int,
    minimum_age: float,
    maximum_age: float,
    survival_case: SurvivalCase,
) -> tuple[float, list[dict[str, float | int]]]:
    if minimum_age < 0 or maximum_age < minimum_age:
        raise ValueError("Invalid vehicle age band")

    total = 0.0
    details: list[dict[str, float | int]] = []
    for registration_year, registrations in sorted(cohorts.items()):
        age = assessment_year - registration_year
        if minimum_age <= age <= maximum_age:
            survival = survival_probability_for_case(age, survival_case)
            survivors = registrations * survival
            total += survivors
            details.append(
                {
                    "registration_year": registration_year,
                    "age_years": age,
                    "registrations": registrations,
                    "survival_probability": survival,
                    "surviving_vehicles": survivors,
                }
            )
    return total, details


def residual_value_rows(
    cohorts: Mapping[int, int],
) -> tuple[list[dict[str, float | int | str]], list[dict[str, float | int | str]]]:
    """Return age-12–15 cohort detail and gross/net value scenario rows."""
    cohort_rows: list[dict[str, float | int | str]] = []
    scenario_rows: list[dict[str, float | int | str]] = []
    for onset_year in ONSET_YEARS:
        for case in SURVIVAL_CASES:
            survivors, details = _survivors_in_age_band(
                cohorts,
                onset_year,
                12,
                RETIREMENT_AGE,
                case,
            )
            for detail in details:
                cohort_rows.append(
                    {"onset_year": onset_year, "survival_case": case, **detail}
                )
            for used_value in VALUE_BANDS_KES:
                for scrap_value in SCRAP_VALUE_BANDS_KES:
                    pre_policy_value = survivors * used_value
                    post_policy_value = survivors * min(used_value, scrap_value)
                    scenario_rows.append(
                        {
                            "onset_year": onset_year,
                            "survival_case": case,
                            "surviving_age_12_to_15_vehicles": survivors,
                            "used_value_per_vehicle_kes": used_value,
                            "scrap_value_per_vehicle_kes": scrap_value,
                            "scrap_value_classification": (
                                "theoretical maximum total loss of road-use value"
                                if scrap_value == 0
                                else "unverified positive scrap-value stress input"
                            ),
                            "pre_policy_value_kes": pre_policy_value,
                            "post_policy_value_kes": post_policy_value,
                            "value_at_risk_kes": pre_policy_value
                            - post_policy_value,
                            "interpretation": (
                                "Zero scrap is a theoretical total-loss bound "
                                "under the assumed used value, not a plausible "
                                "scrap-price estimate."
                                if scrap_value == 0
                                else "Scenario proxy; used asking prices are not transaction values and scrap inputs are unverified."
                            ),
                        }
                    )
    return cohort_rows, scenario_rows


def affordability_rows() -> list[dict[str, float | int | str | bool]]:
    """Build the rider replacement-cost grid from gross income/cost scenarios."""
    rows: list[dict[str, float | int | str | bool]] = []
    for daily_gross in DAILY_GROSS_INCOME_KES:
        for net_share in NET_INCOME_SHARES:
            for operating_days in OPERATING_DAYS_PER_MONTH:
                monthly_net = daily_gross * net_share * operating_days
                for replacement_type, replacement_cost in REPLACEMENT_COSTS_KES.items():
                    months = replacement_cost / monthly_net
                    rows.append(
                        {
                            "daily_gross_income_kes": daily_gross,
                            "net_income_share": net_share,
                            "operating_days_per_month": operating_days,
                            "monthly_net_income_kes": monthly_net,
                            "replacement_type": replacement_type,
                            "replacement_cost_kes": replacement_cost,
                            "months_of_net_income": months,
                            "exceeds_12_months": months > 12,
                            "interpretation": "scenario grid, not a rider-population estimate",
                        }
                    )
    return rows


def affordability_summary_rows() -> list[dict[str, float | int | str]]:
    """Summarize equally weighted scenario combinations, not rider prevalence."""
    scenarios = affordability_rows()
    groups = [
        ("all_replacement_types", scenarios),
        *(
            (
                replacement_type,
                [
                    row
                    for row in scenarios
                    if row["replacement_type"] == replacement_type
                ],
            )
            for replacement_type in REPLACEMENT_COSTS_KES
        ),
    ]
    return [
        {
            "replacement_type": label,
            "scenario_combinations": len(rows),
            "combinations_over_12_months": sum(
                bool(row["exceeds_12_months"]) for row in rows
            ),
            "share_of_scenario_combinations_over_12_months": sum(
                bool(row["exceeds_12_months"]) for row in rows
            )
            / len(rows),
            "interpretation": "equally weighted constructed scenarios; not a share of riders",
        }
        for label, rows in groups
    ]


def market_price_affordability_rows(
    path: Path = MARKET_PRICE_OBSERVATIONS_PATH,
) -> list[dict[str, float | int | str]]:
    """Compare retrieved asking/list prices to the existing income scenarios."""
    rows: list[dict[str, float | int | str]] = []
    with path.open(newline="", encoding="utf-8-sig") as source_file:
        for observation in csv.DictReader(source_file):
            if observation["include_in_affordability"] != "yes":
                continue
            price = int(observation["price_kes"])
            if price <= 0:
                raise ValueError(
                    f"Price must be positive: {observation['observation_id']}"
                )
            for daily_gross in DAILY_GROSS_INCOME_KES:
                for net_share in NET_INCOME_SHARES:
                    for working_days in OPERATING_DAYS_PER_MONTH:
                        monthly_net = daily_gross * net_share * working_days
                        rows.append(
                            {
                                "observation_id": observation["observation_id"],
                                "source_id": observation["source_id"],
                                "price_category": observation["price_category"],
                                "vehicle": observation["vehicle"],
                                "price_kes": price,
                                "price_basis": observation["price_basis"],
                                "observed_on": observation["observed_on"],
                                "source_url": observation["source_url"],
                                "daily_gross_income_kes": daily_gross,
                                "net_income_share": net_share,
                                "operating_days_per_month": working_days,
                                "monthly_net_income_kes": monthly_net,
                                "months_of_net_income": price / monthly_net,
                                "exceeds_12_months": price / monthly_net > 12,
                                "interpretation": "public asking/list price compared with constructed rider-income scenarios; not a population estimate",
                            }
                        )
    if not rows:
        raise ValueError(f"No usable market-price observations in {path}")
    return rows


def used_price_sample_summary_rows(
    path: Path = MARKET_PRICE_OBSERVATIONS_PATH,
) -> list[dict[str, float | int | str]]:
    """Summarize asking-price sample medians for scenario-band context only."""
    with path.open(newline="", encoding="utf-8-sig") as source_file:
        prices = [
            (row["observation_id"], int(row["price_kes"]))
            for row in csv.DictReader(source_file)
            if row["include_in_affordability"] == "yes"
            and row["price_category"] == "used_ice_listing"
        ]
    if not prices:
        raise ValueError("No eligible used-bike asking-price observations")

    modified_id = "JIJI_TVS_HLX125_2014_95000"
    price_sets = (
        ("all_usable_listings", prices),
        (
            "excluding_modified_2014_tvs",
            [item for item in prices if item[0] != modified_id],
        ),
    )
    return [
        {
            "sample_definition": name,
            "sample_size": len(items),
            "median_asking_price_kes": median(price for _, price in items),
            "minimum_asking_price_kes": min(price for _, price in items),
            "maximum_asking_price_kes": max(price for _, price in items),
            "interpretation": (
                "Small selected asking-price sample used only to check scenario "
                "band plausibility; not a market valuation or transaction-price "
                "estimate."
            ),
        }
        for name, items in price_sets
        if items
    ]


def market_price_affordability_summary_rows(
    price_rows: list[dict[str, float | int | str]],
) -> list[dict[str, float | int | str]]:
    """Summarize each observed price against the modelled income grid."""
    grouped: dict[str, list[dict[str, float | int | str]]] = {}
    for row in price_rows:
        grouped.setdefault(str(row["observation_id"]), []).append(row)
    return [
        {
            "observation_id": observation_id,
            "source_id": rows[0]["source_id"],
            "price_category": rows[0]["price_category"],
            "vehicle": rows[0]["vehicle"],
            "price_kes": rows[0]["price_kes"],
            "income_scenario_combinations": len(rows),
            "combinations_over_12_months": sum(
                bool(row["exceeds_12_months"]) for row in rows
            ),
            "share_of_income_scenarios_over_12_months": sum(
                bool(row["exceeds_12_months"]) for row in rows
            )
            / len(rows),
            "minimum_months": min(
                float(row["months_of_net_income"]) for row in rows
            ),
            "maximum_months": max(
                float(row["months_of_net_income"]) for row in rows
            ),
            "source_url": rows[0]["source_url"],
            "interpretation": "equally weighted constructed income scenarios applied to one public price observation; not a rider-population share",
        }
        for observation_id, rows in sorted(grouped.items())
    ]


def replacement_market_comparison_rows(
    cohorts: Mapping[int, int],
    path: Path = POLICY_MARKET_BASELINES_PATH,
) -> list[dict[str, float | int | str | bool]]:
    """Compare retirements with EPRA's projected 2030 market and 2025 actuals."""
    baselines: dict[str, int] = {}
    with path.open(newline="", encoding="utf-8-sig") as source_file:
        for row in csv.DictReader(source_file):
            if row["baseline_id"] in {
                "total_new_2w_registrations_2025",
                "new_e2w_registrations_2025",
                "total_new_2w_registrations_2030_projected",
                "new_e2w_registrations_2030_projected",
            }:
                baselines[row["baseline_id"]] = int(row["value"])

    required_ids = {
        "total_new_2w_registrations_2025",
        "new_e2w_registrations_2025",
        "total_new_2w_registrations_2030_projected",
        "new_e2w_registrations_2030_projected",
    }
    if required_ids - baselines.keys():
        missing = ", ".join(sorted(required_ids - baselines.keys()))
        raise ValueError(f"Missing policy market baselines: {missing}")
    if any(value <= 0 for value in baselines.values()):
        raise ValueError("Policy market registration baselines must be positive")

    total_new_2w = baselines["total_new_2w_registrations_2025"]
    new_e2w = baselines["new_e2w_registrations_2025"]
    projected_total_new_2w = baselines["total_new_2w_registrations_2030_projected"]
    projected_new_e2w = baselines["new_e2w_registrations_2030_projected"]
    rows: list[dict[str, float | int | str | bool]] = []
    for case in SURVIVAL_CASES:
        schedule = forced_retirement_schedule(
            cohorts, 2030, 2036, survival_case=case
        )
        for year, retirements in schedule.items():
            rows.append(
                {
                    "onset_year": 2030,
                    "year": year,
                    "survival_case": case,
                    "estimated_forced_retirements": retirements,
                    "2025_total_new_2w_registrations": total_new_2w,
                    "2025_new_e2w_registrations": new_e2w,
                    "2030_projected_total_new_2w_registrations": projected_total_new_2w,
                    "2030_projected_new_e2w_registrations": projected_new_e2w,
                    "multiple_of_2025_total_new_2w": retirements / total_new_2w,
                    "multiple_of_2025_new_e2w": retirements / new_e2w,
                    "multiple_of_2030_projected_total_new_2w": (
                        retirements / projected_total_new_2w
                    ),
                    "multiple_of_2030_projected_new_e2w": (
                        retirements / projected_new_e2w
                    ),
                    "full_replacement_hypothetical": True,
                    "interpretation": (
                        "2030 projected denominators are the like-for-like comparison; "
                        "2025 actuals are scale context. Assumes every affected "
                        "vehicle is replaced by a newly registered bike; not a "
                        "forecast of purchases or actual replacement demand."
                    ),
                }
            )
    return rows


def roadworthiness_first_retirement_rows(
    cohorts: Mapping[int, int],
    through_year: int = 2037,
) -> list[dict[str, float | int | str]]:
    """Bracket an inspection-first transition with 0/1/2-year age-rule delays.

    The grace period represents time for inspection and transition only.
    No inspection-failure withdrawal is imputed because no failure-rate data
    are available.
    """
    rows: list[dict[str, float | int | str]] = []
    for policy_onset in ONSET_YEARS:
        for grace_years in ROADWORTHINESS_GRACE_YEARS:
            enforcement_year = policy_onset + grace_years
            for case in SURVIVAL_CASES:
                schedule = forced_retirement_schedule(
                    cohorts,
                    enforcement_year,
                    through_year,
                    survival_case=case,
                )
                for year in range(policy_onset, through_year + 1):
                    enforced_retirements = (
                        schedule[year] if year >= enforcement_year else 0.0
                    )
                    rows.append(
                        {
                            "policy_onset_year": policy_onset,
                            "inspection_first_grace_years": grace_years,
                            "age_rule_enforcement_year": enforcement_year,
                            "year": year,
                            "survival_case": case,
                            "estimated_age_rule_retirements": enforced_retirements,
                            "interpretation": "illustrative transition sensitivity; no roadworthiness failure or inspection attrition rate is imputed",
                        }
                    )
    return rows


def ltv_rows() -> list[dict[str, float | int | bool | str]]:
    """Build a transparent LTV grid before and after used-value repricing."""
    rows: list[dict[str, float | int | bool | str]] = []
    for balance in OUTSTANDING_BALANCE_BANDS_KES:
        for used_value in VALUE_BANDS_KES:
            for scrap_value in SCRAP_VALUE_BANDS_KES:
                pre_policy_ltv = balance / used_value
                post_policy_value = scrap_value
                post_policy_ltv = balance / post_policy_value if post_policy_value else None
                rows.append(
                    {
                        "outstanding_balance_kes": balance,
                        "pre_policy_used_value_kes": used_value,
                        "post_policy_scrap_value_kes": scrap_value,
                        "scrap_value_classification": (
                            "theoretical total-loss bound"
                            if scrap_value == 0
                            else "unverified positive stress input"
                        ),
                        "pre_policy_ltv": pre_policy_ltv,
                        "post_policy_ltv": post_policy_ltv,
                        "pre_policy_over_100pct": pre_policy_ltv > 1,
                        "post_policy_over_100pct": post_policy_ltv is None
                        or post_policy_ltv > 1,
                        "interpretation": "assumption combinations; not the share of any lender's loans",
                    }
                )
    return rows


def ltv_summary_rows() -> list[dict[str, float | int | str]]:
    """Summarize equally weighted LTV combinations, not actual loan prevalence."""
    scenarios = ltv_rows()
    groups = [
        ("pre_policy", "pre_policy_over_100pct"),
        ("post_policy", "post_policy_over_100pct"),
    ]
    return [
        {
            "valuation_state": label,
            "scenario_combinations": len(scenarios),
            "combinations_over_100pct": sum(
                bool(row[breach_field]) for row in scenarios
            ),
            "share_of_scenario_combinations_over_100pct": sum(
                bool(row[breach_field]) for row in scenarios
            )
            / len(scenarios),
            "interpretation": "equally weighted assumption combinations; not a share of actual loans",
        }
        for label, breach_field in groups
    ]


def credit_exposure_rows(
    cohorts: Mapping[int, int],
) -> list[dict[str, float | int | str]]:
    """Return aggregate credit envelopes and separate channel sensitivities.

    The aggregate 5–15% penetration envelope is independent of the three
    channel sensitivities. Channel estimates are not additive because the
    public data cannot establish whether the categories overlap.
    """
    rows: list[dict[str, float | int | str]] = []
    for onset_year in ONSET_YEARS:
        through_year = onset_year + 5
        for case in SURVIVAL_CASES:
            schedule = forced_retirement_schedule(
                cohorts,
                onset_year,
                through_year,
                survival_case=case,
            )
            for credit_share in AGGREGATE_CREDIT_SHARES:
                for balance in OUTSTANDING_BALANCE_BANDS_KES:
                    for year, retirements in schedule.items():
                        rows.append(
                            {
                                "onset_year": onset_year,
                                "year": year,
                                "survival_case": case,
                                "channel": "aggregate_envelope",
                                "credit_share": credit_share,
                                "balance_per_loan_kes": balance,
                                "estimated_retirements": retirements,
                                "estimated_loans_with_balance": retirements
                                * credit_share,
                                "stranded_balance_kes": retirements
                                * credit_share
                                * balance,
                                "interpretation": "aggregate 5-15% scenario; not measured lender exposure",
                            }
                        )

            channel_shares = [
                ("secondary_market_purchase", share, "scenario", None)
                for share in CHANNEL_A_SHARES
            ] + [
                ("refinancing_repossessed_units", share, "scenario", None)
                for share in CHANNEL_B_SHARES
            ]
            channel_shares.extend(
                (
                    "mid_tenor_onset_overlap",
                    min(tenor / (RETIREMENT_AGE * 52), 1.0),
                    "derived_uniform_lifetime_timing",
                    tenor,
                )
                for tenor in LOAN_TENOR_WEEKS
            )
            for channel, share, basis, tenor_weeks in channel_shares:
                for balance in OUTSTANDING_BALANCE_BANDS_KES:
                    for year, retirements in schedule.items():
                        rows.append(
                            {
                                "onset_year": onset_year,
                                "year": year,
                                "survival_case": case,
                                "channel": channel,
                                "credit_share": share,
                                "balance_per_loan_kes": balance,
                                "estimated_retirements": retirements,
                                "estimated_loans_with_balance": retirements * share,
                                "stranded_balance_kes": retirements * share * balance,
                                "interpretation": (
                                    f"{basis}; not additive to other channels"
                                    if tenor_weeks is None
                                    else f"{basis}; tenor={tenor_weeks} weeks, uniform origination timing over 15 years; not additive"
                                ),
                            }
                        )
    return rows


def _quantile(values: list[float], probability: float) -> float:
    if not values:
        raise ValueError("Cannot calculate a quantile for an empty sample")
    ordered = sorted(values)
    position = (len(ordered) - 1) * probability
    lower = int(position)
    upper = min(lower + 1, len(ordered) - 1)
    fraction = position - lower
    return ordered[lower] * (1 - fraction) + ordered[upper] * fraction


def monte_carlo_summary(
    cohorts: Mapping[int, int],
    iterations: int = MONTE_CARLO_ITERATIONS,
    seed: int = MONTE_CARLO_SEED,
) -> list[dict[str, float | int | str]]:
    """Summarize discrete draws separately for each survival case."""
    if iterations <= 0:
        raise ValueError("Monte Carlo iterations must be positive")

    rng = random.Random(seed)
    survival_dependent_measures = {
        "onset_year_forced_retirements": [],
        "six_year_forced_retirements": [],
        "onset_aggregate_stranded_balance_kes": [],
        "six_year_aggregate_stranded_balance_kes": [],
        "channel_a_stranded_balance_kes": [],
        "channel_b_stranded_balance_kes": [],
        "channel_c_stranded_balance_kes": [],
        "gross_residual_value_kes": [],
        "residual_value_at_risk_kes": [],
    }
    independent_measures = {
        "replacement_months_of_net_income": [],
        "ltv_over_100pct_indicator": [],
    }

    results: list[dict[str, float | int | str]] = []
    for case in SURVIVAL_CASES:
        output = {
            measure: [] for measure in survival_dependent_measures
        }
        for _ in range(iterations):
            onset_year = rng.choice(ONSET_YEARS)
            schedule = forced_retirement_schedule(
                cohorts,
                onset_year,
                onset_year + 5,
                survival_case=case,
            )
            onset_retirements = schedule[onset_year]
            six_year_retirements = sum(schedule.values())
            total_credit_share = rng.choice(AGGREGATE_CREDIT_SHARES)
            balance = rng.choice(OUTSTANDING_BALANCE_BANDS_KES)
            share_a = rng.choice(CHANNEL_A_SHARES)
            share_b = rng.choice(CHANNEL_B_SHARES)
            tenor = rng.choice(LOAN_TENOR_WEEKS)
            share_c = min(tenor / (RETIREMENT_AGE * 52), 1.0)

            output["onset_year_forced_retirements"].append(onset_retirements)
            output["six_year_forced_retirements"].append(six_year_retirements)
            output["onset_aggregate_stranded_balance_kes"].append(
                onset_retirements * total_credit_share * balance
            )
            output["six_year_aggregate_stranded_balance_kes"].append(
                six_year_retirements * total_credit_share * balance
            )
            output["channel_a_stranded_balance_kes"].append(
                onset_retirements * share_a * balance
            )
            output["channel_b_stranded_balance_kes"].append(
                onset_retirements * share_b * balance
            )
            output["channel_c_stranded_balance_kes"].append(
                onset_retirements * share_c * balance
            )

            surviving_older_bikes, _ = _survivors_in_age_band(
                cohorts, onset_year, 12, RETIREMENT_AGE, case
            )
            used_value = rng.choice(VALUE_BANDS_KES)
            scrap_value = rng.choice(POSITIVE_SCRAP_VALUE_BANDS_KES)
            output["gross_residual_value_kes"].append(
                surviving_older_bikes * used_value
            )
            output["residual_value_at_risk_kes"].append(
                surviving_older_bikes * max(used_value - scrap_value, 0)
            )

        for measure, values in output.items():
            if case == "fixed_13_year" and "retirements" in measure:
                interpretation = (
                    "Fixed-13-year structural sensitivity; the rule's age-15 "
                    "threshold binds on zero vehicles by construction."
                )
            elif measure == "residual_value_at_risk_kes":
                interpretation = (
                    f"Conditional on {case}; a zero draw occurs when used and "
                    "positive scrap assumptions are equal, not from mixing "
                    "survival cases."
                )
            else:
                interpretation = (
                    f"Conditional on {case}; scenario inputs are uniform "
                    "discrete assumptions, not empirical probability "
                    "distributions or a forecast."
                )
            results.append(
                {
                    "measure": measure,
                    "survival_case": case,
                    "unit": "KES"
                    if measure.endswith("_kes") or measure.endswith("_balance_kes")
                    else "vehicles",
                    "p05": _quantile(values, 0.05),
                    "p50": _quantile(values, 0.50),
                    "p95": _quantile(values, 0.95),
                    "mean": sum(values) / len(values),
                    "minimum": min(values),
                    "maximum": max(values),
                    "iterations": iterations,
                    "seed": seed,
                    "interpretation": interpretation,
                }
            )

    for _ in range(iterations):
        daily_gross = rng.choice(DAILY_GROSS_INCOME_KES)
        net_share = rng.choice(NET_INCOME_SHARES)
        working_days = rng.choice(OPERATING_DAYS_PER_MONTH)
        monthly_net = daily_gross * net_share * working_days
        replacement_cost = rng.choice(tuple(REPLACEMENT_COSTS_KES.values()))
        independent_measures["replacement_months_of_net_income"].append(
            replacement_cost / monthly_net
        )

        post_policy_value = rng.choice(POSITIVE_SCRAP_VALUE_BANDS_KES)
        balance = rng.choice(OUTSTANDING_BALANCE_BANDS_KES)
        independent_measures["ltv_over_100pct_indicator"].append(
            float(balance / post_policy_value > 1)
        )

    for measure, values in independent_measures.items():
        results.append(
            {
                "measure": measure,
                "survival_case": "not_applicable",
                "unit": "indicator (0/1)" if measure.endswith("_indicator") else "KES"
                if measure.endswith("_kes") or measure.endswith("_balance_kes")
                else "months",
                "p05": _quantile(values, 0.05),
                "p50": _quantile(values, 0.50),
                "p95": _quantile(values, 0.95),
                "mean": sum(values) / len(values),
                "minimum": min(values),
                "maximum": max(values),
                "iterations": iterations,
                "seed": seed,
                "interpretation": (
                    "Independent LTV scenario grid using positive scrap values "
                    "only; not actual-loan prevalence."
                    if measure == "ltv_over_100pct_indicator"
                    else "Independent scenario grid; uniformly sampled assumptions are not empirical distributions or a population estimate."
                ),
            }
        )
    return results


def monte_carlo_annual_fan_chart(
    cohorts: Mapping[int, int],
    iterations: int = MONTE_CARLO_ITERATIONS,
    seed: int = MONTE_CARLO_SEED,
) -> list[dict[str, float | int | str]]:
    """Return annual balance quantiles conditional on onset and survival case."""
    if iterations <= 0:
        raise ValueError("Monte Carlo iterations must be positive")

    end_year = max(ONSET_YEARS) + 5
    rng = random.Random(seed)
    rows: list[dict[str, float | int | str]] = []
    for onset_year in ONSET_YEARS:
        years = range(onset_year, end_year + 1)
        for case in SURVIVAL_CASES:
            schedule = forced_retirement_schedule(
                cohorts,
                onset_year,
                end_year,
                survival_case=case,
            )
            for year in years:
                retirements = schedule[year]
                balance_draws = [
                    retirements
                    * rng.choice(AGGREGATE_CREDIT_SHARES)
                    * rng.choice(OUTSTANDING_BALANCE_BANDS_KES)
                    for _ in range(iterations)
                ]
                rows.append(
                    {
                        "onset_year": onset_year,
                        "survival_case": case,
                        "year": year,
                        "forced_retirements": retirements,
                        "aggregate_stranded_balance_p05_kes": _quantile(
                            balance_draws, 0.05
                        ),
                        "aggregate_stranded_balance_p50_kes": _quantile(
                            balance_draws, 0.50
                        ),
                        "aggregate_stranded_balance_p95_kes": _quantile(
                            balance_draws, 0.95
                        ),
                        "aggregate_stranded_balance_mean_kes": sum(balance_draws)
                        / len(balance_draws),
                        "iterations": iterations,
                        "seed": seed,
                        "interpretation": "conditional on onset and survival case; uniform discrete credit-share and balance scenarios, not a probability forecast",
                    }
                )
    return rows


def driver_sensitivity_rows(
    cohorts: Mapping[int, int],
) -> list[dict[str, float | int | str]]:
    """Calculate one-at-a-time low/high ranges for separate model outcomes."""
    rows: list[dict[str, float | int | str]] = []

    def credit(onset: int, case: SurvivalCase, share: float, balance: int) -> float:
        return (
            forced_retirement_schedule(
                cohorts, onset, onset, survival_case=case
            )[onset]
            * share
            * balance
        )

    credit_drivers: tuple[tuple[str, Iterable[object], object], ...] = (
        ("onset_year", ONSET_YEARS, 2030),
        ("survival_case", SURVIVAL_CASES, "central"),
        ("aggregate_credit_share", AGGREGATE_CREDIT_SHARES, 0.10),
        ("balance_per_loan_kes", OUTSTANDING_BALANCE_BANDS_KES, 90_000),
    )
    for name, values, baseline in credit_drivers:
        impacts = []
        for value in values:
            params = {
                "onset": 2030,
                "case": "central",
                "share": 0.10,
                "balance": 90_000,
            }
            key = {
                "onset_year": "onset",
                "survival_case": "case",
                "aggregate_credit_share": "share",
                "balance_per_loan_kes": "balance",
            }[name]
            params[key] = value
            impacts.append(
                credit(
                    params["onset"],
                    params["case"],
                    params["share"],
                    params["balance"],
                )
            )
        base_value = credit(2030, "central", 0.10, 90_000)
        rows.append(
            {
                "outcome": "onset_aggregate_stranded_balance_kes",
                "driver": name,
                "low_outcome": min(impacts),
                "baseline_outcome": base_value,
                "high_outcome": max(impacts),
                "range_width": max(impacts) - min(impacts),
                "interpretation": f"one-at-a-time; baseline {name}={baseline}",
            }
        )

    residual_drivers: tuple[tuple[str, Iterable[object]], ...] = (
        ("onset_year", ONSET_YEARS),
        ("survival_case", SURVIVAL_CASES),
        ("used_value_per_vehicle_kes", VALUE_BANDS_KES),
    )
    for name, values in residual_drivers:
        outcomes = []
        for value in values:
            onset = value if name == "onset_year" else 2030
            case = value if name == "survival_case" else "central"
            used_value = (
                value if name == "used_value_per_vehicle_kes" else 70_000
            )
            survivors, _ = _survivors_in_age_band(
                cohorts, onset, 12, RETIREMENT_AGE, case
            )
            outcomes.append(survivors * used_value)
        baseline_survivors, _ = _survivors_in_age_band(
            cohorts, 2030, 12, RETIREMENT_AGE, "central"
        )
        rows.append(
            {
                "outcome": "gross_residual_value_kes",
                "driver": name,
                "low_outcome": min(outcomes),
                "baseline_outcome": baseline_survivors * 70_000,
                "high_outcome": max(outcomes),
                "range_width": max(outcomes) - min(outcomes),
                "interpretation": "one-at-a-time sensitivity; not a probability attribution",
            }
        )

    baseline_monthly_net = 1_000 * 0.70 * 22
    affordability_drivers: tuple[tuple[str, Iterable[float], float], ...] = (
        (
            "replacement_cost_kes",
            tuple(REPLACEMENT_COSTS_KES.values()),
            200_000,
        ),
        (
            "monthly_net_income_kes",
            tuple(
                daily_gross * net_share * days
                for daily_gross in DAILY_GROSS_INCOME_KES
                for net_share in NET_INCOME_SHARES
                for days in OPERATING_DAYS_PER_MONTH
            ),
            baseline_monthly_net,
        ),
    )
    for name, values, baseline in affordability_drivers:
        outcomes = [
            value / baseline_monthly_net
            if name == "replacement_cost_kes"
            else 200_000 / value
            for value in values
        ]
        rows.append(
            {
                "outcome": "replacement_months_of_net_income",
                "driver": name,
                "low_outcome": min(outcomes),
                "baseline_outcome": 200_000 / baseline_monthly_net,
                "high_outcome": max(outcomes),
                "range_width": max(outcomes) - min(outcomes),
                "interpretation": f"one-at-a-time; baseline {name}={baseline}",
            }
        )
    return rows


def write_rows(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        raise ValueError(f"No rows to write to {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as output_file:
        writer = csv.DictWriter(output_file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def write_all_exposure_outputs(
    cohorts: Mapping[int, int],
    output_dir: Path,
    monte_carlo_iterations: int = MONTE_CARLO_ITERATIONS,
) -> None:
    """Generate the model's scenario tables with explicit assumptions."""
    cohort_rows, residual_rows = residual_value_rows(cohorts)
    market_price_rows = market_price_affordability_rows()
    write_rows(output_dir / "residual_value_by_cohort.csv", cohort_rows)
    write_rows(output_dir / "residual_value_scenarios.csv", residual_rows)
    write_rows(output_dir / "affordability_scenarios.csv", affordability_rows())
    write_rows(
        output_dir / "affordability_summary.csv", affordability_summary_rows()
    )
    write_rows(
        output_dir / "market_price_affordability.csv", market_price_rows
    )
    write_rows(
        output_dir / "market_price_affordability_summary.csv",
        market_price_affordability_summary_rows(market_price_rows),
    )
    write_rows(
        output_dir / "used_price_sample_summary.csv",
        used_price_sample_summary_rows(),
    )
    write_rows(
        output_dir / "replacement_volume_vs_market.csv",
        replacement_market_comparison_rows(cohorts),
    )
    write_rows(
        output_dir / "roadworthiness_first_sensitivity.csv",
        roadworthiness_first_retirement_rows(cohorts),
    )
    write_rows(output_dir / "ltv_scenarios.csv", ltv_rows())
    write_rows(output_dir / "ltv_summary.csv", ltv_summary_rows())
    write_rows(output_dir / "credit_exposure_scenarios.csv", credit_exposure_rows(cohorts))
    write_rows(
        output_dir / "monte_carlo_summary.csv",
        monte_carlo_summary(cohorts, iterations=monte_carlo_iterations),
    )
    write_rows(
        output_dir / "annual_exposure_fan_chart.csv",
        monte_carlo_annual_fan_chart(
            cohorts, iterations=monte_carlo_iterations
        ),
    )
    write_rows(
        output_dir / "driver_sensitivity.csv",
        driver_sensitivity_rows(cohorts),
    )
