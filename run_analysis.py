"""Generate all deterministic and Monte Carlo exposure model outputs."""

from pathlib import Path

from exposure_model import (
    MONTE_CARLO_ITERATIONS,
    write_all_exposure_outputs,
    write_rows,
)
from plot_outputs import generate_charts
from stranded_assets import (
    DEFAULT_RETIREMENT_OUTPUT_PATH,
    PUBLISHED_2025_FLEET,
    forced_retirement_schedule,
    load_registration_cohorts,
    operating_fleet,
    strict_retirement_endpoint_rows,
    write_forced_retirement_scenarios,
)


PROJECT_ROOT = Path(__file__).parent
OUTPUT_DIR = PROJECT_ROOT / "outputs"


def main() -> None:
    cohorts = load_registration_cohorts()
    estimate_2025 = operating_fleet(cohorts, 2025)
    difference_percent = (
        estimate_2025 - PUBLISHED_2025_FLEET
    ) / PUBLISHED_2025_FLEET * 100
    if abs(difference_percent) > 2:
        raise SystemExit(
            f"EPRA 2025 fleet validation failed: {difference_percent:+.4f}%"
        )

    write_rows(
        OUTPUT_DIR / "fleet_validation.csv",
        [
            {
                "assessment_year": 2025,
                "modeled_operating_ice_2w": estimate_2025,
                "published_epra_operating_ice_2w": PUBLISHED_2025_FLEET,
                "difference_vehicles": estimate_2025 - PUBLISHED_2025_FLEET,
                "difference_percent": difference_percent,
                "validation_passed": abs(difference_percent) <= 2,
                "source_reference": "EPRA PSSR Table 4-18; Annex A4-2",
            }
        ],
    )

    write_forced_retirement_scenarios(cohorts, DEFAULT_RETIREMENT_OUTPUT_PATH)
    write_all_exposure_outputs(cohorts, OUTPUT_DIR)
    write_rows(
        OUTPUT_DIR / "2050_endpoint_check.csv",
        strict_retirement_endpoint_rows(),
    )
    chart_paths = generate_charts(OUTPUT_DIR)

    onset_2030 = forced_retirement_schedule(cohorts, 2030, 2036)
    print(
        f"EPRA 2025 fleet validation: {estimate_2025:,.2f} "
        f"({difference_percent:+.4f}%)"
    )
    exact_total = sum(onset_2030.values())
    rounded_annual_total = sum(round(value) for value in onset_2030.values())
    print(
        "2030-onset central retirements through 2036: "
        f"{exact_total:,.2f} unrounded "
        f"({rounded_annual_total:,.0f} summing rounded annual counts)"
    )
    print(f"Generated exposure outputs in {OUTPUT_DIR}")
    print(f"Monte Carlo iterations per measure: {MONTE_CARLO_ITERATIONS:,}")
    print(f"Generated {len(chart_paths)} SVG charts")


if __name__ == "__main__":
    main()
