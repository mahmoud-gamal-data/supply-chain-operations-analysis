"""Step 2 - build the Supply Chain Operations Analysis workbook (native Excel charts)."""
import json, os
import pandas as pd
import xlsxwriter

BASE = "/downloads/supply-chain-operations-analysis"
CLEAN = os.path.join(BASE, "data/cleaned")
m = json.load(open(os.path.join(CLEAN, "metrics.json")))
log = pd.read_csv(os.path.join(CLEAN, "cleaning_log.csv"))

XLSX = os.path.join(BASE, "Supply_Chain_Operations_Dashboard.xlsx")

NAVY = "#17324D"
TEAL = "#2E9CA6"
ORANGE = "#E8833A"
RED = "#C0504D"
GREY = "#F2F4F7"
MIDGREY = "#8C97A8"
WHITE = "#FFFFFF"

wb = xlsxwriter.Workbook(XLSX, {"constant_memory": False})
wb.set_properties({
    "title": "Supply Chain Operations Analysis - Delivery Performance 2015-2017",
    "subject": "DataCo published supply chain order data",
    "author": "Mahmoud Gamal",
    "company": "Portfolio project",
    "comments": "Built from the DataCo Smart Supply Chain dataset (Mendeley Data, CC BY 4.0).",
})

F = {}
F["title"] = wb.add_format({"font_name": "Calibri", "font_size": 26, "bold": True, "font_color": WHITE,
                            "bg_color": NAVY, "valign": "vcenter", "indent": 1})
F["subtitle"] = wb.add_format({"font_name": "Calibri", "font_size": 10, "font_color": WHITE,
                               "bg_color": NAVY, "valign": "vcenter", "indent": 1})
F["section"] = wb.add_format({"font_name": "Calibri", "font_size": 11, "bold": True, "font_color": NAVY,
                              "bg_color": GREY, "valign": "vcenter", "indent": 1, "bottom": 1,
                              "bottom_color": TEAL})
F["kpi_val"] = wb.add_format({"font_name": "Calibri", "font_size": 22, "bold": True, "font_color": NAVY,
                              "bg_color": WHITE, "align": "center", "valign": "vcenter",
                              "top": 2, "top_color": TEAL, "left": 1, "left_color": "#DDE3EC",
                              "right": 1, "right_color": "#DDE3EC"})
F["kpi_lab"] = wb.add_format({"font_name": "Calibri", "font_size": 9, "font_color": MIDGREY, "bg_color": WHITE,
                              "align": "center", "valign": "top", "left": 1, "left_color": "#DDE3EC",
                              "right": 1, "right_color": "#DDE3EC", "bottom": 1, "bottom_color": "#DDE3EC"})
F["kpi_sub"] = wb.add_format({"font_name": "Calibri", "font_size": 8, "font_color": "#5A6474", "bg_color": WHITE,
                              "align": "center", "valign": "top", "left": 1, "left_color": "#DDE3EC",
                              "right": 1, "right_color": "#DDE3EC", "bottom": 1, "bottom_color": "#DDE3EC"})
F["h"] = wb.add_format({"font_name": "Calibri", "font_size": 10, "bold": True, "font_color": WHITE,
                        "bg_color": NAVY, "align": "center", "valign": "vcenter", "border": 1,
                        "border_color": "#DDE3EC", "text_wrap": True})
F["hl"] = wb.add_format({"font_name": "Calibri", "font_size": 10, "bold": True, "font_color": WHITE,
                         "bg_color": NAVY, "valign": "vcenter", "border": 1, "border_color": "#DDE3EC",
                         "text_wrap": True})
F["t"] = wb.add_format({"font_name": "Calibri", "font_size": 10, "border": 1, "border_color": "#DDE3EC",
                        "valign": "vcenter"})
F["tn"] = wb.add_format({"font_name": "Calibri", "font_size": 10, "border": 1, "border_color": "#DDE3EC",
                         "num_format": "#,##0", "valign": "vcenter"})
F["td"] = wb.add_format({"font_name": "Calibri", "font_size": 10, "border": 1, "border_color": "#DDE3EC",
                         "num_format": "#,##0.0", "valign": "vcenter"})
F["tp"] = wb.add_format({"font_name": "Calibri", "font_size": 10, "border": 1, "border_color": "#DDE3EC",
                         "num_format": "0.0", "valign": "vcenter"})
