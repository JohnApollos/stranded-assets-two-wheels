import csv
import hashlib
from pathlib import Path
import tempfile
import unittest

from stranded_assets import (
    PUBLISHED_2025_FLEET,
    forced_retirement_schedule,
    load_registration_cohorts,
    operating_fleet,
    survival_probability,
    survival_probability_for_case,
    strict_retirement_endpoint_rows,
    write_forced_retirement_scenarios,
)
from exposure_model import (
    affordability_rows,
    affordability_summary_rows,
    credit_exposure_rows,
    ltv_rows,
    ltv_summary_rows,
    market_price_affordability_rows,
    market_price_affordability_summary_rows,
    monte_carlo_annual_fan_chart,
    monte_carlo_summary,
    residual_value_rows,
    replacement_market_comparison_rows,
    roadworthiness_first_retirement_rows,
    used_price_sample_summary_rows,
)


class CohortModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cohorts = load_registration_cohorts()

    def test_registration_data_matches_published_total(self):
        self.assertEqual(sum(self.cohorts.values()), 2_464_990)
        self.assertEqual(len(self.cohorts), 16)

    def test_external_observations_reference_registered_sources(self):
        data_dir = Path(__file__).parent.parent / "data"
        with (data_dir / "source_register.csv").open(
            newline="", encoding="utf-8-sig"
        ) as source_file:
            source_ids = {
                row["source_id"] for row in csv.DictReader(source_file)
            }
        with (data_dir / "external_observations.csv").open(
            newline="", encoding="utf-8-sig"
        ) as observations_file:
            observations = list(csv.DictReader(observations_file))
        self.assertTrue(observations)
        self.assertTrue(
            all(row["source_id"] in source_ids for row in observations)
        )
        with (data_dir / "market_price_observations.csv").open(
            newline="", encoding="utf-8-sig"
        ) as price_file:
            prices = list(csv.DictReader(price_file))
        with (data_dir / "policy_market_baselines.csv").open(
            newline="", encoding="utf-8-sig"
        ) as baseline_file:
            baselines = list(csv.DictReader(baseline_file))
        self.assertTrue(prices)
        self.assertTrue(baselines)
        self.assertTrue(
            all(row["source_id"] in source_ids for row in prices)
        )
        self.assertTrue(
            all(row["source_id"] in source_ids for row in baselines)
        )
        self.assertEqual(
            len({row["observation_id"] for row in prices}), len(prices)
        )
        self.assertTrue(all(int(row["price_kes"]) > 0 for row in prices))
        self.assertEqual(
            {
                row["baseline_id"]: int(row["value"])
                for row in baselines
                if row["baseline_id"]
                in {
                    "total_new_2w_registrations_2025",
                    "new_e2w_registrations_2025",
                    "total_new_2w_registrations_2030_projected",
                    "new_e2w_registrations_2030_projected",
                }
            },
            {
                "total_new_2w_registrations_2025": 152_772,
                "new_e2w_registrations_2025": 24_260,
                "total_new_2w_registrations_2030_projected": 209_000,
                "new_e2w_registrations_2030_projected": 135_900,
            },
        )

    def test_source_hash_manifest_matches_local_inputs(self):
        project_dir = Path(__file__).parent.parent
        manifest_path = project_dir / "outputs" / "source_hash_manifest.csv"
        with manifest_path.open(newline="", encoding="utf-8-sig") as manifest_file:
            rows = list(csv.DictReader(manifest_file))
        hashed_rows = [row for row in rows if row["sha256"]]
        self.assertTrue(hashed_rows)
        self.assertTrue(
            all(
                len(row["sha256"]) == 64
                and all(character in "0123456789abcdef" for character in row["sha256"])
                for row in hashed_rows
            )
        )
        self.assertTrue(
            all(
                row["record_type"] == "external_source_unhashed"
                for row in rows
                if not row["sha256"]
            )
        )
        self.assertIn("hash_class", rows[0])
        self.assertTrue(
            {"A_retained_extract", "B_body_not_retained", "local_input"}
            <= {row["hash_class"] for row in rows}
        )
        local_rows = [row for row in rows if row["source_file"]]
        self.assertTrue(local_rows)
        for row in local_rows:
            source_path = project_dir / row["source_file"]
            digest = hashlib.sha256(source_path.read_bytes()).hexdigest()
            self.assertEqual(digest, row["sha256"], row["source_file"])

    def test_data_dictionary_covers_each_project_csv_column(self):
        project_dir = Path(__file__).parent.parent
        dictionary_path = project_dir / "outputs" / "data_dictionary.csv"
        with dictionary_path.open(newline="", encoding="utf-8-sig") as source:
            dictionary_rows = list(csv.DictReader(source))
        documented = {(row["file"], row["column"]) for row in dictionary_rows}
        self.assertTrue(dictionary_rows)
        for folder in ("data", "outputs"):
            for csv_path in (project_dir / folder).rglob("*.csv"):
                if csv_path == dictionary_path:
                    continue
                with csv_path.open(newline="", encoding="utf-8-sig") as source:
                    columns = next(csv.reader(source), [])
                for column in columns:
                    self.assertIn(
                        (str(csv_path.relative_to(project_dir)).replace("\\", "/"), column),
                        documented,
                        f"Missing data dictionary entry for {csv_path.name}:{column}",
                    )
        self.assertTrue(all(row["description"].strip() for row in dictionary_rows))

    def test_weibull_probability_and_validation(self):
        self.assertEqual(survival_probability(0), 1.0)
        self.assertAlmostEqual(survival_probability(15), 0.2773, places=4)
        with self.assertRaises(ValueError):
            survival_probability(-1)
        with self.assertRaises(ValueError):
            survival_probability(1, scale_years=0)

    def test_fixed_13_year_case_has_zero_survival_at_age_13(self):
        self.assertEqual(survival_probability_for_case(12.99, "fixed_13_year"), 1)
        self.assertEqual(survival_probability_for_case(13, "fixed_13_year"), 0)
        self.assertLess(
            survival_probability_for_case(15, "low_survival"),
            survival_probability_for_case(15, "central"),
        )

    def test_2025_operating_fleet_reproduces_epra_baseline(self):
        estimated = operating_fleet(self.cohorts, 2025)
        self.assertAlmostEqual(estimated, PUBLISHED_2025_FLEET, delta=0.5)

    def test_onset_backlog_reproduces_proposal_indicative_estimates(self):
        expected = {2028: 124_973, 2030: 182_900, 2032: 220_730}
        for year, value in expected.items():
            with self.subTest(onset_year=year):
                estimate = forced_retirement_schedule(
                    self.cohorts, year, year
                )[year]
                self.assertAlmostEqual(estimate, value, delta=1)

    def test_later_years_count_only_newly_eligible_cohorts(self):
        schedule = forced_retirement_schedule(self.cohorts, 2030, 2032)
        survival_at_15 = survival_probability(15)
        self.assertAlmostEqual(
            schedule[2031], self.cohorts[2016] * survival_at_15
        )
        self.assertAlmostEqual(
            schedule[2032], self.cohorts[2017] * survival_at_15
        )
        self.assertLess(schedule[2031], schedule[2030])

    def test_rolling_central_schedule_matches_reference_values(self):
        expected = {
            2030: 182_900,
            2031: 31_073,
            2032: 47_246,
            2033: 42_567,
            2034: 57_856,
            2035: 66_200,
            2036: 81_846,
        }
        schedule = forced_retirement_schedule(self.cohorts, 2030, 2036)
        for year, value in expected.items():
            with self.subTest(year=year):
                self.assertAlmostEqual(schedule[year], value, delta=1)

    def test_survival_scenarios_produce_distinct_retirement_envelopes(self):
        central = forced_retirement_schedule(self.cohorts, 2030, 2036)
        low_survival = forced_retirement_schedule(
            self.cohorts, 2030, 2036, survival_case="low_survival"
        )
        fixed_13_year = forced_retirement_schedule(
            self.cohorts, 2030, 2036, survival_case="fixed_13_year"
        )
        self.assertLess(low_survival[2030], central[2030])
        self.assertTrue(all(value == 0 for value in fixed_13_year.values()))

    def test_scenario_csv_contains_all_onsets_and_survival_cases(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output_path = Path(temp_dir) / "retirements.csv"
            write_forced_retirement_scenarios(self.cohorts, output_path)
            with output_path.open(newline="", encoding="utf-8") as source_file:
                rows = list(csv.DictReader(source_file))
        self.assertEqual(len(rows), 63)
        self.assertEqual(
            {row["survival_case"] for row in rows},
            {"central", "low_survival", "fixed_13_year"},
        )
        self.assertEqual(
            {row["onset_year"] for row in rows}, {"2028", "2030", "2032"}
        )

    def test_schedule_requires_missing_future_cohort(self):
        with self.assertRaisesRegex(ValueError, "Missing registration cohort"):
            forced_retirement_schedule(self.cohorts, 2030, 2041)

    def test_operating_fleet_excludes_future_cohorts(self):
        self.assertEqual(operating_fleet({2026: 100}, 2025), 0)

    def test_strict_2050_endpoint_check_is_only_an_age_cutoff_check(self):
        rows = strict_retirement_endpoint_rows((2034, 2035, 2036))
        self.assertEqual(rows[0]["remaining_ice_cohorts_under_strict_cutoff"], 0)
        self.assertEqual(rows[1]["remaining_ice_cohorts_under_strict_cutoff"], 0)
        self.assertEqual(
            rows[2]["remaining_ice_cohorts_under_strict_cutoff"],
            "not determined",
        )
        self.assertTrue(
            all(not row["full_epra_table_6_2_reproduced"] for row in rows)
        )

    def test_residual_value_scenarios_cover_age_12_to_15_and_value_bands(self):
        cohort_rows, scenario_rows = residual_value_rows(self.cohorts)
        central_2030 = [
            row
            for row in cohort_rows
            if row["onset_year"] == 2030 and row["survival_case"] == "central"
        ]
        self.assertEqual(
            {row["age_years"] for row in central_2030}, {12, 13, 14, 15}
        )
        central_value_rows = [
            row
            for row in scenario_rows
            if row["onset_year"] == 2030
            and row["survival_case"] == "central"
            and row["scrap_value_per_vehicle_kes"] == 0
        ]
        self.assertEqual(len(central_value_rows), 5)
        self.assertEqual(
            {row["used_value_per_vehicle_kes"] for row in central_value_rows},
            {40_000, 55_000, 58_500, 70_000, 100_000},
        )
        self.assertTrue(
            all(
                row["pre_policy_value_kes"] == row["value_at_risk_kes"]
                for row in central_value_rows
            )
        )

    def test_affordability_grid_and_ltv_scenarios_are_explicit(self):
        affordability = affordability_rows()
        self.assertEqual(len(affordability), 24)
        self.assertAlmostEqual(
            min(row["monthly_net_income_kes"] for row in affordability), 10_000
        )
        ltv_scenarios = ltv_rows()
        self.assertEqual(len(ltv_scenarios), 60)
        self.assertEqual(
            sum(row["pre_policy_over_100pct"] for row in ltv_scenarios), 48
        )
        self.assertEqual(
            sum(row["post_policy_over_100pct"] for row in ltv_scenarios), 60
        )
        self.assertTrue(
            all(
                row["post_policy_over_100pct"]
                for row in ltv_scenarios
                if row["post_policy_scrap_value_kes"] == 0
            )
        )
        self.assertEqual(len(affordability_summary_rows()), 4)
        self.assertEqual(len(ltv_summary_rows()), 2)

    def test_public_price_grid_preserves_source_observations(self):
        rows = market_price_affordability_rows()
        summaries = market_price_affordability_summary_rows(rows)
        self.assertEqual(
            {row["price_category"] for row in rows},
            {
                "used_ice_listing",
                "new_ice_dealer",
                "electric_complete_bike",
            },
        )
        used_prices = {
            row["price_kes"]
            for row in rows
            if row["price_category"] == "used_ice_listing"
        }
        self.assertEqual(
            used_prices, {45_000, 53_000, 55_000, 62_000, 75_000, 95_000}
        )
        self.assertEqual(len(rows), 104)
        self.assertEqual(len(summaries), 13)

    def test_replacement_volume_uses_epra_market_baselines(self):
        rows = replacement_market_comparison_rows(self.cohorts)
        self.assertEqual(len(rows), 21)
        central_2030 = next(
            row
            for row in rows
            if row["year"] == 2030 and row["survival_case"] == "central"
        )
        self.assertEqual(
            central_2030["2025_total_new_2w_registrations"], 152_772
        )
        self.assertEqual(central_2030["2025_new_e2w_registrations"], 24_260)
        self.assertEqual(
            central_2030["2030_projected_total_new_2w_registrations"], 209_000
        )
        self.assertEqual(
            central_2030["2030_projected_new_e2w_registrations"], 135_900
        )
        self.assertAlmostEqual(
            central_2030["multiple_of_2030_projected_total_new_2w"],
            182_900.17408055527 / 209_000,
        )
        self.assertAlmostEqual(
            central_2030["multiple_of_2030_projected_new_e2w"],
            182_900.17408055527 / 135_900,
        )
        self.assertTrue(central_2030["full_replacement_hypothetical"])
        self.assertIn("not a forecast", central_2030["interpretation"])
        central_schedule = forced_retirement_schedule(
            self.cohorts, 2030, 2036, survival_case="central"
        )
        self.assertAlmostEqual(sum(central_schedule.values()), 509_687.2, places=0)

    def test_used_price_sample_medians_anchor_residual_sensitivity(self):
        rows = used_price_sample_summary_rows()
        by_definition = {row["sample_definition"]: row for row in rows}
        self.assertEqual(
            by_definition["all_usable_listings"]["median_asking_price_kes"],
            58_500,
        )
        self.assertEqual(
            by_definition["excluding_modified_2014_tvs"]["median_asking_price_kes"],
            55_000,
        )
        _, residual_rows = residual_value_rows(self.cohorts)
        self.assertEqual(
            {
                row["used_value_per_vehicle_kes"]
                for row in residual_rows
                if row["onset_year"] == 2030
                and row["survival_case"] == "central"
            },
            {40_000, 55_000, 58_500, 70_000, 100_000},
        )
        sample_anchor = next(
            row
            for row in residual_rows
            if row["onset_year"] == 2030
            and row["survival_case"] == "central"
            and row["used_value_per_vehicle_kes"] == 58_500
            and row["scrap_value_per_vehicle_kes"] == 10_000
        )
        self.assertAlmostEqual(
            sample_anchor["value_at_risk_kes"],
            sample_anchor["surviving_age_12_to_15_vehicles"] * 48_500,
            places=5,
        )

    def test_inspection_first_sensitivity_delays_age_rule_only(self):
        rows = roadworthiness_first_retirement_rows(self.cohorts)
        delayed = [
            row
            for row in rows
            if row["policy_onset_year"] == 2030
            and row["inspection_first_grace_years"] == 2
            and row["survival_case"] == "central"
        ]
        by_year = {row["year"]: row for row in delayed}
        self.assertEqual(by_year[2030]["estimated_age_rule_retirements"], 0)
        self.assertEqual(by_year[2031]["estimated_age_rule_retirements"], 0)
        self.assertAlmostEqual(
            by_year[2032]["estimated_age_rule_retirements"],
            forced_retirement_schedule(self.cohorts, 2032, 2032)[2032],
        )

    def test_credit_envelopes_keep_aggregate_and_channels_separate(self):
        rows = credit_exposure_rows(self.cohorts)
        aggregate = [
            row
            for row in rows
            if row["onset_year"] == 2030
            and row["year"] == 2030
            and row["survival_case"] == "central"
            and row["channel"] == "aggregate_envelope"
            and row["credit_share"] == 0.05
            and row["balance_per_loan_kes"] == 60_000
        ]
        self.assertEqual(len(aggregate), 1)
        self.assertAlmostEqual(
            aggregate[0]["stranded_balance_kes"],
            182_900.17408055527 * 0.05 * 60_000,
        )
        central_onset = [
            row
            for row in rows
            if row["onset_year"] == 2030
            and row["year"] == 2030
            and row["survival_case"] == "central"
            and row["channel"] == "aggregate_envelope"
        ]
        self.assertAlmostEqual(
            min(row["stranded_balance_kes"] for row in central_onset),
            182_900.17408055527 * 0.05 * 60_000,
        )
        self.assertAlmostEqual(
            max(row["stranded_balance_kes"] for row in central_onset),
            182_900.17408055527 * 0.15 * 120_000,
        )
        self.assertTrue(
            all(
                "not additive" in row["interpretation"]
                for row in rows
                if row["channel"] != "aggregate_envelope"
            )
        )

    def test_monte_carlo_is_seeded_and_returns_expected_quantiles(self):
        first = monte_carlo_summary(self.cohorts, iterations=250, seed=17)
        second = monte_carlo_summary(self.cohorts, iterations=250, seed=17)
        self.assertEqual(first, second)
        self.assertEqual(len(first), 29)
        self.assertEqual(
            {row["survival_case"] for row in first},
            {"central", "low_survival", "fixed_13_year", "not_applicable"},
        )
        fixed_13_retirements = [
            row
            for row in first
            if row["survival_case"] == "fixed_13_year"
            and "retirements" in row["measure"]
        ]
        self.assertTrue(
            all(row["p05"] == row["p50"] == row["p95"] == 0
                for row in fixed_13_retirements)
        )
        central_balance = next(
            row
            for row in first
            if row["survival_case"] == "central"
            and row["measure"] == "six_year_aggregate_stranded_balance_kes"
        )
        self.assertGreater(central_balance["p05"], 0)
        for row in first:
            self.assertLessEqual(row["p05"], row["p50"])
            self.assertLessEqual(row["p50"], row["p95"])

    def test_annual_fan_chart_has_a_row_per_year_and_measure(self):
        rows = monte_carlo_annual_fan_chart(
            self.cohorts, iterations=100, seed=19
        )
        self.assertEqual(len(rows), 72)
        self.assertEqual(
            {(row["onset_year"], row["survival_case"]) for row in rows},
            {
                (onset, case)
                for onset in (2028, 2030, 2032)
                for case in ("central", "low_survival", "fixed_13_year")
            },
        )
        for row in rows:
            self.assertLessEqual(
                row["aggregate_stranded_balance_p05_kes"],
                row["aggregate_stranded_balance_p50_kes"],
            )
            self.assertLessEqual(
                row["aggregate_stranded_balance_p50_kes"],
                row["aggregate_stranded_balance_p95_kes"],
            )


if __name__ == "__main__":
    unittest.main()
