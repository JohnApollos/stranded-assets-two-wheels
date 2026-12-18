"""Generate dependency-free SVG figures from the model's CSV outputs."""

from __future__ import annotations

import csv
from html import escape
from pathlib import Path


COLORS = {
    "central": "#165d91",
    "low_survival": "#d27a00",
    "fixed_13_year": "#777777",
    "used_ice_listing": "#3b7a57",
    "new_ice_dealer": "#165d91",
    "electric_complete_bike": "#ad4b17",
}

DASHES = {
    "central": "",
    "low_survival": "9 5",
    "fixed_13_year": "2 4",
    "used_ice_listing": "",
    "new_ice_dealer": "8 4",
    "electric_complete_bike": "2 4",
}

MARKERS = {
    "central": "circle",
    "low_survival": "square",
    "fixed_13_year": "triangle",
    "used_ice_listing": "circle",
    "new_ice_dealer": "square",
    "electric_complete_bike": "diamond",
}


def _read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as source_file:
        rows = list(csv.DictReader(source_file))
    if not rows:
        raise ValueError(f"No chart input rows in {path}")
    return rows


def _svg_document(title: str, description: str, body: str, width: int, height: int) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img">'
        f"<title>{escape(title)}</title><desc>{escape(description)}</desc>"
        f'<rect width="100%" height="100%" fill="#ffffff"/>'
        f'<style>text{{font-family:Arial,sans-serif;fill:#222}}'
        f'.muted{{fill:#666;font-size:12px}}.grid{{stroke:#d9dfe5;stroke-width:1}}'
        f'.axis{{stroke:#555;stroke-width:1.2}}</style>{body}</svg>'
    )


def _write_svg(path: Path, title: str, description: str, body: str, width: int, height: int) -> None:
    path.write_text(
        _svg_document(title, description, body, width, height),
        encoding="utf-8",
    )


def _text(x: float, y: float, label: str, size: int = 13, anchor: str = "start") -> str:
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-family="Arial" '
        f'font-size="{size * 1.5:.1f}" '
        f'text-anchor="{anchor}">{escape(label)}</text>'
    )


def _path_points(
    values: list[tuple[float, float]],
    x_map,
    y_map,
) -> str:
    return " ".join(
        f"{x_map(x):.1f},{y_map(y):.1f}" for x, y in values
    )


def _marker(x: float, y: float, shape: str, color: str, size: float = 4) -> str:
    if shape == "square":
        return (
            f'<rect x="{x - size:.1f}" y="{y - size:.1f}" '
            f'width="{2 * size:.1f}" height="{2 * size:.1f}" '
            f'fill="{color}" stroke="#222" stroke-width="0.8"/>'
        )
    if shape == "triangle":
        return (
            f'<path d="M {x:.1f} {y - size - 1:.1f} '
            f'L {x + size:.1f} {y + size:.1f} '
            f'L {x - size:.1f} {y + size:.1f} Z" '
            f'fill="{color}" stroke="#222" stroke-width="0.8"/>'
        )
    if shape == "diamond":
        return (
            f'<path d="M {x:.1f} {y - size - 1:.1f} '
            f'L {x + size + 1:.1f} {y:.1f} '
            f'L {x:.1f} {y + size + 1:.1f} '
            f'L {x - size - 1:.1f} {y:.1f} Z" '
            f'fill="{color}" stroke="#222" stroke-width="0.8"/>'
        )
    return (
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{size:.1f}" '
        f'fill="{color}" stroke="#222" stroke-width="0.8"/>'
    )


