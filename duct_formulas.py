"""HVAC duct sizing reference formulas based on Equal Friction and Huebscher equivalent diameter."""
import math


def round_duct_diameter_in(cfm: float, friction_in_wg_per_100ft: float = 0.08) -> float:
    """Approximate galvanized steel round duct diameter (inches) via standard equal-friction correlation."""
    if cfm <= 0 or friction_in_wg_per_100ft <= 0:
        raise ValueError("CFM and friction rate must be positive.")
    # Standard ASHRAE galvanized steel approximation:
    # d = (0.109136 * cfm^1.9 / friction)^(1 / 5.02)
    return ((0.109136 * (cfm ** 1.9)) / friction_in_wg_per_100ft) ** (1.0 / 5.02)


def velocity_fpm(cfm: float, diameter_in: float) -> float:
    """Air velocity in feet per minute (FPM) for a round duct."""
    area_sqft = math.pi * ((diameter_in / 2.0) ** 2) / 144.0
    return cfm / area_sqft


def huebscher_equiv_diameter_in(width_in: float, height_in: float) -> float:
    """Huebscher equivalent round diameter (inches) for rectangular ducts."""
    return 1.30 * (((width_in * height_in) ** 0.625) / ((width_in + height_in) ** 0.25))
