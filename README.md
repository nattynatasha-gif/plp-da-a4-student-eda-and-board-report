# PLP Data Analysis – Assignment 4  
## Student Performance EDA and Duka Board Visual Report

**Repository:** `plp-da-a4-student-eda-and-board-report`

This repository contains two complete analyst deliverables:

1. **Engagement 1 – County Education Office**  
   Systematic exploratory data analysis of student performance data (1,200 students) to identify learners most at risk and factors associated with better results.

2. **Engagement 2 – Duka Electronics Board**  
   A one-page visual board report and supporting live-dashboard specification for H1 2026 sales performance, with a clear recommendation for H2 focus.

---

## How to run

```bash
# 1. Create environment & install dependencies
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 2. (Re)generate the two datasets (optional – CSVs are already committed)
python generate_data.py

# 3. Open and run the notebooks (Kernel → Restart & Run All)
jupyter notebook student_eda.ipynb
jupyter notebook board_report.ipynb
```

All chart outputs are written to `figures/` and the final board report to `reports/duka_board_report.png`.

---

## Five key EDA insights (Student Performance)

1. **Study hours are the strongest modifiable associate of performance.**  
   They show the highest correlation with average score among external variables; a linear trend yields a clear positive slope.

2. **A private-school advantage exists and largely persists** after controlling for attendance bands and study-hour quartiles (confirmed via pivot tables).

3. **Attendance matters.** Higher attendance percentages are positively associated with higher average scores; low-attendance students are over-represented in the At Risk band.

4. **Geographic variation in risk is material.** One county records a markedly higher share of At Risk learners and should be prioritised for the learner-support programme.

5. **A substantial At Risk group exists** (average score < 60). These learners form the natural target population for any new support intervention.

---

## One-page Board Report

The final visual report is embedded below (also available at `reports/duka_board_report.png`).

![Duka Electronics H1 2026 Board Report](reports/duka_board_report.png)

---

## Board Summary (≤150 words)

H1 2026 delivered solid revenue with a clear upward monthly trend. Smartphones remain the largest category and Nairobi the dominant region, creating concentration risk. Accessories is already the second-largest category and the natural growth engine for H2; secondary cities (Kisumu, Nakuru, Eldoret) are under-penetrated relative to their population potential. Online is the leading channel and should be protected.

**Recommendation:** Scale Accessories through bundles and secondary-city campaigns, defend the Smartphone core, and deliberately expand the regional footprint while testing higher-margin Wearables and Audio. These moves diversify revenue without abandoning the profitable core.

*Source: Duka transactional sales, Jan–Jun 2026.*

---

## Repository structure

```
plp-da-a4-student-eda-and-board-report/
├── README.md
├── requirements.txt
├── generate_data.py              # seed 55 (students) + seed 2026 (Duka)
├── student_performance.csv
├── duka_sales.csv
├── student_eda.ipynb             # Structure → Univariate → Bivariate → Multivariate → Hypotheses
├── board_report.ipynb            # Storyboard + chart makeover + one-page report
├── dashboard.md                  # Looker Studio link + screenshots
├── figures/
│   ├── hist_study_hours.png
│   ├── bar_school_type.png
│   ├── box_performance_band.png
│   ├── corr_heatmap.png
│   ├── trend_study_hours.png
│   ├── before.png
│   └── after.png
└── reports/
    └── duka_board_report.png
```

---

## Peer feedback note

After submission, post the one-page report in the cohort Slack/Discord channel and leave constructive written feedback on two peers’ reports.
