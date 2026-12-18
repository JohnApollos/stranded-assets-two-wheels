"""Cohort survival and retirement calculations for the EPRA ICE 2W series."""

from __future__ import annotations

import csv
import math
from pathlib import Path
from typing import Literal, Mapping


SHAPE = 1.27
SCALE_YEARS = 12.33
LOW_SURVIVAL_SCALE_YEARS = 10.0
FIXED_LIFE_YEARS = 13
PUBLISHED_2025_FLEET = 1_516_677
DEFAULT_COHORTS_PATH = Path(__file__).parent / "data" / "ice_registrations.csv"
DEFAULT_RETIREMENT_OUTPUT_PATH = (
    Path(__file__).parent / "outputs" / "forced_retirement_scenarios.csv"
)
SurvivalCase = Literal["central", "low_survival", "fixed_13_year"]
SURVIVAL_CASES: tuple[SurvivalCase, ...] = (
    "central",
    "low_survival",
    "fixed_13_year",
)


def load_registration_cohorts(
    path: Path = DEFAULT_COHORTS_PATH,
) -> dict[int, int]:
    """Load EPRA's annual ICE motorcycle registrations from a two-column CSV."""
    cohorts: dict[int, int] = {}
    with path.open(newline="", encoding="utf-8") as source:
        reader = csv.DictReader(source)
        if reader.fieldnames != ["year", "registrations"]:
            raise ValueError("CSV must have exactly the columns: year, registrations")
        for row in reader:
            year = int(row["year"])
            registrations = int(row["registrations"])
            if year in cohorts:
                raise ValueError(f"Duplicate registration year: {year}")
            if registrations < 0:
                raise ValueError(f"Registrations cannot be negative: {year}")
            cohorts[year] = registrations
    if not cohorts:
        raise ValueError("Registration cohort data is empty")
    return cohorts


def survival_probability(
    age_years: float,
    shape: float = SHAPE,
    scale_years: float = SCALE_YEARS,
) -> float:
    """Return Weibull survival probability S(a) = exp(-((a/T) ** b))."""
    if not math.isfinite(age_years) or age_years < 0:
        raise ValueError("Vehicle age must be a finite, non-negative number")
    if not math.isfinite(shape) or shape <= 0:
        raise ValueError("Weibull shape must be a finite, positive number")
    if not math.isfinite(scale_years) or scale_years <= 0:
        raise ValueError("Weibull scale must be a finite, positive number")
    return math.exp(-((age_years / scale_years) ** shape))


def survival_probability_for_case(age_years: float, case: SurvivalCase) -> float:
    """Return survival for one of the PSSR central or sensitivity cases."""
    if not math.isfinite(age_years) or age_years < 0:
        raise ValueError("Vehicle age must be a finite, non-negative number")
    if case == "central":
        return survival_probability(age_years)
    if case == "low_survival":
        return survival_probability(
            age_years, scale_years=LOW_SURVIVAL_SCALE_YEARS
        )
    if case == "fixed_13_year":
        return 1.0 if age_years < FIXED_LIFE_YEARS else 0.0
    raise ValueError(f"Unknown survival case: {case}")


def operating_fleet(
    cohorts: Mapping[int, int],
    assessment_year: int,
    shape: float = SHAPE,
    scale_years: float = SCALE_YEARS,
    survival_case: SurvivalCase | None = None,
) -> float:
    """Estimate surviving registered vehicles for cohorts available by a year."""
    if not isinstance(assessment_year, int) or isinstance(assessment_year, bool):
        raise ValueError("Assessment year must be an integer")
    return sum(
        registrations
        * (
            survival_probability_for_case(assessment_year - year, survival_case)
            if survival_case is not None
            else survival_probability(assessment_year - year, shape, scale_years)
        )
        for year, registrations in cohorts.items()
        if year <= assessment_year
    )


def forced_retirement_schedule(
    cohorts: Mapping[int, int],
    onset_year: int,
    through_year: int,
    retirement_age: int = 15,
    shape: float = SHAPE,
    scale_years: float = SCALE_YEARS,
    survival_case: SurvivalCase | None = None,
) -> dict[int, float]:
    """Estimate retirements, counting the onset backlog once and new crossings after.

    The onset-year value is the surviving portion of all available cohorts at
    or above the retirement age. Each later year counts only the cohort that
    reaches the threshold in that year. Cohorts absent from the source data
    are not imputed.
    """
    for label, value in (
        ("onset year", onset_year),
        ("through year", through_year),
        ("retirement age", retirement_age),
    ):
        if not isinstance(value, int) or isinstance(value, bool):
            raise ValueError(f"{label.capitalize()} must be an integer")
    if through_year < onset_year:
        raise ValueError("Through year cannot be earlier than onset year")
    if retirement_age <= 0:
        raise ValueError("Retirement age must be positive")

    schedule = {
        onset_year: sum(
            registrations
            * (
                survival_probability_for_case(
                    onset_year - year, survival_case
                )
                if survival_case is not None
                else survival_probability(
                    onset_year - year, shape, scale_years
                )
            )
            for year, registrations in cohorts.items()
            if year <= onset_year - retirement_age
        )
    }

    for year in range(onset_year + 1, through_year + 1):
        cohort_year = year - retirement_age
        if cohort_year not in cohorts:
            raise ValueError(
                f"Missing registration cohort for threshold year {cohort_year}"
            )
        probability = (
            survival_probability_for_case(retirement_age, survival_case)
            if survival_case is not None
            else survival_probability(retirement_age, shape, scale_years)
        )
        schedule[year] = cohorts[cohort_year] * probability
    return schedule


