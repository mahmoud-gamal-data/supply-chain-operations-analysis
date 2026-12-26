"""Step 1 - Supply Chain Operations Analysis (DataCo) data preparation.

Reads the raw DataCo order file, applies documented cleaning steps, writes:
  data/cleaned/supply_chain_orders.csv
  data/cleaned/cleaning_log.csv
  data/cleaned/metrics.json
"""
import json, os
import numpy as np
import pandas as pd

BASE = "/downloads/supply-chain-operations-analysis"
RAW = os.path.join(BASE, "data/raw/DataCoSupplyChainDataset.csv")
OUT = os.path.join(BASE, "data/cleaned")
os.makedirs(OUT, exist_ok=True)

log = []
def note(step, field, rows, before, after, reason):
    log.append(dict(Step=step, Field=field, Rows_Affected=int(rows),
                    Before=before, After=after, Reason=reason))

raw = pd.read_csv(RAW, encoding="latin1", low_memory=False)
n_raw = len(raw)
note(1, "File", n_raw, "DataCoSupplyChainDataset.csv (53 columns)",
     "{:,} order lines loaded".format(n_raw),
     "Raw file from the published DataCo dataset (see README for DOI and licence)")

df = pd.DataFrame(index=raw.index)

# ---------- identifiers and dates ----------
df["order_id"] = raw["Order Id"].astype("int64")
df["order_line_id"] = raw["Order Item Id"].astype("int64")
od = pd.to_datetime(raw["order date (DateOrders)"], errors="coerce")
sd = pd.to_datetime(raw["shipping date (DateOrders)"], errors="coerce")
df["order_date"] = od.dt.date.astype(str)
df["ship_date"] = sd.dt.date.astype(str)
df["order_year"] = od.dt.year
df["order_month"] = od.dt.strftime("%Y-%m")
df["order_month_name"] = od.dt.strftime("%b %Y")
df["order_day_of_week"] = od.dt.day_name()
df["order_hour"] = od.dt.hour
n_bad_date = int(od.isna().sum())
note(2, "order_date / ship_date", n_raw, "text timestamps 'order date (DateOrders)'",
     "date, year, month, month name, weekday, hour; {:,} unparseable".format(n_bad_date),
     "Split timestamps into date and calendar parts for trend and seasonality analysis")

# ---------- commercial fields ----------
df["market"] = raw["Market"].astype(str).str.strip()
df["order_region"] = raw["Order Region"].astype(str).str.strip()
df["order_country"] = raw["Order Country"].astype(str).str.strip()
df["customer_segment"] = raw["Customer Segment"].astype(str).str.strip()
df["department"] = raw["Department Name"].astype(str).str.strip()
df["category"] = raw["Category Name"].astype(str).str.strip()
df["shipping_mode"] = raw["Shipping Mode"].astype(str).str.strip()
df["order_status"] = raw["Order Status"].astype(str).str.strip()
df["payment_type"] = raw["Type"].astype(str).str.strip()
df["delivery_status"] = raw["Delivery Status"].astype(str).str.strip()
note(3, "categorical fields", n_raw, "8 text dimensions",
     "trimmed text: market, region, country, segment, department, category, shipping mode, order status, payment type, delivery status",
     "Whitespace stripped so grouping keys match exactly")

df["quantity"] = pd.to_numeric(raw["Order Item Quantity"], errors="coerce")
df["sales"] = pd.to_numeric(raw["Sales"], errors="coerce")
df["profit"] = pd.to_numeric(raw["Order Profit Per Order"], errors="coerce")
df["discount_rate"] = pd.to_numeric(raw["Order Item Discount Rate"], errors="coerce")
df["profit_margin"] = (df["profit"] / df["sales"]).replace([np.inf, -np.inf], np.nan)
note(4, "profit_margin", n_raw, "Order Profit Per Order and Sales",
     "profit / sales, per order line", "Derived margin so profit can be compared across order sizes")
neg = int((df["profit"] < 0).sum())
note(5, "negative profit lines", neg, "profit < 0",
     "kept, not clipped ({:,} lines, {:.1f}% of the file)".format(neg, 100 * neg / n_raw),
     "Loss-making lines are real trading outcomes and are part of the analysis, not errors")

