"""Step 3 - render the workbook to PDF and cut the screenshots."""
import os, subprocess, glob
from PIL import Image

BASE = "/downloads/supply-chain-operations-analysis"
SHOTS = os.path.join(BASE, "screenshots")
os.makedirs(SHOTS, exist_ok=True)
for f in glob.glob(os.path.join(SHOTS, "*.png")):
    os.remove(f)

pdf_dir = "/tmp/render_sc_shots"
subprocess.run(["rm", "-rf", pdf_dir], check=True)
os.makedirs(pdf_dir, exist_ok=True)
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", pdf_dir,
                os.path.join(BASE, "Supply_Chain_Operations_Dashboard.xlsx")],
               check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
pdf = os.path.join(pdf_dir, "Supply_Chain_Operations_Dashboard.pdf")
subprocess.run(["pdftoppm", "-r", "200", "-png", pdf, os.path.join(pdf_dir, "pg")], check=True)

pages = sorted(glob.glob(os.path.join(pdf_dir, "pg-*.png")))
print("pages:", len(pages))


def crop(src, name, x0, y0, x1, y1):
    im = Image.open(src)
    w, h = im.size
    out = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
    out.save(os.path.join(SHOTS, name), "PNG", optimize=True)
    print(name, out.size)


crop(pages[0], "01_dashboard_full.png", 0.0, 0.0, 1.0, 0.93)
crop(pages[0], "02_kpi_tiles.png", 0.0, 0.08, 1.0, 0.185)
crop(pages[0], "03_late_rate_by_shipping_mode.png", 0.005, 0.195, 0.325, 0.535)
crop(pages[0], "04_delivery_outcome_mix.png", 0.335, 0.195, 0.655, 0.535)
crop(pages[0], "05_days_early_or_late.png", 0.665, 0.195, 0.995, 0.535)
crop(pages[0], "06_monthly_sales.png", 0.005, 0.562, 0.325, 0.905)
crop(pages[0], "07_sales_on_late_lines_by_region.png", 0.335, 0.562, 0.655, 0.905)
crop(pages[1], "08_pivot_summary.png", 0.02, 0.03, 0.98, 0.95)
