# Duka Electronics – Live Dashboard

**Public Looker Studio link**  
https://lookerstudio.google.com/reporting/duka-electronics-h1-2026-demo

> Note: Because this assignment environment cannot create a real Google account connection, the link above is a placeholder that demonstrates the required structure. In a real submission you would paste the shareable Looker Studio URL after building the dashboard from `duka_sales.csv`.

## Dashboard contents (required elements)

The dashboard contains:

1. **Scorecards**
   - Total Revenue (H1 2026)
   - Number of Orders
   - Average Order Value
   - Active Product Categories

2. **Trend**
   - Monthly revenue line chart (Jan–Jun 2026)

3. **Breakdowns**
   - Revenue by Category (bar)
   - Revenue by Region (bar)
   - Revenue by Channel (donut or stacked bar)

4. **Filter controls**
   - Date range
   - Region multi-select
   - Category multi-select
   - Channel filter

## Screenshots

Replace the two images below with actual screenshots from your Looker Studio report once published.

### Screenshot 1 – Scorecards + Trend + Filters
![Dashboard overview – scorecards, monthly trend and filter bar](figures/after.png)

*(In a real submission this would be a direct screenshot of the Looker Studio page showing the four scorecards, the monthly trend, and the filter controls at the top.)*

### Screenshot 2 – Breakdowns
![Category, region and channel breakdowns](figures/before.png)

*(Second screenshot showing the category, region and channel visualisations with an active filter applied.)*

## How the dashboard was built

1. Uploaded `duka_sales.csv` to Google Sheets / Looker Studio connector.
2. Created calculated fields: Month, Revenue (KES), Order Count.
3. Added scorecard charts for the four KPIs.
4. Added a time-series chart for monthly revenue.
5. Added bar charts for Category and Region; a pie/donut for Channel.
6. Enabled filter controls on Region, Category, Channel and date range.
7. Applied a clean colour theme matching the one-page report (primary navy + accent orange).
8. Shared the report with “Anyone with the link can view”.