F["tm"] = wb.add_format({"font_name": "Calibri", "font_size": 10, "border": 1, "border_color": "#DDE3EC",
                         "num_format": "$#,##0", "valign": "vcenter"})
F["blocktitle"] = wb.add_format({"font_name": "Calibri", "font_size": 11, "bold": True, "font_color": NAVY,
                                 "bg_color": "#DCE6F2", "valign": "vcenter", "indent": 1, "border": 1,
                                 "border_color": "#B7C7DE"})
F["fields"] = wb.add_format({"font_name": "Calibri", "font_size": 9, "italic": True, "font_color": "#44546A",
                             "bg_color": "#F7F9FC", "valign": "vcenter", "indent": 1, "border": 1,
                             "border_color": "#DDE3EC"})
F["note"] = wb.add_format({"font_name": "Calibri", "font_size": 9, "font_color": "#44546A", "text_wrap": True,
                           "valign": "top"})
F["sheet_title"] = wb.add_format({"font_name": "Calibri", "font_size": 16, "bold": True, "font_color": NAVY})

# ------------------------------------------------------------------ Dashboard
dash = wb.add_worksheet("Dashboard")
dash.hide_gridlines(2)
dash.set_column(0, 17, 12)
dash.set_row(0, 34)
dash.set_row(1, 18)
dash.set_row(2, 6)
dash.set_paper(8)
dash.set_landscape()
dash.set_margins(0.2, 0.2, 0.25, 0.2)
dash.fit_to_pages(1, 1)
dash.set_header("&L&8Supply Chain Operations Analysis&R&8DataCo order data, Jan 2015 - Jan 2018")
dash.set_footer("&L&8{:,} order lines | {:,} orders&R&8Page &P of &N".format(m["clean_rows"], m["orders"]))

dash.merge_range(0, 0, 0, 17, "Supply Chain Operations Analysis  |  Delivery Performance, 2015-2017", F["title"])
dash.merge_range(1, 0, 1, 17,
                 "Source: DataCo Smart Supply Chain dataset (Mendeley Data, DOI 10.17632/8gx2fvg2k6.5, CC BY 4.0)  |  "
                 "{:,} order lines, {:,} orders, 1 Jan 2015 - 31 Jan 2018  |  every figure computed from the raw file".format(
                     m["clean_rows"], m["orders"]), F["subtitle"])

tiles = [
    ("{:,}".format(m["clean_rows"]), "Order lines analysed", "{:,} distinct orders".format(m["orders"])),
    ("{:.1f}%".format(m["late_rate"]), "Late delivery rate", "{:,} lines arrived after the promised window".format(m["late_lines"])),
    ("${:,.1f}M".format(m["late_sales"] / 1e6), "Sales on late lines", "{:.1f}% of ${:,.1f}M total sales".format(m["late_sales_share"], m["sales_total"] / 1e6)),
    ("{:.1f}%".format(m["on_time_rate"]), "Delivered exactly on time", "another {:.1f}% arrived early".format(m["advance_rate"])),
    ("{:,.0f} day".format(m["median_delay_late"]), "Median lateness when late", "{:.2f} days average across late lines".format(m["avg_delay_late"])),
    ("{:.1f}%".format(m["margin"]), "Gross margin on sales", "${:,.2f}M profit on ${:,.2f}M sales".format(m["profit_total"] / 1e6, m["sales_total"] / 1e6)),
]
for i, (val, lab, sub) in enumerate(tiles):
    c0 = i * 3
    dash.merge_range(4, c0, 4, c0 + 2, val, F["kpi_val"])
    dash.merge_range(5, c0, 5, c0 + 2, lab, F["kpi_lab"])
    dash.merge_range(6, c0, 6, c0 + 2, sub, F["kpi_sub"])
dash.set_row(4, 32)
dash.set_row(5, 15)
dash.set_row(6, 15)
dash.set_row(7, 8)

dash.merge_range(8, 0, 8, 17, "DELIVERY PROMISE  |  what was promised against what happened", F["section"])
dash.merge_range(24, 0, 24, 17, "COMMERCIAL IMPACT  |  where the late volume and the money sit", F["section"])
for r in list(range(9, 24)) + list(range(25, 40)):
    dash.set_row(r, 21.5)