def write_retirement_chart(output_dir: Path) -> Path:
    rows = _read_rows(output_dir / "forced_retirement_scenarios.csv")
    onsets = sorted({int(row["onset_year"]) for row in rows})
    cases = ("central", "low_survival", "fixed_13_year")
    width, height = 1320, 560
    panel_width, panel_gap = 410, 20
    left, top, chart_width, chart_height = 58, 112, 325, 330
    body = _text(42, 38, "Estimated forced motorcycle retirements by year", 22)
    body += _text(
        42, 64,
        "Deterministic cohort estimates; survival and onset are conditional scenarios, not forecasts.",
        13,
    )
    for panel_index, onset in enumerate(onsets):
        x0 = left + panel_index * (panel_width + panel_gap)
        subset = [row for row in rows if int(row["onset_year"]) == onset]
        years = sorted({int(row["year"]) for row in subset})
        max_y = max(float(row["estimated_forced_retirements"]) for row in subset)
        max_y = max(max_y * 1.12, 1)
        x_map = lambda year: x0 + (year - years[0]) / max(years[-1] - years[0], 1) * chart_width
        y_map = lambda value: top + chart_height - value / max_y * chart_height
        body += _text(x0 + chart_width / 2, 94, f"Rule onset {onset}", 16, "middle")
        for tick in range(5):
            value = max_y * tick / 4
            y = y_map(value)
            body += f'<line x1="{x0}" y1="{y:.1f}" x2="{x0 + chart_width}" y2="{y:.1f}" class="grid"/>'
            body += _text(x0 - 8, y + 4, f"{value / 1000:.0f}k", 11, "end")
        body += f'<line x1="{x0}" y1="{top}" x2="{x0}" y2="{top + chart_height}" class="axis"/>'
        body += f'<line x1="{x0}" y1="{top + chart_height}" x2="{x0 + chart_width}" y2="{top + chart_height}" class="axis"/>'
        for year in years:
            body += _text(x_map(year), top + chart_height + 22, str(year), 11, "middle")
        for case in cases:
            series = sorted(
                (
                    int(row["year"]),
                    float(row["estimated_forced_retirements"]),
                )
                for row in subset
                if row["survival_case"] == case
            )
            points = _path_points(series, x_map, y_map)
            dash = DASHES[case]
            dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
            body += (
                f'<polyline points="{points}" fill="none" stroke="{COLORS[case]}" '
                f'stroke-width="2.6"{dash_attr}/>'
            )
            for year, value in series:
                body += _marker(
                    x_map(year),
                    y_map(value),
                    MARKERS[case],
                    COLORS[case],
                    3.2,
                )
    legend_y = 500
    for index, case in enumerate(cases):
        x = 420 + index * 190
        dash = DASHES[case]
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        body += f'<line x1="{x}" y1="{legend_y}" x2="{x + 28}" y2="{legend_y}" stroke="{COLORS[case]}" stroke-width="3"{dash_attr}/>'
        body += _marker(x + 14, legend_y, MARKERS[case], COLORS[case], 3.2)
        body += _text(x + 36, legend_y + 5, case.replace("_", " "), 12)
    body += _text(42, 540, "Vehicle count (thousands on y-axes); source cohorts end in 2025.", 12)
    path = output_dir / "forced_retirement_scenarios.svg"
    _write_svg(
        path,
        "Estimated forced motorcycle retirements",
        "Three panels compare annual retirement counts for 2028, 2030 and 2032 onset scenarios across central, low-survival and fixed-13-year survival cases.",
        body,
        width,
        height,
    )
    return path


