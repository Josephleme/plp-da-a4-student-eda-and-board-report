# generate_data.py
import numpy as np
import pandas as pd

# --- Engagement 1: Student Data (Seed 55) ---
rng_student = np.random.default_rng(55)
n_students = 1200

students = pd.DataFrame({
    "student_id": range(1, n_students + 1),
    "county": rng_student.choice(["Nairobi", "Kisumu", "Nakuru", "Mombasa", "Nyeri", "Turkana"], n_students),
    "school_type": rng_student.choice(["Public", "Private"], n_students, p=[0.75, 0.25]),
    "gender": rng_student.choice(["F", "M"], n_students),
    "attendance_rate": rng_student.beta(8, 2, n_students).round(2),
    "study_hours": rng_student.gamma(2.5, 2.0, n_students).round(1),
})

base = (35 + 30 * students["attendance_rate"] + 2.2 * students["study_hours"]
        + np.where(students["school_type"] == "Private", 6, 0))

students["math"] = (base + rng_student.normal(0, 8, n_students)).clip(0, 100).round(0)
students["english"] = (base + rng_student.normal(3, 7, n_students)).clip(0, 100).round(0)
students["science"] = (base + rng_student.normal(-2, 9, n_students)).clip(0, 100).round(0)

students.to_csv("student_performance.csv", index=False)
print("✅ student_performance.csv generated successfully!")


# --- Engagement 2: Duka Electronics Data (Seed 2026) ---
rng_duka = np.random.default_rng(2026)
n_sales = 1000
products = {"Phone": 15000, "Laptop": 65000, "Headphones": 2500, "Tablet": 28000, "Charger": 1200}

sales = pd.DataFrame({
    "order_id": range(1001, 1001 + n_sales),
    "order_date": pd.to_datetime("2026-01-01") + pd.to_timedelta(rng_duka.integers(0, 180, n_sales), unit="D"),
    "branch": rng_duka.choice(["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret"], n_sales, p=[0.4, 0.2, 0.15, 0.15, 0.1]),
    "product": rng_duka.choice(list(products), n_sales),
    "quantity": rng_duka.choice(list(range(1, 6)), n_sales),  # Maps to rng.integers(1, 6)
    "channel": rng_duka.choice(["In-store", "Online", "Phone order"], n_sales, p=[0.55, 0.35, 0.10]),
})
sales["unit_price"] = sales["product"].map(products)

sales.to_csv("duka_sales.csv", index=False)
print("✅ duka_sales.csv generated successfully!")
