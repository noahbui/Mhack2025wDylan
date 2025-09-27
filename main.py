# sustainability_tracker/carbon_calculator.py

def calculate_carbon_footprint(miles_driven, electricity_kwh, meat_meals_per_week):
    """
    Simple carbon footprint estimator (tons CO2e per year)
    Based on conservative estimates from various sources.
    """
    # Emission factors (tons CO2e per year)
    car_emission = miles_driven * 0.000404
    electricity_emission = electricity_kwh * 0.000743
    diet_emission = meat_meals_per_week * 0.0026 * 52  # weekly to yearly

    total_emission = car_emission + electricity_emission + diet_emission

    return {
        "transport": round(car_emission, 3),
        "electricity": round(electricity_emission, 3),
        "diet": round(diet_emission, 3),
        "total": round(total_emission, 3)
    }

# Example usage
if __name__ == "__main__":
    result = calculate_carbon_footprint(
        miles_driven=12000,
        electricity_kwh=4000,
        meat_meals_per_week=10
    )

    print("Your estimated yearly carbon footprint:")
    for category, value in result.items():
        print(f"{category.capitalize()}: {value} tons CO2e")