"""Compare published shear summaries by process, exposure and bonding setting."""
from pathlib import Path

import pandas as pd
from reportlab.lib.colors import HexColor
from reportlab.pdfgen.canvas import Canvas

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "results"
SETTINGS = ["LL-10%", "LL", "NN", "HH", "HH+10%", "LH", "HL"]
PROCESSES = ["blade", "coating1", "coating2_flash"]
EXPOSURES = ["initial", "dry_heat", "humidity"]


def compare():
    source = pd.read_csv(ROOT / "data/strength.csv")
    design = pd.MultiIndex.from_product([PROCESSES, SETTINGS, EXPOSURES],
                                        names=["process", "setting", "stress"])
    groups = source.set_index(design.names)
    if not groups.index.is_unique or len(groups) != len(design) or len(design.difference(groups.index)):
        raise ValueError("The input must contain one summary for each experimental group.")
    groups = groups.reindex(design).reset_index()
    measures = ["mean_gf", "sd_gf"]
    ref = groups.loc[groups.process.eq("blade"), ["setting", "stress", *measures]]
    initial = groups.loc[groups.stress.eq("initial"), ["process", "setting", *measures]]
    joined = groups.merge(ref, on=["setting", "stress"], suffixes=("", "_blade"), validate="many_to_one")
    joined = joined.merge(initial, on=["process", "setting"], suffixes=("", "_initial"), validate="many_to_one")
    joined["delta_vs_blade_gf"] = joined.mean_gf - joined.mean_gf_blade
    joined["delta_vs_initial_gf"] = joined.mean_gf - joined.mean_gf_initial
    # Remove any gap already present at the same bonding setting before aging.
    initial_gap = joined.loc[joined.stress.eq("initial"), ["process", "setting", "delta_vs_blade_gf"]]
    joined = joined.merge(initial_gap.rename(columns={"delta_vs_blade_gf": "initial_gap_gf"}),
                          on=["process", "setting"], validate="many_to_one")
    joined["change_in_gap_gf"] = joined.delta_vs_blade_gf - joined.initial_gap_gf
    joined["sd_ratio_vs_blade"] = joined.sd_gf / joined.sd_gf_blade
    joined["sd_ratio_vs_initial"] = joined.sd_gf / joined.sd_gf_initial
    joined["observed_min_margin_gf"] = joined.min_gf - joined.minimum_requirement_gf
    return joined


def draw_chart(data, path):
    c = Canvas(str(path), pagesize=(550, 262), invariant=1)
    c.setTitle("Ball-shear differences relative to blade sawing")
    c.setFont("Helvetica-Bold", 15)
    c.drawString(24, 236, "Mean ball-shear difference from blade sawing")
    c.setFont("Helvetica", 10)
    c.drawString(24, 217, "Each point compares processes at the same bonding setting and exposure (gf).")
    for j, (stress, title) in enumerate(zip(EXPOSURES, ["Initial", "175 °C, 217 h", "85 °C, 85% RH, 24 h"])):
        origin = 72 + 160*j
        x = lambda value: origin + (value+2)*17
        c.setFillColor(HexColor("#17242c"))
        c.setFont("Helvetica-Bold", 10)
        c.drawString(origin, 191, title)
        for tick in [-2, 0, 2, 4, 6]:
            c.setStrokeColor(HexColor("#7c8588" if tick == 0 else "#dedede"))
            c.line(x(tick),58,x(tick),178)
            c.setFont("Helvetica", 8)
            c.drawCentredString(x(tick),44,str(tick))
        for i, setting in enumerate(SETTINGS):
            y = 172-i*18
            if j == 0:
                c.setFillColor(HexColor("#17242c"))
                c.setFont("Helvetica", 9)
                c.drawRightString(origin-7,y-3,setting)
            group = data[(data.setting==setting)&(data.stress==stress)].set_index("process")
            for process, color, offset in [("coating1","#146076",2.5),("coating2_flash","#993f27",-2.5)]:
                c.setFillColor(HexColor(color))
                pos = x(group.loc[process,"delta_vs_blade_gf"])
                if process == "coating1":
                    c.circle(pos,y+offset,3,stroke=0,fill=1)
                else:
                    c.rect(pos-2.7,y+offset-2.7,5.4,5.4,stroke=0,fill=1)
    c.setFont("Helvetica", 9)
    c.setFillColor(HexColor("#146076"))
    c.circle(72,19,3,stroke=0,fill=1)
    c.drawString(80,16,"Coating 1")
    c.setFillColor(HexColor("#993f27"))
    c.rect(183,16,6,6,stroke=0,fill=1)
    c.drawString(196,16,"Coating 2, Ar/O2 flash")
    c.save()


def main():
    OUT.mkdir(exist_ok=True)
    data = compare()
    data.to_csv(OUT/"matched-strength.csv", index=False, float_format="%.5f")
    summary = data.groupby(["process","stress"],sort=False).agg(
        settings=("setting","size"), minimum_difference_gf=("delta_vs_blade_gf","min"),
        maximum_difference_gf=("delta_vs_blade_gf","max"),
        median_absolute_difference_gf=("delta_vs_blade_gf", lambda v: v.abs().median()),
        median_sd_ratio_vs_blade=("sd_ratio_vs_blade","median"),
        smallest_observed_margin_gf=("observed_min_margin_gf","min"),
    )
    summary.to_csv(OUT/"setting-summary.csv",float_format="%.5f")
    aged = data.loc[data.process.ne("blade") & data.stress.ne("initial")]
    records = []
    for (process, stress), group in aged.groupby(["process", "stress"]):
        change = group.set_index("setting").change_in_gap_gf
        omitted = [change.drop(setting).median() for setting in change.index]
        records.append(dict(process=process, stress=stress, settings=len(change),
                            median_change_gf=change.median(),
                            omit_one_min_gf=min(omitted), omit_one_max_gf=max(omitted)))
    pd.DataFrame(records).to_csv(OUT/"aging-contrast.csv", index=False, float_format="%.5f")
    draw_chart(data, OUT/"matched-strength.pdf")


if __name__ == "__main__":
    main()