# ---------- lead time and delivery performance ----------
df["days_scheduled"] = pd.to_numeric(raw["Days for shipment (scheduled)"], errors="coerce")
df["days_actual"] = pd.to_numeric(raw["Days for shipping (real)"], errors="coerce")
df["delay_days"] = df["days_actual"] - df["days_scheduled"]
note(6, "days_scheduled / days_actual", n_raw,
     "'Days for shipment (scheduled)' and 'Days for shipping (real)'",
     "kept as integers; delay_days = actual - scheduled",
     "The published scheduled-versus-actual pair is the only lead-time measure in the dataset")

df["late"] = (df["delivery_status"] == "Late delivery").astype(int)
df["cancelled"] = (df["delivery_status"] == "Shipping canceled").astype(int)
df["advance"] = (df["delivery_status"] == "Advance shipping").astype(int)
df["on_time"] = (df["delivery_status"] == "Shipping on time").astype(int)
risk_agree = int((raw["Late_delivery_risk"].astype(int) == df["late"]).sum())
note(7, "late / cancelled / advance / on_time", n_raw, "Delivery Status text",
     "4 flags; Late_delivery_risk matches the late flag on {:,} of {:,} rows".format(risk_agree, n_raw),
     "Flags make the status counts usable in pivots and charts")

# ---------- drop personal and unusable columns ----------
drop = ["Customer Email", "Customer Password", "Customer Fname", "Customer Lname",
        "Customer Street", "Customer Zipcode", "Order Zipcode", "Customer City",
        "Customer State", "Order City", "Order State", "Latitude", "Longitude",
        "Product Image", "Product Description"]
note(8, "dropped columns", n_raw, ", ".join(drop),
     "removed from the cleaned file",
     "Personal and contact fields are not needed for an operations analysis; "
     "Product Description is empty in every row; free-text addresses and coordinates add no analytical value")

cols = ["order_line_id", "order_id", "order_date", "ship_date", "order_year", "order_month",
        "order_month_name", "order_day_of_week", "order_hour", "market", "order_region",
        "order_country", "customer_segment", "department", "category", "shipping_mode",
        "order_status", "payment_type", "delivery_status", "late", "cancelled", "advance",
        "on_time", "days_scheduled", "days_actual", "delay_days", "quantity", "sales",
        "profit", "profit_margin", "discount_rate"]
clean = df[cols].copy()
clean.to_csv(os.path.join(OUT, "supply_chain_orders.csv"), index=False)
note(9, "Output", len(clean), "53 raw columns", "{} analysis columns".format(len(cols)),
     "Final cleaned dataset used by the workbook")
pd.DataFrame(log).to_csv(os.path.join(OUT, "cleaning_log.csv"), index=False)

# ---------------- metrics ----------------
def pct(a, b):
    return round(100.0 * a / b, 1)

m = {}
m["raw_rows"] = int(n_raw)
m["clean_rows"] = int(len(clean))
m["clean_cols"] = len(cols)
m["orders"] = int(clean["order_id"].nunique())
m["customers"] = int(raw["Order Customer Id"].nunique())
m["date_min"] = str(clean["order_date"].min())
m["date_max"] = str(clean["order_date"].max())
m["months"] = int(clean["order_month"].nunique())
m["late_lines"] = int(clean["late"].sum())
m["late_rate"] = pct(m["late_lines"], len(clean))
m["on_time_lines"] = int(clean["on_time"].sum())
m["on_time_rate"] = pct(m["on_time_lines"], len(clean))
m["advance_lines"] = int(clean["advance"].sum())
m["advance_rate"] = pct(m["advance_lines"], len(clean))
m["cancelled_lines"] = int(clean["cancelled"].sum())
m["cancel_rate"] = pct(m["cancelled_lines"], len(clean))
m["avg_scheduled"] = round(float(clean["days_scheduled"].mean()), 2)
m["avg_actual"] = round(float(clean["days_actual"].mean()), 2)
late_only = clean[clean.late == 1]
m["avg_delay_late"] = round(float(late_only["delay_days"].mean()), 2)
m["median_delay_late"] = float(late_only["delay_days"].median())
m["max_delay"] = int(clean["delay_days"].max())
m["min_delay"] = int(clean["delay_days"].min())
m["sales_total"] = round(float(clean["sales"].sum()), 2)
m["profit_total"] = round(float(clean["profit"].sum()), 2)
m["margin"] = round(100 * m["profit_total"] / m["sales_total"], 1)
m["avg_order_value"] = round(float(clean["sales"].mean()), 2)
m["late_sales"] = round(float(late_only["sales"].sum()), 2)
m["late_sales_share"] = round(100 * m["late_sales"] / m["sales_total"], 1)
m["late_profit"] = round(float(late_only["profit"].sum()), 2)
m["late_margin"] = round(100 * m["late_profit"] / m["late_sales"], 1)
m["neg_profit_lines"] = int((clean["profit"] < 0).sum())
m["neg_profit_share"] = pct(m["neg_profit_lines"], len(clean))

