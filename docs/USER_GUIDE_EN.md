# GraviTech Suite | User guide

[Live application](https://gravitech-suite.onrender.com/) · [Türkçe](USER_GUIDE_TR.md)

## 1. Getting started
Open the application. Free hosting may take time to wake up. Use EN/TR in the header; changing language reloads the page.

## 2. Motion
Select Earth, Mars or Moon. Enter mass (kg), upward force (N), initial altitude (m), velocity (m/s) and duration (s). Run the simulation and inspect telemetry and charts.
Example: Earth, 100 kg, 981 N, 10 m, 0 m/s, 10 s → 0 m/s², 0 m/s, 10 m. The model uses a=F/m−g.

## 3. Thermal
Enter power, heat loss fraction, heat capacity, cooling coefficient, ambient and initial temperature, and duration. Calculate the thermal model.
Example: 10000 W, 0.2, 10000 J/K, 0 W/K, 20 °C, 20 °C, 60 s → 32 °C, 0.1667 kWh, 120 kJ heat. Power and thrust are independent assumptions.

## 4. 3D Lab
Run a motion simulation first, then open 3D Lab. Use play/pause, time slider and reset. Visual scale does not represent actual vehicle dimensions. WebGL and internet access are required.

## 5. Data and AI
Choose 1–1000 experiments and a seed, then download CSV. Identical seeds reproduce datasets. AI uses mass, force, planet, power, loss, cooling and motion duration from the forms. Example: 100 kg, 981 N, 10000 W, 0.2, 50 W/K, 10 s. Out-of-range inputs are rejected. Lower MAE/RMSE and higher R² indicate better agreement with synthetic references, not hardware validation.

## 6. Analytics and reports
Choose planet and ground contact filters, then Analyze. Select two experiments to compare differences. Download PDF or CSV. Reports cover the latest 100 motion experiments; report headers are English.

## 7. Troubleshooting and data safety
Check input limits for API errors. Check WebGL and CDN access if 3D fails. AI may be slow on free hosting. Records are shared and temporary; never enter confidential data and export important results. Note unfinished inputs before switching language.

This platform uses classical mechanics and hypothetical thermal models; it does not validate antigravity, orbits or hardware.