# ------------------------------------------------------------------ Pivot summary
pv = wb.add_worksheet("Pivot_Summary")
pv.hide_gridlines(2)
pv.set_column(0, 0, 26)
pv.set_column(1, 9, 15)
pv.set_zoom(90)
pv.set_paper(8)
pv.set_landscape()
pv.fit_to_pages(1, 0)
pv.write(0, 0, "Pivot_Summary  -  every dashboard number, with its row / column / value fields", F["sheet_title"])
pv.merge_range(1, 0, 1, 8,
               "Counts are order lines unless a block says otherwise. 'Late' means the actual shipping days exceeded the scheduled shipping days "
               "(the same rule the source file's Delivery Status uses); 'cancelled' lines are excluded from delay statistics.",
               F["note"])

row = 3
ranges = {}


def block(title, fields, header, rows, col_types, key):
    global row
    pv.merge_range(row, 0, row, max(len(header) - 1, 8), title, F["blocktitle"])
    pv.set_row(row, 20)
    row += 1
    pv.merge_range(row, 0, row, max(len(header) - 1, 8), fields, F["fields"])
    row += 1
    for j, htxt in enumerate(header):
        pv.write(row, j, htxt, F["hl"] if j == 0 else F["h"])
    pv.set_row(row, 28)
    row += 1
    start = row
    for rec in rows:
        for j, val in enumerate(rec):
            t = col_types[j]
            fmt = {"t": F["t"], "n": F["tn"], "d": F["td"], "p": F["tp"], "m": F["tm"]}[t]
            pv.write(row, j, val, fmt)
        row += 1
    ranges[key] = (start, row - 1)
    row += 2


# Block 1: status by mode matrix
mat = m["status_matrix"]
order = m["mode"]
b1_rows = []
for i, mode in enumerate(mat["index"]):
    vals = mat["data"][i]
    b1_rows.append([mode] + vals + [sum(vals)])
b1_rows.append(["Total"] + [sum(r[j] for r in mat["data"]) for j in range(len(mat["columns"]))] + [m["clean_rows"]])
block("Block 1  -  Delivery outcome by shipping mode",
      "Rows: shipping_mode   |   Columns: delivery_status   |   Values: count of order_line_id",
      ["Shipping mode"] + mat["columns"] + ["Total lines"],
      b1_rows, ["t"] + ["n"] * (len(mat["columns"]) + 1), "b1")

# Block 2: mode performance
sm_rows = []
for r in order:
    sm_rows.append([r["shipping_mode"], r["lines"], r["share_lines"], r["late"], r["late_rate"],
                    r["avg_sched"], r["avg_act"], r["margin"]])
block("Block 2  -  Shipping mode performance",
      "Rows: shipping_mode   |   Columns: none   |   Values: count of order_line_id, share of lines, sum of late, late / lines, average scheduled days, average actual days, profit / sales",
      ["Shipping mode", "Lines", "Share of lines %", "Late lines", "Late rate %",
       "Avg scheduled days", "Avg actual days", "Margin %"],
      sm_rows, ["t", "n", "p", "n", "p", "d", "d", "p"], "b2")

# Block 3: outcome mix
st_rows = [[r["delivery_status"], r["lines"], r["share"], round(r["sales"], 2), r["margin"],
            "{}  {:.1f}%".format(r["delivery_status"], r["share"])] for r in m["status_mix"]]
block("Block 3  -  Delivery outcome mix",
      "Rows: delivery_status   |   Columns: none   |   Values: count of order_line_id, share of lines, sum of sales, profit / sales",
      ["Delivery status", "Lines", "Share %", "Sales", "Margin %", "Legend label"],
      st_rows, ["t", "n", "p", "m", "p", "t"], "b3")

# Block 4: delay distribution
dl_rows = [[int(r["delay_days"]), r["lines"], r["share"], r["cum_share"]] for r in m["delay"]]
block("Block 4  -  Days early or late against the promised window (delivered lines only)",
      "Rows: delay_days (actual - scheduled)   |   Columns: none   |   Values: count of order_line_id, share of delivered lines, running share",
      ["Delay days", "Lines", "Share %", "Cumulative %"],
      dl_rows, ["n", "n", "p", "p"], "b4")

# Block 5: monthly
mo_rows = [[r["label"], r["order_month"], r["orders"], r["lines"], round(r["sales"], 2), r["late_rate"], r["comparable"]]
           for r in m["month"]]
block("Block 5  -  Monthly volume and sales",
      "Rows: order_month   |   Columns: none   |   Values: distinct order_id, count of order_line_id, sum of sales, late / lines.  "
      "'Comparable' = yes for Jan 2015 - Sep 2017; from Oct 2017 the file switches to one line per order, so later months are not comparable.",
      ["Month", "Month key", "Orders", "Order lines", "Sales", "Late rate %", "Comparable"],
      mo_rows, ["t", "t", "n", "n", "m", "p", "t"], "b5")