# by shipping mode
sm = clean.groupby("shipping_mode").agg(lines=("order_line_id", "size"),
                                        late=("late", "sum"),
                                        cancelled=("cancelled", "sum"),
                                        sales=("sales", "sum"),
                                        profit=("profit", "sum"),
                                        avg_sched=("days_scheduled", "mean"),
                                        avg_act=("days_actual", "mean")).reset_index()
sm["late_rate"] = (100 * sm.late / sm.lines).round(1)
sm["share_lines"] = (100 * sm.lines / sm.lines.sum()).round(1)
sm["share_sales"] = (100 * sm.sales / sm.sales.sum()).round(1)
sm["margin"] = (100 * sm.profit / sm.sales).round(1)
sm["avg_sched"] = sm.avg_sched.round(2)
sm["avg_act"] = sm.avg_act.round(2)
sm["avg_delay"] = (sm.avg_act - sm.avg_sched).round(2)
sm = sm.sort_values("lines", ascending=False)
m["mode"] = sm.to_dict("records")

# delivery status x shipping mode matrix
mat = pd.crosstab(clean["shipping_mode"], clean["delivery_status"])
mat = mat.reindex(sm["shipping_mode"])
m["status_matrix"] = {"index": list(mat.index), "columns": list(mat.columns),
                      "data": mat.values.tolist()}

# by market
mk = clean.groupby("market").agg(lines=("order_line_id", "size"), late=("late", "sum"),
                                 sales=("sales", "sum"), profit=("profit", "sum"),
                                 avg_sched=("days_scheduled", "mean"),
                                 avg_act=("days_actual", "mean")).reset_index()
mk["late_rate"] = (100 * mk.late / mk.lines).round(1)
mk["late_sales"] = clean[clean.late == 1].groupby("market")["sales"].sum().reindex(mk.market).fillna(0).round(2).values
mk["late_sales_share"] = (100 * mk.late_sales / mk.sales).round(1)
mk["share_sales"] = (100 * mk.sales / mk.sales.sum()).round(1)
mk["margin"] = (100 * mk.profit / mk.sales).round(1)
mk["avg_delay"] = (mk.avg_act - mk.avg_sched).round(2)
mk = mk.sort_values("late_rate", ascending=False)
m["market"] = mk.to_dict("records")

# by segment
sg = clean.groupby("customer_segment").agg(lines=("order_line_id", "size"), late=("late", "sum"),
                                          sales=("sales", "sum"), profit=("profit", "sum")).reset_index()
sg["late_rate"] = (100 * sg.late / sg.lines).round(1)
sg["share_lines"] = (100 * sg.lines / sg.lines.sum()).round(1)
sg["margin"] = (100 * sg.profit / sg.sales).round(1)
sg = sg.sort_values("lines", ascending=False)
m["segment"] = sg.to_dict("records")

# by department
dp = clean.groupby("department").agg(lines=("order_line_id", "size"), late=("late", "sum"),
                                     sales=("sales", "sum"), profit=("profit", "sum")).reset_index()
dp["late_rate"] = (100 * dp.late / dp.lines).round(1)
dp["share_sales"] = (100 * dp.sales / dp.sales.sum()).round(1)
dp["margin"] = (100 * dp.profit / dp.sales).round(1)
dp = dp.sort_values("sales", ascending=False)
m["department"] = dp.to_dict("records")

