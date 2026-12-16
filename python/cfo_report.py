import pandas as pd
import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

base = os.path.expanduser(r"~\Documents\FPA_Project")
clean = os.path.join(base, "data", "clean")
rep_dir = os.path.join(base, "reports")
os.makedirs(rep_dir, exist_ok=True)
out_pdf = os.path.join(rep_dir, "CFO_Monthly_Report.pdf")

fin = pd.read_csv(os.path.join(clean, "financial_with_simulated.csv"))
fc = pd.read_csv(os.path.join(clean, "forecast_monthly.csv"))
bud = pd.read_csv(os.path.join(clean, "budget_summary_country.csv"))
anom = pd.read_csv(os.path.join(clean, "anomalies.csv"))

total_sales = fin["sales"].sum()
total_profit = fin["profit"].sum()
margin = total_profit / total_sales * 100

c = canvas.Canvas(out_pdf, pagesize=A4)
w, h = A4
y = h - 50

def line(text, size=10, gap=14):
    global y
    c.setFont("Helvetica", size)
    c.drawString(40, y, text)
    y -= gap

def newpage_if_needed(need=60):
    global y
    if y < need:
        c.showPage()
        y = h - 50

c.setFont("Helvetica-Bold", 16)
c.drawString(40, y, "CFO Monthly Report: Multi-Country FP&A")
y -= 30

line("Data: Kaggle Microsoft Financial Sample + simulated (NL, ES, IT). USD.", 9)
line("Note: Simulated data for demonstration only.", 9, 24)

c.setFont("Helvetica-Bold", 12)
c.drawString(40, y, "1. KPI Summary")
y -= 18
line(f"Total Sales: {total_sales:,.2f}")
line(f"Total Profit: {total_profit:,.2f}")
line(f"Profit Margin: {margin:.2f}%", gap=24)

c.setFont("Helvetica-Bold", 12)
c.drawString(40, y, "2. Country Budget Variance")
y -= 18
line("Country | Actual Sales | Budget Sales | Variance %", 9)
for _, r in bud.iterrows():
    newpage_if_needed()
    line(f"{r['country']} | {r['actual_sales']:,.0f} | {r['budget_sales']:,.0f} | {r['variance_pct']:.2f}%", 9)
y -= 10

newpage_if_needed(120)
c.setFont("Helvetica-Bold", 12)
c.drawString(40, y, "3. Forecast (Next 6 Months, linear trend)")
y -= 18
for _, r in fc.iterrows():
    newpage_if_needed()
    line(f"{int(r['year'])}-{int(r['month_number']):02d} : {r['forecast_sales']:,.0f}", 9)
y -= 10

newpage_if_needed(120)
c.setFont("Helvetica-Bold", 12)
c.drawString(40, y, "4. Anomalies")
y -= 18
line(f"Row-level anomalies (profit z>2 or negative): {len(anom)}", 9)
line("Monthly spikes: Oct 2013 and Oct 2014 (see anomalies.csv)", 9)

c.save()

print("PDF saved:", out_pdf)
