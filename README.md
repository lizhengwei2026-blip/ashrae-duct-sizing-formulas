# ASHRAE HVAC Duct Sizing Reference Formulas & Velocity Tables

[![NoLogin Verified](https://nologin.tools/badges/flat.svg)](https://nologin.tools/badge/ductcfm-com "Verified by NoLoginTools.org")


Open engineering reference for **Equal Friction round duct sizing**, **Huebscher rectangular-to-round equivalent diameter**, and **CFM-to-FPM air velocity** checks.

For visual duct sizing tables, static pressure sliders, and mini-split load sizing, use **[DuctCFM](https://ductcfm.com/)**.

## Formulas Implemented

1. **Equal Friction Round Diameter (`round_duct_diameter_in`)**: Standard galvanized steel correlation for residential (`0.08 in. w.g./100 ft`) and commercial friction rates.
2. **Air Velocity (`velocity_fpm`)**: `FPM = CFM / (pi * r^2 / 144)` to check noise limits in supply and return trunks.
3. **Huebscher Rectangular Equivalent (`huebscher_equiv_diameter_in`)**: `d_e = 1.30 * (a*b)^0.625 / (a+b)^0.25`.

## Online Calculators & Charts

- [CFM Duct Calculator](https://ductcfm.com/cfm-duct-calculator/)
- [HVAC Duct Sizing Chart](https://ductcfm.com/duct-sizing-chart/)
- [Mini-Split Size Calculator](https://ductcfm.com/mini-split-size-calculator/)
- [Room BTU Calculator](https://ductcfm.com/btu-calculator/)

## Verify Locally

```bash
python3 -m unittest test_duct_formulas.py
```
