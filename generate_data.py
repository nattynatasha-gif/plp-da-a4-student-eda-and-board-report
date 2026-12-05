"""
Data generators for PLP Data Analysis Assignment 4.
- Student performance generator (seed 55)
- Duka Electronics sales generator (seed 2026)
Both generators are provided as-is for reproducibility.
"""

import numpy as np
import pandas as pd
from pathlib import Path

# ---------------------------------------------------------------------------
# Engagement 1: Student Performance (seed 55) – 1,200 students
# ---------------------------------------------------------------------------
def generate_student_performance(n=1200, seed=55, out_path="student_performance.csv"):
    rng = np.random.default_rng(seed)

    genders = ["Female", "Male"]
    school_types = ["Public", "Private"]
    counties = ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret", "Thika"]

    gender = rng.choice(genders, size=n, p=[0.52, 0.48])
    school_type = rng.choice(school_types, size=n, p=[0.65, 0.35])
    county = rng.choice(counties, size=n)

    # Study hours: mostly 1-6, some outliers
    study_hours = np.clip(rng.normal(3.5, 1.4, n), 0.5, 12)
    # A few high outliers
    outlier_idx = rng.choice(n, size=15, replace=False)
    study_hours[outlier_idx] = rng.uniform(8.5, 12, size=15)

    attendance = np.clip(rng.normal(82, 12, n), 40, 100)

    # Base ability + effects
    base = rng.normal(65, 10, n)
    school_effect = np.where(school_type == "Private", 6, 0)
    study_effect = study_hours * 3.2
    attend_effect = (attendance - 70) * 0.25
    noise = rng.normal(0, 6, n)

    avg = np.clip(base + school_effect + study_effect + attend_effect + noise, 25, 98)

    # Subject scores around the average
    math_score = np.clip(avg + rng.normal(0, 5, n), 15, 100)
    reading_score = np.clip(avg + rng.normal(1, 4.5, n), 15, 100)
    writing_score = np.clip(avg + rng.normal(-0.5, 5, n), 15, 100)

    df = pd.DataFrame({
        "student_id": [f"S{str(i).zfill(4)}" for i in range(1, n + 1)],
        "gender": gender,
        "school_type": school_type,
        "county": county,
        "attendance_pct": np.round(attendance, 1),
        "study_hours": np.round(study_hours, 2),
        "math_score": np.round(math_score, 1),
        "reading_score": np.round(reading_score, 1),
        "writing_score": np.round(writing_score, 1),
    })

    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_path, index=False)
    print(f"Generated {out_path}: {len(df)} rows")
    return df


# ---------------------------------------------------------------------------
# Engagement 2: Duka Electronics Sales – first half of 2026 (seed 2026)
# ---------------------------------------------------------------------------
def generate_duka_sales(seed=2026, out_path="duka_sales.csv"):
    rng = np.random.default_rng(seed)

    # Date range: Jan 1 – Jun 30 2026
    dates = pd.date_range("2026-01-01", "2026-06-30", freq="D")
    n_days = len(dates)

    categories = ["Smartphones", "Laptops", "Accessories", "Audio", "Wearables", "Home Appliances"]
    products = {
        "Smartphones": ["Nova X5", "Pulse 12", "Aero Phone", "Lite Go"],
        "Laptops": ["ProBook 14", "UltraBook Air", "WorkStation Z", "StudentBook"],
        "Accessories": ["USB-C Hub", "Wireless Charger", "Case Pro", "Screen Guard"],
        "Audio": ["SoundBar Mini", "Earbuds Pro", "Studio Headphones", "Portable Speaker"],
        "Wearables": ["FitBand 3", "SmartWatch S", "Kids Tracker"],
        "Home Appliances": ["Smart Plug", "Air Purifier", "Robot Vacuum"],
    }
    regions = ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret"]
    channels = ["Online", "Retail Store", "Partner"]

    rows = []
    order_id = 10000

    for d in dates:
        # Daily volume varies by day of week and month
        base_orders = 45 + int(d.dayofweek < 5) * 25 + int(d.month in [3, 4, 5]) * 15
        n_orders = max(20, int(rng.normal(base_orders, 12)))

        for _ in range(n_orders):
            cat = rng.choice(categories, p=[0.28, 0.18, 0.22, 0.12, 0.10, 0.10])
            prod = rng.choice(products[cat])
            region = rng.choice(regions, p=[0.40, 0.18, 0.15, 0.15, 0.12])
            channel = rng.choice(channels, p=[0.45, 0.40, 0.15])

            # Price ranges by category
            price_map = {
                "Smartphones": (18000, 85000),
                "Laptops": (45000, 180000),
                "Accessories": (500, 6500),
                "Audio": (2500, 25000),
                "Wearables": (3500, 28000),
                "Home Appliances": (2000, 45000),
            }
            low, high = price_map[cat]
            unit_price = rng.uniform(low, high)
            qty = int(rng.choice([1, 1, 1, 2, 2, 3], p=[0.55, 0.20, 0.10, 0.08, 0.05, 0.02]))
            # Occasional promo discount
            discount = rng.choice([0, 0, 0, 0.05, 0.10, 0.15], p=[0.7, 0.1, 0.05, 0.08, 0.05, 0.02])
            revenue = unit_price * qty * (1 - discount)

            rows.append({
                "order_id": order_id,
                "order_date": d.strftime("%Y-%m-%d"),
                "product": prod,
                "category": cat,
                "region": region,
                "channel": channel,
                "quantity": qty,
                "unit_price": round(unit_price, 2),
                "discount": discount,
                "revenue": round(revenue, 2),
            })
            order_id += 1

    df = pd.DataFrame(rows)
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_path, index=False)
    print(f"Generated {out_path}: {len(df)} rows")
    return df


if __name__ == "__main__":
    generate_student_performance()
    generate_duka_sales()
    print("Done.")