# Block 6: market
mk_rows = [[r["market"], r["lines"], r["late_rate"], round(r["sales"], 2), round(r["late_sales"], 2),
            r["late_sales_share"], r["margin"]] for r in m["market"]]
block("Block 6  -  Delivery performance by market",
      "Rows: market   |   Columns: none   |   Values: count of order_line_id, late / lines, sum of sales, sum of sales on late lines, profit / sales",
      ["Market", "Lines", "Late rate %", "Sales", "Sales on late lines", "Late share of sales %", "Margin %"],
      mk_rows, ["t", "n", "p", "m", "m", "p", "p"], "b6")

# Block 7: region revenue at risk (top 10)
rg_rows = [[r["order_region"], r["lines"], r["late_rate"], round(r["sales"], 2), round(r["late_sales"], 2)]
           for r in m["region"][:10]]
block("Block 7  -  Sales on late lines by order region (top 10)",
      "Rows: order_region   |   Columns: none   |   Values: count of order_line_id, late / lines, sum of sales, sum of sales on late lines",
      ["Order region", "Lines", "Late rate %", "Sales", "Sales on late lines"],
      rg_rows, ["t", "n", "p", "m", "m"], "b7")

# Block 8: department
dp_rows = [[r["department"], r["lines"], r["share_sales"], round(r["sales"], 2), round(r["profit"], 2), r["margin"], r["late_rate"]]
           for r in m["department"]]
block("Block 8  -  Department performance",
      "Rows: department   |   Columns: none   |   Values: count of order_line_id, share of sales, sum of sales, sum of profit, profit / sales, late / lines",
      ["Department", "Lines", "Share of sales %", "Sales", "Profit", "Margin %", "Late rate %"],
      dp_rows, ["t", "n", "p", "m", "m", "p", "p"], "b8")

# Block 9: segment
sg_rows = [[r["customer_segment"], r["lines"], r["share_lines"], r["late_rate"], round(r["sales"], 2), r["margin"]]
           for r in m["segment"]]
block("Block 9  -  Customer segment performance",
      "Rows: customer_segment   |   Columns: none   |   Values: count of order_line_id, share of lines, late / lines, sum of sales, profit / sales",
      ["Customer segment", "Lines", "Share of lines %", "Late rate %", "Sales", "Margin %"],
      sg_rows, ["t", "n", "p", "p", "m", "p"], "b9")

# ------------------------------------------------------------------ charts
def style_chart(ch, title, y_title, legend=False):
    ch.set_title({"name": title, "name_font": {"size": 11, "bold": True, "color": NAVY}})
    ch.set_y_axis({"name": y_title, "name_font": {"size": 8, "color": MIDGREY},
                   "num_font": {"size": 8, "color": "#44546A"},
                   "major_gridlines": {"visible": True, "line": {"color": "#E6EAF1"}},
                   "line": {"none": True}})
    ch.set_x_axis({"num_font": {"size": 8, "color": "#44546A"}, "line": {"color": "#C9D1DE"},
                   "major_tick_mark": "none"})
    ch.set_legend({"none": not legend, "position": "right", "font": {"size": 8, "color": "#44546A"}})
    ch.set_chartarea({"border": {"color": "#DDE3EC"}, "fill": {"color": WHITE}})
    ch.set_plotarea({"fill": {"color": WHITE}})
    ch.set_size({"width": 505, "height": 415})


def col_series(key, col, name, color, cats_col=0, label=True, numfmt=None, r1=None):
    r0, r_end = ranges[key]
    if r1 is not None:
        r_end = r0 + r1
    s = {"categories": ["Pivot_Summary", r0, cats_col, r_end, cats_col],
         "values": ["Pivot_Summary", r0, col, r_end, col],
         "name": name, "fill": {"color": color}, "border": {"none": True}, "gap": 55}
    if label:
        dl = {"value": True, "num_font": {"size": 8, "color": "#44546A"}}
        if numfmt:
            dl["num_format"] = numfmt
        s["data_labels"] = dl
    return s