def write_replacement_scale_chart(output_dir: Path) -> Path:
    rows = _read_rows(output_dir / "replacement_volume_vs_market.csv")
    central = sorted(
        (
            int(row["year"]),
            float(row["estimated_forced_retirements"]),
            int(row["2030_projected_total_new_2w_registrations"]),
            int(row["2030_projected_new_e2w_registrations"]),
        )
        for row in rows
        if row["survival_case"] == "central"
    )
    if not central:
        raise ValueError("No central-case replacement-scale rows to chart")

    width, height = 1120, 620
    left, top, plot_width, plot_height = 100, 120, 940, 365
    maximum = max(
        max(row[1] for row in central),
        central[0][2],
    ) * 1.12
    y_map = lambda value: top + plot_height - value / maximum * plot_height
    x_center = lambda index: left + (index + 0.5) * plot_width / len(central)
    body = _text(38, 40, "Retirement volume versus EPRA's projected 2030 market", 22)
    body += _text(
        38,
        68,
        "2030-onset central case; bars are forced retirements, not forecast purchases.",
        13,
    )
    for tick in range(5):
        value = maximum * tick / 4
        y = y_map(value)
        body += (
            f'<line x1="{left}" y1="{y:.1f}" '
            f'x2="{left + plot_width}" y2="{y:.1f}" class="grid"/>'
        )
        body += _text(left - 12, y + 4, f"{value / 1000:.0f}k", 11, "end")
    body += (
        f'<line x1="{left}" y1="{top}" x2="{left}" '
        f'y2="{top + plot_height}" class="axis"/>'
    )
    body += (
        f'<line x1="{left}" y1="{top + plot_height}" '
        f'x2="{left + plot_width}" y2="{top + plot_height}" class="axis"/>'
    )
    total_new_2w = central[0][2]
    new_e2w = central[0][3]
    for value, color, dash, label in (
        (total_new_2w, "#222222", "8 5", "2030 projected total new 2W"),
        (new_e2w, "#666666", "2 4", "2030 projected new E2W"),
    ):
        y = y_map(value)
        body += (
            f'<line x1="{left}" y1="{y:.1f}" x2="{left + plot_width}" '
            f'y2="{y:.1f}" stroke="{color}" stroke-width="2.4" '
            f'stroke-dasharray="{dash}"/>'
        )
        body += _text(left + plot_width - 4, y - 7, f"{label}: {value:,}", 12, "end")

    bar_width = 56
    for index, (year, retirements, _, _) in enumerate(central):
        x = x_center(index) - bar_width / 2
        y = y_map(retirements)
        body += (
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_width}" '
            f'height="{top + plot_height - y:.1f}" fill="#888888" '
            f'stroke="#333333" stroke-width="1">'
            f'<title>{year}: {retirements:,.0f} forced retirements</title></rect>'
        )
        body += _text(x_center(index), y - 8, f"{retirements / 1000:.0f}k", 11, "middle")
        body += _text(x_center(index), top + plot_height + 22, str(year), 12, "middle")

    body += _text(left + plot_width / 2, 535, "Calendar year", 13, "middle")
    body += _text(
        38,
        570,
        "2030 denominators are EPRA projections. 2025 actuals remain scale context; full replacement is hypothetical.",
        12,
    )
    path = output_dir / "replacement_scale_vs_2030_market.svg"
    _write_svg(
        path,
        "Retirement volume versus projected 2030 new-bike market",
        "Bars show central estimated forced retirements under a 2030 onset from 2030 to 2036. Dashed lines show EPRA's projected 2030 total new two-wheeler and electric two-wheeler registrations. Forced retirements are not a forecast of replacement purchases.",
        body,
        width,
        height,
    )
    return path


def write_credit_fan_chart(output_dir: Path) -> Path:
    rows = _read_rows(output_dir / "annual_exposure_fan_chart.csv")
    onsets = sorted({int(row["onset_year"]) for row in rows})
    cases = ("central", "low_survival", "fixed_13_year")
    width, height = 1320, 550
    panel_width, panel_gap = 410, 20
    left, top, chart_width, chart_height = 60, 120, 325, 300
    body = _text(42, 38, "Annual stranded-balance scenario fan", 22)
    body += _text(
        42, 64,
        "Conditional on onset and survival case; bands sample assumed credit share and balance only.",
        13,
    )
    for panel_index, onset in enumerate(onsets):
        x0 = left + panel_index * (panel_width + panel_gap)
        subset = [row for row in rows if int(row["onset_year"]) == onset]
        years = sorted({int(row["year"]) for row in subset})
        max_y = max(
            float(row["aggregate_stranded_balance_p95_kes"])
            for row in subset
        ) / 1e9
        max_y = max(max_y * 1.1, 0.1)
        x_map = lambda year: x0 + (year - years[0]) / max(years[-1] - years[0], 1) * chart_width
        y_map = lambda value: top + chart_height - value / max_y * chart_height
        body += _text(x0 + chart_width / 2, 100, f"Rule onset {onset}", 16, "middle")
        for tick in range(5):
            value = max_y * tick / 4
            y = y_map(value)
            body += f'<line x1="{x0}" y1="{y:.1f}" x2="{x0 + chart_width}" y2="{y:.1f}" class="grid"/>'
            body += _text(x0 - 8, y + 4, f"{value:.1f}", 11, "end")
        body += f'<line x1="{x0}" y1="{top}" x2="{x0}" y2="{top + chart_height}" class="axis"/>'
        body += f'<line x1="{x0}" y1="{top + chart_height}" x2="{x0 + chart_width}" y2="{top + chart_height}" class="axis"/>'
        for year in years:
            body += _text(x_map(year), top + chart_height + 22, str(year), 11, "middle")
        for case in cases:
            series = sorted(
                (
                    int(row["year"]),
                    float(row["aggregate_stranded_balance_p05_kes"]) / 1e9,
                    float(row["aggregate_stranded_balance_p50_kes"]) / 1e9,
                    float(row["aggregate_stranded_balance_p95_kes"]) / 1e9,
                )
                for row in subset
                if row["survival_case"] == case
            )
            upper = [(year, p95) for year, _, _, p95 in series]
            lower = [(year, p05) for year, p05, _, _ in reversed(series)]
            band = _path_points(upper + lower, x_map, y_map)
            case_color = COLORS[case]
            band_color = {
                "central": "#bdbdbd",
                "low_survival": "#d2d2d2",
                "fixed_13_year": "#e6e6e6",
            }[case]
            body += (
                f'<polygon points="{band}" fill="{band_color}" '
                f'fill-opacity="0.55" stroke="none"/>'
            )
            median = _path_points(
                [(year, p50) for year, _, p50, _ in series],
                x_map,
                y_map,
            )
            dash = DASHES[case]
            dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
            body += (
                f'<polyline points="{median}" fill="none" stroke="{case_color}" '
                f'stroke-width="2.7"{dash_attr}/>'
            )
            for year, _, p50, _ in series:
                body += _marker(
                    x_map(year),
                    y_map(p50),
                    MARKERS[case],
                    case_color,
                    3.1,
                )
    legend_y = 470
    for index, case in enumerate(cases):
        x = 420 + index * 190
        dash = DASHES[case]
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        body += f'<line x1="{x}" y1="{legend_y}" x2="{x + 28}" y2="{legend_y}" stroke="{COLORS[case]}" stroke-width="3"{dash_attr}/>'
        body += _marker(x + 14, legend_y, MARKERS[case], COLORS[case], 3.2)
        body += _text(x + 36, legend_y + 5, case.replace("_", " "), 12)
    body += _text(42, 525, "KSh billion on y-axes; shading is p05–p95 and line is p50 of the discrete assumption grid.", 12)
    path = output_dir / "annual_credit_exposure_fan_chart.svg"
    _write_svg(
        path,
        "Annual stranded-balance scenario fan",
        "Three onset-year panels show p05 to p95 bands and p50 median for central, low-survival and fixed-13-year survival cases. Bands are conditional scenario envelopes, not forecasts.",
        body,
        width,
        height,
    )
    return path