def strict_retirement_endpoint_rows(
    last_ice_registration_years: tuple[int, ...] = (2034, 2035),
    assessment_year: int = 2050,
    retirement_age: int = 15,
) -> list[dict[str, int | str | bool]]:
    """Check the 2050 age-cutoff implication without reconstructing fleet totals."""
    for label, value in (
        ("assessment year", assessment_year),
        ("retirement age", retirement_age),
    ):
        if not isinstance(value, int) or isinstance(value, bool):
            raise ValueError(f"{label.capitalize()} must be an integer")
    if retirement_age <= 0:
        raise ValueError("Retirement age must be positive")

    rows = []
    for last_ice_year in last_ice_registration_years:
        if not isinstance(last_ice_year, int) or isinstance(last_ice_year, bool):
            raise ValueError("Last ICE registration years must be integers")
        age = assessment_year - last_ice_year
        cutoff_applies = age >= retirement_age
        rows.append(
            {
                "assessment_year": assessment_year,
                "last_ice_registration_year": last_ice_year,
                "last_ice_cohort_age_years": age,
                "retirement_age_years": retirement_age,
                "strict_cutoff_applies_to_last_ice_cohort": cutoff_applies,
                "sales_path_assumption": (
                    "2035 100% zero-emission new-sales target; 2034 is the last possible ICE registration year"
                    if last_ice_year == 2034
                    else "Conservative boundary case allows last ICE registrations in 2035"
                    if last_ice_year == 2035
                    else "User-specified last ICE cohort year; annual sales path not modeled"
                ),
                "remaining_ice_cohorts_under_strict_cutoff": (
                    0 if cutoff_applies else "not determined"
                ),
                "full_epra_table_6_2_reproduced": False,
                "interpretation": (
                    "endpoint-only consistency check; assumes no exemptions and "
                    "does not reconstruct annual ICE sales or total-fleet denominator"
                ),
            }
        )
    return rows


def write_forced_retirement_scenarios(
    cohorts: Mapping[int, int],
    path: Path = DEFAULT_RETIREMENT_OUTPUT_PATH,
    onset_years: tuple[int, ...] = (2028, 2030, 2032),
    through_year: int = 2036,
) -> None:
    """Write all onset/survival-case retirement schedules to a CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = (
        "onset_year",
        "year",
        "survival_case",
        "estimated_forced_retirements",
    )
    with path.open("w", newline="", encoding="utf-8") as output:
        writer = csv.DictWriter(output, fieldnames=fieldnames)
        writer.writeheader()
        for case in SURVIVAL_CASES:
            for onset_year in onset_years:
                schedule = forced_retirement_schedule(
                    cohorts,
                    onset_year,
                    through_year,
                    survival_case=case,
                )
                for year, estimate in schedule.items():
                    writer.writerow(
                        {
                            "onset_year": onset_year,
                            "year": year,
                            "survival_case": case,
                            "estimated_forced_retirements": f"{estimate:.6f}",
                        }
                    )


def main() -> None:
    cohorts = load_registration_cohorts()
    fleet_2025 = operating_fleet(cohorts, 2025)
    difference = fleet_2025 - PUBLISHED_2025_FLEET
    percent_difference = difference / PUBLISHED_2025_FLEET * 100
    print(f"2025 operating ICE 2W fleet: {fleet_2025:,.0f}")
    print(
        f"EPRA baseline: {PUBLISHED_2025_FLEET:,} "
        f"({percent_difference:+.4f}%; tolerance +/-2%)"
    )
    if abs(percent_difference) > 2:
        raise SystemExit("2025 fleet validation failed")

    output_path = DEFAULT_RETIREMENT_OUTPUT_PATH
    write_forced_retirement_scenarios(cohorts, output_path)
    print("\nOnset-year forced-retirement estimates (vehicles):")
    for onset_year in (2028, 2030, 2032):
        estimate = forced_retirement_schedule(
            cohorts, onset_year, onset_year
        )[onset_year]
        print(f"{onset_year}: {estimate:,.0f}")
    print(
        "\nWrote central, low-survival, and fixed-13-year schedules "
        f"through 2036 to {output_path}"
    )


if __name__ == "__main__":
    main()