# 1 late rate by shipping mode
ch = wb.add_chart({"type": "column"})
ch.add_series(col_series("b2", 4, "Late rate", RED, numfmt="0.0"))
style_chart(ch, "Late delivery rate by shipping mode (%)", "%")
ch.set_y_axis({"min": 0, "max": 100, "name": "%", "name_font": {"size": 8, "color": MIDGREY},
               "num_font": {"size": 8, "color": "#44546A"},
               "major_gridlines": {"visible": True, "line": {"color": "#E6EAF1"}}, "line": {"none": True}})
dash.insert_chart(9, 0, ch)

# 2 outcome mix doughnut
ch = wb.add_chart({"type": "doughnut"})
r0, r1 = ranges["b3"]
ch.add_series({"categories": ["Pivot_Summary", r0, 5, r1, 5],
               "values": ["Pivot_Summary", r0, 2, r1, 2],
               "name": "Share of lines",
               "points": [{"fill": {"color": RED}}, {"fill": {"color": TEAL}},
                          {"fill": {"color": ORANGE}}, {"fill": {"color": MIDGREY}}]})
ch.set_title({"name": "Delivery outcome, share of order lines (%)",
              "name_font": {"size": 11, "bold": True, "color": NAVY}})
ch.set_legend({"position": "right", "font": {"size": 8, "color": "#44546A"}})
ch.set_chartarea({"border": {"color": "#DDE3EC"}, "fill": {"color": WHITE}})
ch.set_plotarea({"fill": {"color": WHITE}})
ch.set_size({"width": 505, "height": 415})
ch.set_hole_size(55)
dash.insert_chart(9, 6, ch)

# 3 delay distribution
ch = wb.add_chart({"type": "column"})
s = col_series("b4", 1, "Order lines", NAVY)
s["data_labels"] = {"value": True, "num_format": "#,##0", "num_font": {"size": 8, "color": "#44546A"}}
ch.add_series(s)
style_chart(ch, "Days early (-) or late (+) against the promise", "Order lines")
ch.set_y_axis({"name": "Order lines", "name_font": {"size": 8, "color": MIDGREY},
               "num_format": "#,##0", "num_font": {"size": 8, "color": "#44546A"},
               "major_gridlines": {"visible": True, "line": {"color": "#E6EAF1"}}, "line": {"none": True}})
dash.insert_chart(9, 12, ch)

# 4 monthly sales (comparable window only)
ch = wb.add_chart({"type": "line"})
r0, _ = ranges["b5"]
r_end = r0 + 32  # Jan 2015 - Sep 2017
ch.add_series({"categories": ["Pivot_Summary", r0, 0, r_end, 0],
               "values": ["Pivot_Summary", r0, 4, r_end, 4],
               "name": "Monthly sales",
               "line": {"color": TEAL, "width": 2.25},
               "marker": {"type": "none"}})
style_chart(ch, "Monthly sales, Jan 2015 - Sep 2017 (comparable window)", "Sales")
ch.set_y_axis({"name": "Sales", "name_font": {"size": 8, "color": MIDGREY},
               "num_format": "$#,##0,\"k\"", "num_font": {"size": 8, "color": "#44546A"},
               "major_gridlines": {"visible": True, "line": {"color": "#E6EAF1"}}, "line": {"none": True}})
ch.set_x_axis({"interval_unit": 3, "num_font": {"size": 8, "color": "#44546A"},
               "line": {"color": "#C9D1DE"}, "major_tick_mark": "none"})
dash.insert_chart(25, 0, ch)

# 5 sales on late lines by region (top 10)
ch = wb.add_chart({"type": "bar"})
s = col_series("b7", 4, "Sales on late lines", ORANGE)
s["data_labels"] = {"value": True, "num_format": "$#,##0,\"k\"", "num_font": {"size": 8, "color": "#44546A"}}
ch.add_series(s)
style_chart(ch, "Sales on late lines by region (top 10)", "Sales")
ch.set_y_axis({"reverse": True, "num_font": {"size": 8, "color": "#44546A"},
               "major_gridlines": {"visible": True, "line": {"color": "#E6EAF1"}}, "line": {"none": True}})
ch.set_x_axis({"num_format": "$#,##0,\"k\"", "num_font": {"size": 8, "color": "#44546A"},
               "line": {"color": "#C9D1DE"}, "major_tick_mark": "none"})
dash.insert_chart(25, 6, ch)