def write_price_affordability_chart(output_dir: Path) -> Path:
    rows = _read_rows(output_dir / "market_price_affordability_summary.csv")
    width = 1400
    left, top, plot_width, row_gap = 430, 125, 880, 25
    height = max(550, top + len(rows) * row_gap + 100)
    maximum = 36.0
    body = _text(35, 40, "Observed asking/list prices versus modeled net income", 22)
    body += _text(
        35, 67,
        "Each interval spans the eight constructed income cases; it is not a rider affordability distribution.",
        13,
    )
    x_map = lambda value: left + value / maximum * plot_width
    for tick in range(0, 37, 6):
        x = x_map(tick)
        body += f'<line x1="{x:.1f}" y1="{top - 15}" x2="{x:.1f}" y2="{top + row_gap * len(rows)}" class="grid"/>'
        body += _text(x, top + row_gap * len(rows) + 22, str(tick), 11, "middle")
    for index, row in enumerate(rows):
        y = top + index * row_gap
        category = row["price_category"]
        color = COLORS[category]
        vehicle = str(row["vehicle"])
        price = int(row["price_kes"])
        body += _text(left - 14, y + 5, f"{vehicle} — KSh {price:,}", 12, "end")
        low = float(row["minimum_months"])
        high = float(row["maximum_months"])
        dash = DASHES[category]
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        body += (
            f'<line x1="{x_map(low):.1f}" y1="{y}" x2="{x_map(high):.1f}" y2="{y}" '
            f'stroke="{color}" stroke-width="7" stroke-linecap="butt"{dash_attr}>'
            f'<title>{escape(str(row["observation_id"]))}: {low:.2f} to {high:.2f} months</title></line>'
        )
        body += _marker(x_map(low), y, MARKERS[category], color, 4)
        body += _marker(x_map(high), y, MARKERS[category], color, 4)
    body += f'<line x1="{left}" y1="{top + row_gap * len(rows)}" x2="{left + plot_width}" y2="{top + row_gap * len(rows)}" class="axis"/>'
    body += _text(left + plot_width / 2, height - 20, "Months of modeled net income", 13, "middle")
    legend_y = height - 45
    for index, category in enumerate(("used_ice_listing", "new_ice_dealer", "electric_complete_bike")):
        x = left + index * 260
        body += f'<rect x="{x}" y="{legend_y - 10}" width="18" height="12" fill="{COLORS[category]}"/>'
        body += _text(x + 26, legend_y, category.replace("_", " "), 12)
    path = output_dir / "market_price_affordability.svg"
    _write_svg(
        path,
        "Observed prices and modeled affordability",
        "Horizontal ranges compare used-bike asking prices, dealer list prices for new ICE motorcycles, and secondary reported electric motorcycle prices with eight constructed monthly-net-income scenarios.",
        body,
        width,
        height,
    )
    return path


