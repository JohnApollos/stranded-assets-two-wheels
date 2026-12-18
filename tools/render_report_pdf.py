"""Build the working paper and consultation brief with Pandoc and XeLaTeX."""

from __future__ import annotations

import shutil
import subprocess
import tempfile
import os
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUTS = ROOT / "outputs"
TEMPLATE = ROOT / "tools" / "publication_template.tex"
FIGURES = (
    "forced_retirement_scenarios.svg",
    "replacement_scale_vs_2030_market.svg",
    "residual_value_sensitivity.svg",
    "annual_credit_exposure_fan_chart.svg",
    "market_price_affordability.svg",
)
RELEASES = (
    (
        OUTPUTS / "publication_report.md",
        OUTPUTS / "stranded-assets-two-wheels_v1.0_2026-12.pdf",
    ),
    (
        OUTPUTS / "consultation_brief.md",
        OUTPUTS / "consultation-brief_v1.0_2026-12.pdf",
    ),
)


def _convert_figures(build_dir: Path) -> None:
    from reportlab.graphics import renderPDF
    from svglib.fonts import register_font
    from svglib.svglib import svg2rlg

    font_dir = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"
    regular_font = font_dir / "arial.ttf"
    bold_font = font_dir / "arialbd.ttf"
    if not regular_font.is_file() or not bold_font.is_file():
        raise FileNotFoundError(f"Arial font files not found in {font_dir}")
    register_font("Arial", str(regular_font), rlgFontName="Arial")
    register_font(
        "Arial",
        str(bold_font),
        weight="bold",
        rlgFontName="Arial-Bold",
    )

    for index, filename in enumerate(FIGURES, start=1):
        source = OUTPUTS / filename
        if not source.is_file():
            raise FileNotFoundError(f"Required SVG figure not found: {source}")
        drawing = svg2rlg(str(source))
        if drawing is None or drawing.width <= 0 or drawing.height <= 0:
            raise ValueError(f"Could not convert SVG figure to vector drawing: {source}")
        drawing.initialFontName = "Arial"
        renderPDF.drawToFile(drawing, str(build_dir / f"figure{index}.pdf"))


def _render_one(
    source: Path,
    target: Path,
    build_dir: Path,
    pandoc: str,
) -> None:
    if not source.is_file():
        raise FileNotFoundError(f"Publication source not found: {source}")

    markdown = source.read_text(encoding="utf-8")
    for index, filename in enumerate(FIGURES, start=1):
        markdown = markdown.replace(
            f"({filename})",
            f"(figure{index}.pdf)",
        )
    prepared_source = build_dir / f"{source.stem}.md"
    prepared_source.write_text(markdown, encoding="utf-8")
    target.parent.mkdir(parents=True, exist_ok=True)

    command = [
        pandoc,
        str(prepared_source),
        "--from=markdown+raw_tex+tex_math_dollars+implicit_figures+pipe_tables",
        "--standalone",
        "--template",
        str(TEMPLATE),
        "--pdf-engine=xelatex",
        "--pdf-engine-opt=-interaction=nonstopmode",
        "--pdf-engine-opt=-halt-on-error",
        "--output",
        str(target),
    ]
    subprocess.run(command, cwd=build_dir, check=True)
    if not target.is_file() or target.stat().st_size == 0:
        raise RuntimeError(f"PDF renderer did not create a non-empty file: {target}")


def build() -> tuple[Path, Path]:
    pandoc = shutil.which("pandoc")
    if pandoc is None:
        raise RuntimeError("Pandoc is required to render the publication PDFs.")
    if shutil.which("xelatex") is None:
        raise RuntimeError("XeLaTeX is required to render the publication PDFs.")
    if not TEMPLATE.is_file():
        raise FileNotFoundError(f"XeLaTeX template not found: {TEMPLATE}")

    with tempfile.TemporaryDirectory(prefix="stranded-assets-pdf-") as directory:
        build_dir = Path(directory)
        _convert_figures(build_dir)
        for source, target in RELEASES:
            _render_one(source, target, build_dir, pandoc)

    return RELEASES[0][1], RELEASES[1][1]


if __name__ == "__main__":
    for pdf in build():
        print(f"Rendered {pdf}")
