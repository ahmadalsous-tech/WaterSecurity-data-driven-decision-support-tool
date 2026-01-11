"""
Linear regression prediction & solution-effect evaluation
WITHOUT SQL database.

You can:
- Train model using built-in Lebanon dataset
- Predict future values
- Let the user input a measured value
- Compare it with the regression line
- Get a clear message of improvement or worsening
"""

import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt


# =====================================================
# 1. DATA (You can replace this with CSV later if needed)
# =====================================================

# Synthetic but realistic Lebanon groundwater dataset
years = np.arange(1997, 2025)

gw_level = np.array([
    2.0, 1.9, 1.8, 1.7, 1.5, 1.3, 1.1, 1.0, 0.8, 0.5, 0.2, 0.1,
    0.0, -1.0, -2.0, -3.0, -5.0,
    -4.0, -4.0, -3.5, -3.0, -4.0,
    -4.0, -5.0, -6.0, -5.0, -5.0, -4.0 
])


gw_salinity = np.array([
    1000, 1200, 1500, 2000, 3000, 3500, 4000, 5000, 6000, 7000, 8000,
    9000, 10000, 11000, 12000, 15000, 18000,
    17000, 16000, 15000, 14000, 15000,
    14000, 15000, 16000, 17000, 16000, 15000
])

INTERVENTION_YEAR = 2015


# =====================================================
# 2. TRAIN MODELS (Baseline and Actual)
# =====================================================

def train_models(years, values, intervention_year):
    """
    Train 2 models:
    - Baseline: only years < intervention
    - Actual: all years
    """
    X_all = years.reshape(-1, 1)
    y_all = values

    mask_pre = years < intervention_year
    X_pre = years[mask_pre].reshape(-1, 1)
    y_pre = values[mask_pre]

    baseline = LinearRegression().fit(X_pre, y_pre)
    actual = LinearRegression().fit(X_all, y_all)

    return baseline, actual


model_level_base, model_level_actual = train_models(years, gw_level, INTERVENTION_YEAR)
model_sal_base,   model_sal_actual   = train_models(years, gw_salinity, INTERVENTION_YEAR)


# =====================================================
# 3. SIMPLE COMPARISON FUNCTION (our previous logic)
# =====================================================

def compare_with_regression(year, user_value, model, metric_name):
    """
    Compare user-provided value with regression prediction.

    Logic stays EXACTLY as previously implemented.
    """
    expected = model.predict(np.array([[year]]))[0]
    difference = user_value - expected

    if expected != 0:
        percent = (difference / abs(expected)) * 100
    else:
        percent = 0

    # Message
    if percent > 0:
        msg = f"The given solution increased {metric_name} by {percent:.2f}%."
    elif percent < 0:
        msg = f"The given solution decreased {metric_name} by {abs(percent):.2f}%."
    else:
        msg = f"The solution caused no change in {metric_name}."

    return msg, expected


# =====================================================
# 4. OPTIONAL: VISUALIZATION
# =====================================================

def plot_regression(years, values, baseline, actual, title, ylabel):
    future_years = np.arange(min(years), 2031)
    base_pred = baseline.predict(future_years.reshape(-1, 1))
    act_pred = actual.predict(future_years.reshape(-1, 1))

    plt.figure(figsize=(7,4))
    plt.plot(years, values, 'o-', label="Observed", color="black")
    plt.plot(future_years, base_pred, '--', label="Baseline (no intervention)")
    plt.plot(future_years, act_pred, '-', label="With intervention")
    plt.axvline(INTERVENTION_YEAR, linestyle=':', color="gray",
                label=f"Intervention {INTERVENTION_YEAR}")
    plt.xlabel("Year")
    plt.ylabel(ylabel)
    plt.title(title)
    plt.legend()
    plt.tight_layout()
    plt.show()


# =====================================================
# 5. MAIN DEMO (User input)
# =====================================================

def run_demo():
    print("=== Groundwater Prediction System (NO SQL) ===\n")

    year = int(input("Enter the year you want to evaluate: "))
    val = float(input("Enter your measured value: "))

    print("\nSelect metric:")
    print("1. Groundwater Level (m)")
    print("2. Groundwater Salinity (mg/L)")
    choice = input("Enter choice (1 or 2): ")

    if choice == "1":
        msg, expected = compare_with_regression(
            year, val, model_level_actual, "groundwater level"
        )
    elif choice == "2":
        msg, expected = compare_with_regression(
            year, val, model_sal_actual, "groundwater salinity"
        )
    else:
        print("Invalid option.")
        return

    print("\n=== RESULT ===")
    print(f"Expected value (regression): {expected:.2f}")
    print(f"Your value: {val:.2f}")
    print(msg)

    # Ask for plotting
    show_plot = input("\nDo you want a visualization? (y/n): ")
    if show_plot.lower() == "y":
        if choice == "1":
            plot_regression(years, gw_level, model_level_base, model_level_actual,
                            "Groundwater Level Trend", "Level (m)")
        else:
            plot_regression(years, gw_salinity, model_sal_base, model_sal_actual,
                            "Groundwater Salinity Trend", "Salinity (mg/L)")



run_demo()
