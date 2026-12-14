"""Recalculate surface ratios and draw the comparison for the matched tests."""
import csv
from decimal import Decimal
from pathlib import Path

from reportlab.lib import colors
from reportlab.pdfgen.canvas import Canvas


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "results"
LIMIT = 0.15


def ratio_bounds(fluorine, oxygen):
    """Allow half a unit in the last digit retained for each atomic percentage."""
    f, o = Decimal(fluorine), Decimal(oxygen)
    df = Decimal(1).scaleb(f.as_tuple().exponent) / 2
    do = Decimal(1).scaleb(o.as_tuple().exponent) / 2
    if o <= do or f < 0:
        raise ValueError("Expected nonnegative F and a positive lower oxygen bound")
    lower = max(0, f - df) / (o + do)
    upper = (f + df) / (o - do)
    if upper < Decimal(str(LIMIT)):
        decision = "below"
    elif lower >= Decimal(str(LIMIT)):
        decision = "at or above"
    else:
        decision = "unresolved"
    return f"{lower:.6f}", f"{upper:.6f}", decision


def main():
    OUT.mkdir(exist_ok=True)
    with (ROOT / "data/chemistry.csv").open(newline="") as source:
        rows = list(csv.DictReader(source))
    for row in rows:
        row["calculated_f_o"] = f"{float(row['f_at_pct']) / float(row['o_at_pct']):.5f}"
        reported = float(row["reported_f_o"])
        row["reported_vs_limit"] = "below" if reported < LIMIT else "above" if reported > LIMIT else "at boundary"
        row["rounding_low"], row["rounding_high"], row["rounding_vs_limit"] = ratio_bounds(
            row["f_at_pct"], row["o_at_pct"]
        )
    with (OUT / "surface-ratios.csv").open("w", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    plot = Canvas(str(OUT / "surface-chemistry.pdf"), pagesize=(540, 285), invariant=1)
    plot.setTitle("Measured fluorine-to-oxygen ratios on aluminum pads")
    plot.setFont("Helvetica-Bold", 15)
    plot.drawString(28, 251, "Measured fluorine-to-oxygen ratios on aluminum pads")
    plot.setFont("Helvetica", 10)
    plot.drawString(28, 232, "Matched process conditions from slide 11. Values are the authors' rounded ratios.")
    left, width = 191, 285
    x = lambda ratio: left + width * ratio / 0.20
    plot.setDash(3, 3)
    plot.setStrokeColor(colors.Color(.5,.5,.5))
    plot.line(x(LIMIT),67,x(LIMIT),193)
    plot.setDash()
    plot.setFont("Helvetica", 9)
    plot.drawCentredString(x(LIMIT),199,"Reported criterion < 0.15")
    for level in range(5):
        ratio = level * .05
        plot.line(x(ratio),60,x(ratio),64)
        plot.drawCentredString(x(ratio),45,f"{ratio:.2f}")
    plot.line(left,64,x(.2),64)
    plot.drawCentredString(left+width/2,28,"F/O atomic ratio")
    for y,process,label in [(169,"reference","Reference"),(131,"coating1","Coating 1"),(93,"coating2_flash","Coating 2 + Ar/O2 flash")]:
        plot.setFillColor(colors.black)
        plot.setFont("Helvetica", 11)
        plot.drawString(28,y,label)
        for row in rows:
            if row["panel"] != "methods" or row["process"] != process:
                continue
            edx = row["method"] == "EDX"
            pos = x(float(row["reported_f_o"]))
            yy = y + (7 if edx else -7)
            plot.setFillColor(colors.HexColor("#145880" if edx else "#993E20"))
            if edx:
                plot.circle(pos,yy,3.2,stroke=0,fill=1)
            else:
                plot.rect(pos-3,yy-3,6,6,stroke=0,fill=1)
            plot.setFont("Helvetica",9)
            plot.drawString(pos+6,yy-3,f"{row['method']} {row['reported_f_o']}")
    plot.showPage()
    plot.save()


if __name__ == "__main__":
    main()