def write_residual_value_chart(output_dir: Path) -> Path:
    rows = _read_rows(output_dir / "residual_value_scenarios.csv")
    rows = [
        row
        for row in rows
        if row["onset_year"] == "2030" and row["survival_case"] == "central"
    ]
    scrap_values = sorted({int(row["scrap_value_per_vehicle_kes"]) for row in rows})
    used_values = sorted({int(row["used_value_per_vehicle_kes"]) for row in rows})
    width, height = 1080, 430
    left, top, plot_width, plot_height = 95, 100, 900, 230
    maximum = max(float(row["value_at_risk_kes"]) for row in rows) / 1e9 * 1.08
    x_center = lambda index: left + (index + 0.5) * plot_width / len(scrap_values)
    y_map = lambda value: top + plot_height - value / maximum * plot_height
    body = _text(38, 40, "2030 central-case cohort value at risk", 22)
    body += _text(
        38, 67,
        "Age-12–15 survivor count × (assumed used value − assumed scrap value); zero scrap is theoretical.",
        13,
    )
    for tick in range(5):
        value = maximum * tick / 4
        y = y_map(value)
        body += f'<line x1="{left}" y1="{y:.1f}" x2="{left + plot_width}" y2="{y:.1f}" class="grid"/>'
        body += _text(left - 12, y + 4, f"{value:.0f}", 11, "end")
    body += f'<line x1="{left}" y1="{top}" x2="{left}" y2="{top + plot_height}" class="axis"/>'
    bar_width = 28
    colors = ("#222222", "#4b4b4b", "#777777", "#aaaaaa", "#dddddd")
    outline_dashes = ("", "5 2", "2 2", "8 2 2 2", "1 2")
    for group_index, scrap in enumerate(scrap_values):
        for used_index, used in enumerate(used_values):
            row = next(
                row for row in rows
                if int(row["scrap_value_per_vehicle_kes"]) == scrap
                and int(row["used_value_per_vehicle_kes"]) == used
            )
            value = float(row["value_at_risk_kes"]) / 1e9
            x = (
                x_center(group_index)
                + (used_index - (len(used_values) - 1) / 2) * (bar_width + 5)
                - bar_width / 2
            )
            y = y_map(value)
            body += (
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_width}" '
                f'height="{top + plot_height - y:.1f}" fill="{colors[used_index]}" '
                f'stroke="#222" stroke-width="1" '
                f'stroke-dasharray="{outline_dashes[used_index]}">'
                f'<title>Used KSh {used:,}; scrap KSh {scrap:,}; at risk KSh {value:.2f}bn</title></rect>'
            )
        body += _text(x_center(group_index), top + plot_height + 23, f"{scrap:,}", 12, "middle")
    for index, used in enumerate(used_values):
        x = 130 + index * 185
        body += f'<rect x="{x}" y="390" width="17" height="13" fill="{colors[index]}"/>'
        body += _text(x + 25, 401, f"used KSh {used:,}", 12)
    body += _text(left + plot_width / 2, 375, "Assumed scrap value per bike (KSh; 0 = theoretical bound)", 13, "middle")
    path = output_dir / "residual_value_sensitivity.svg"
    _write_svg(
        path,
        "Residual-value sensitivity",
        "Grouped bars show gross value at risk for the estimated 2030 central age-12 to 15 cohort across assumed used and scrap prices. Values are scenario proxies, not observed market repricing.",
        body,
        width,
        height,
    )
    return path


def generate_charts(output_dir: Path) -> list[Path]:
    return [
        write_retirement_chart(output_dir),
        write_replacement_scale_chart(output_dir),
        write_credit_fan_chart(output_dir),
        write_price_affordability_chart(output_dir),
        write_residual_value_chart(output_dir),
    ]