# by region
rg = clean.groupby("order_region").agg(lines=("order_line_id", "size"), late=("late", "sum"),
                                       sales=("sales", "sum")).reset_index()
rg["late_sales"] = clean[clean.late == 1].groupby("order_region")["sales"].sum().reindex(rg.order_region).fillna(0).round(2).values
rg["late_rate"] = (100 * rg.late / rg.lines).round(1)
rg = rg.sort_values("late_sales", ascending=False)
m["region"] = rg.to_dict("records")

# delay distribution - delivered lines only (cancelled orders never completed a delivery)
deliv = clean[clean.cancelled == 0]
dl = deliv.groupby("delay_days").agg(lines=("order_line_id", "size")).reset_index()
dl["share"] = (100 * dl.lines / dl.lines.sum()).round(1)
dl["cum_share"] = dl.share.cumsum().round(1)
m["delay"] = dl.to_dict("records")
m["delivered_lines"] = int(len(deliv))
m["delivered_late_rate"] = pct(int(deliv.late.sum()), len(deliv))

# monthly
mo = clean.groupby("order_month").agg(lines=("order_line_id", "size"),
                                      orders=("order_id", "nunique"),
                                      sales=("sales", "sum"), late=("late", "sum"),
                                      profit=("profit", "sum")).reset_index()
mo["late_rate"] = (100 * mo.late / mo.lines).round(1)
mo["comparable"] = ["yes" if x <= "2017-09" else "no" for x in mo["order_month"]]
mo["label"] = pd.to_datetime(mo["order_month"] + "-01").dt.strftime("%b %y")
m["month"] = mo.to_dict("records")
best = mo.loc[mo.lines.idxmax()]
worst = mo.loc[mo.lines.idxmin()]
m["best_month"] = str(best["label"]); m["best_month_lines"] = int(best.lines)
m["worst_month"] = str(worst["label"]); m["worst_month_lines"] = int(worst.lines)

# weekday
dw = clean.groupby("order_day_of_week").agg(lines=("order_line_id", "size"),
                                            late=("late", "sum")).reset_index()
dw["late_rate"] = (100 * dw.late / dw.lines).round(1)
order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
dw = dw.set_index("order_day_of_week").reindex(order).reset_index()
m["dow"] = dw.to_dict("records")

# delivery outcome mix with margins
mx = clean.groupby("delivery_status").agg(lines=("order_line_id", "size"), sales=("sales", "sum"),
                                         profit=("profit", "sum")).reset_index()
mx["share"] = (100 * mx.lines / mx.lines.sum()).round(1)
mx["margin"] = (100 * mx.profit / mx.sales).round(1)
order_mx = ["Late delivery", "Shipping on time", "Advance shipping", "Shipping canceled"]
mx = mx.set_index("delivery_status").reindex(order_mx).reset_index()
m["status_mix"] = mx.to_dict("records")

# status
st = clean.groupby("order_status").agg(lines=("order_line_id", "size"),
                                       sales=("sales", "sum")).reset_index().sort_values("lines", ascending=False)
st["share"] = (100 * st.lines / st.lines.sum()).round(1)
m["status"] = st.to_dict("records")

with open(os.path.join(OUT, "metrics.json"), "w") as f:
    json.dump(m, f, indent=1, default=str)

print(json.dumps({k: v for k, v in m.items() if not isinstance(v, list)}, indent=1))
print("\nmode:\n", sm.to_string(index=False))
print("\nmarket:\n", mk[["market", "lines", "late", "late_rate", "sales", "late_sales_share", "margin", "avg_delay"]].to_string(index=False))
print("\nsegment:\n", sg.to_string(index=False))
print("\ndepartment:\n", dp.to_string(index=False))
print("\ndelay:\n", dl.to_string(index=False))
print("\nstatus matrix:\n", mat.to_string())
print("\nregion head:\n", rg.head(8).to_string(index=False))
print("\nmonths:\n", mo[["order_month", "lines", "orders", "sales", "late_rate"]].to_string(index=False))