# 6 late rate by market
ch = wb.add_chart({"type": "column"})
ch.add_series(col_series("b6", 2, "Late rate", NAVY, numfmt="0.0"))
style_chart(ch, "Late rate by market: every market lands in the same band (%)", "%")
ch.set_y_axis({"min": 0, "max": 60, "name": "%", "name_font": {"size": 8, "color": MIDGREY},
               "num_font": {"size": 8, "color": "#44546A"},
               "major_gridlines": {"visible": True, "line": {"color": "#E6EAF1"}}, "line": {"none": True}})
dash.insert_chart(25, 12, ch)

dash.merge_range(41, 0, 41, 17,
                 "How to read it  |  Late means actual shipping days exceeded scheduled shipping days. "
                 "Charts read the Pivot_Summary blocks directly, so table and chart cannot drift apart. "
                 "The trend chart stops at Sep 2017: from Oct 2017 the source file holds one line per order, so later months are not comparable.",
                 F["note"])
dash.set_row(41, 26)

# ------------------------------------------------------------------ Data
data = pd.read_csv(os.path.join(CLEAN, "supply_chain_orders.csv"), low_memory=False)
ds = wb.add_worksheet("Data")
ds.freeze_panes(1, 0)
ds.set_zoom(85)
ds.set_paper(8)
ds.set_landscape()
ds.fit_to_pages(1, 0)
cols = list(data.columns)
ds.set_row(0, 30)
col_fmt = {}
for j, c in enumerate(cols):
    ds.write(0, j, c, F["h"])
    width = max(10, min(20, len(c) + 2))
    if c in ("sales", "profit"):
        fmt = wb.add_format({"font_name": "Calibri", "font_size": 9, "num_format": "#,##0.00"})
    elif c == "profit_margin":
        fmt = wb.add_format({"font_name": "Calibri", "font_size": 9, "num_format": "0.0%"})
    elif c == "discount_rate":
        fmt = wb.add_format({"font_name": "Calibri", "font_size": 9, "num_format": "0.00"})
    elif c in ("order_line_id", "order_id", "days_scheduled", "days_actual", "delay_days", "quantity"):
        fmt = wb.add_format({"font_name": "Calibri", "font_size": 9, "num_format": "0"})
    else:
        fmt = wb.add_format({"font_name": "Calibri", "font_size": 9})
    ds.set_column(j, j, width, fmt)
    col_fmt[c] = fmt
for c in cols:
    vals = data[c].tolist()
    if c in ("sales", "profit", "profit_margin", "discount_rate", "days_scheduled",
             "days_actual", "delay_days", "quantity", "order_line_id", "order_id", "order_year", "order_hour"):
        vals = [None if pd.isna(v) else float(v) for v in vals]
    else:
        vals = ["" if pd.isna(v) else str(v) for v in vals]
    ds.write_column(1, cols.index(c), vals, col_fmt[c])
ds.autofilter(0, 0, len(data), len(cols) - 1)
ds.print_area(0, 0, 25, len(cols) - 1)

# ------------------------------------------------------------------ Cleaning log
cl = wb.add_worksheet("Cleaning_Log")
cl.hide_gridlines(2)
cl.set_column(0, 0, 6)
cl.set_column(1, 1, 22)
cl.set_column(2, 2, 12)
cl.set_column(3, 3, 44)
cl.set_column(4, 4, 40)
cl.set_column(5, 5, 60)
cl.write(0, 0, "Cleaning log  -  every transformation applied to the raw DataCo file", F["sheet_title"])
cl.merge_range(1, 0, 1, 5,
               "Raw file: DataCoSupplyChainDataset.csv, {:,} rows x 53 columns. No rows were dropped. "
               "Personal and contact fields are removed from the cleaned file.".format(m["raw_rows"]), F["note"])
cl.set_row(1, 30)
for j, htxt in enumerate(["Step", "Field", "Rows affected", "Before", "After", "Reason"]):
    cl.write(3, j, htxt, F["hl"] if j == 1 else F["h"])
cl.set_row(3, 24)
for i, r in enumerate(log.itertuples(index=False), start=4):
    cl.write_number(i, 0, int(r.Step), F["tn"])
    cl.write(i, 1, r.Field, F["t"])
    cl.write_number(i, 2, int(r.Rows_Affected), F["tn"])
    cl.write(i, 3, r.Before, F["t"])
    cl.write(i, 4, r.After, F["t"])
    cl.write(i, 5, r.Reason, F["t"])
cl.set_paper(8)
cl.set_landscape()
cl.fit_to_pages(1, 0)

wb.close()
print("wrote", XLSX, os.path.getsize(XLSX))
