# Harbourline | Loan application conversion funnel

**Sreenath Suman | Independent study | Synthetic data**

Python, SQLite, pandas, Power BI and DAX. All amounts are NZD. No employer records or actual business outcomes.

## Where do loan applications stop progressing?

**1,183 before upload.** Test a mobile document checklist before changing credit rules. Measure successful uploads and the share of handoffs that stay pending.

1,183 starts did not reach document submission and 55 verified cases did not reach review. Separately, 783 decisions were declines, not avoidable customer exits.

| Milestone | Reached | Step rate | Gap | Median step |
|---|---|---|---|---|
| Started | 4704 | Start | 0 | N/A |
| Documents | 3521 | 74.9% | 1183 | 28.9 h |
| Verified | 3131 | 88.9% | 390 | 6.3 h |
| In review | 3076 | 98.2% | 55 | 0.0 h |
| Decision | 2917 | 94.8% | 159 | 61.6 h |
| Approved | 2134 | 73.2% | 783 | 0.0 h |
| Funded | 1916 | 89.8% | 218 | 50.4 h |

The gap is the count not reaching this stage in time. Medians include only those reaching it. They do not add to the end to end median.

## Power BI dashboard

[![Power BI: application volumes, losses and conversion at each lending stage for assisted, desktop and mobile applicants](screenshots/Lending_Funnel.png)](screenshots/Lending_Funnel.png?raw=true)

## Explore

![Harbourline | Loan application conversion funnel dashboard](Preview.png)

Open **Dashboard.html** locally in a browser. No login, connection or Python installation is needed to use it. Compare the mobile and assisted channels at document submission. Then separate underwriting declines from handoff delays in the queue audit.

## How the analysis works

1. Of 6,000 simulated applications, 4,704 have 30 days of follow up by day 120. The other 1,296 are excluded, not counted as failures. Time is measured in UTC minutes.
2. SQL takes the earliest valid event per stage, ignores duplicate retries and enforces ordered milestones. Verification includes all evidence gates. Acknowledged means the FR05 queue reference exists, not that credit was approved.
3. FR07 and FR10: of 319 timed out handoffs, 264 recovered within the window. The audit counts delays of at least 15 minutes or still open at cutoff. It is not a live alert log.
4. Credit decisions, approvals and funding are synthetic downstream events outside the original prototype. No outcome is a real loan decision. Missing events can also mean pending or incomplete tracking.

## Reproduce and check

Use Python 3.12 in a fresh environment in this directory. The seeded generator in [build.py](build.py) creates inputs in memory. [analysis.sql](analysis.sql) runs in SQLite. Assertions stop the build on failed checks.

~~~sh
python -m pip install -r requirements.txt
python build.py
~~~

Result tables: [queue_audit](results/queue_audit.csv), [summary](results/summary.csv). Summary grain: one row per stage and channel. Rates in CSV files are proportions, not percentages. The HTML, Power BI source and this overview are generated. Edit the sources before rebuilding.

## Power BI

[Open the standalone Power BI report](PowerBI/Lending_Funnel.pbix). The PBIX contains the refreshed synthetic snapshot and the revised Desktop layout. Rebuilding the source does not update this snapshot.

Open PowerBI/Study.pbip with its Report and SemanticModel folders intact. Refresh the embedded summary and compare the table with [the SQL and Python output](results/summary.csv). [Measures.dax](PowerBI/Measures.dax) is a grouped query. Where alternative scenarios, stages or cohort ages repeat the same population, measures suppress misleading totals. For a live CSV connection set the text parameter SourcePath to the absolute path of summary.csv and use [the optional query](PowerBI/Refresh-from-CSV.pq).

The Power BI report shows the core summary, not every diagnostic in the HTML.
