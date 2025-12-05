"""
Vertical Exaggeration (VE) Calculator
Author: Your Name
Description: This script calculates the vertical exaggeration (VE) of a plot
based on horizontal and vertical measurements, and provides adjusted dimensions for VE = 1.
"""

def calculate_ve():
    print("Vertical Exaggeration (VE) Calculator")
    print("Note: Use a dot (.) for decimal numbers, not a comma (,).\n")

    # Input velocity (e.g., 1500 m/s for water)
    velocity = float(input("Velocity (m/s): "))

    # --- Horizontal Measurements ---
    print("\n--- Horizontal Measurements ---")
    total_horizontal_mm = float(input("Total width of the plot (mm): "))
    marker_distance_mm_h = float(input("Distance between two markers in the plot (mm): "))
    marker_distance_real_h_m = float(
        input(f"Distance of {marker_distance_mm_h} mm corresponds to how many meters in reality? (m): ")
    )

    horizontal_scale = marker_distance_real_h_m / marker_distance_mm_h
    print(f"1 mm corresponds to {horizontal_scale:.2f} m horizontally")

    # --- Vertical Measurements ---
    print("\n--- Vertical Measurements ---")
    total_vertical_mm = float(input("Total height of the plot (mm): "))
    marker_distance_mm_v = float(input("Distance between two markers in the plot (mm): "))
    marker_distance_twt_s = float(
        input(f"Distance of {marker_distance_mm_v} mm corresponds to how many seconds TWT? (s): ")
    )

    vertical_real_m = velocity * (marker_distance_twt_s / 2)  # Depth in meters
    vertical_scale = vertical_real_m / marker_distance_mm_v
    print(f"1 mm corresponds to {vertical_scale:.2f} m vertically")

    # --- Vertical Exaggeration Calculation ---
    ve = horizontal_scale / vertical_scale
    print(f"\nResult: VE = {ve:.8f}")

    # --- Adjusted dimensions for VE = 1 ---
    print("\n--- Dimensions for VE = 1 ---")
    required_vertical_mm = vertical_real_m / horizontal_scale
    print(f"Vertical scale for VE=1: {required_vertical_mm:.2f} mm for {marker_distance_twt_s} s TWT")

    required_horizontal_mm = marker_distance_real_h_m / vertical_scale
    print(f"Horizontal scale for VE=1: {required_horizontal_mm:.2f} mm for {marker_distance_real_h_m} m")

if __name__ == "__main__":
    while True:
        calculate_ve()
        restart = input("\nCalculate again? (Enter = Yes / n = No): ").strip().lower()
        if restart == "n":
            print("Program terminated.")
            break
