Retirement Readiness Malaysia: An Actuarial Assessment of Retirement Readiness and Savings Adequacy Across Malaysian States and Income Groups
Competition: Malaysia Data Innovation Talent Datathon (MDIT) 2026
Team: GRYFFINDOR

1. About the Project
This project aims to assess retirement readiness and savings adequacy across Malaysian states and income groups using an actuarial and data-driven approach. The project analyses relevant Malaysian economic, demographic, and retirement data to identify differences in retirement preparedness and provide insights into the financial adequacy of retirement savings among Malaysians, aligned with SDG 8 (Decent Work and Economic Growth).

2. Project Objectives
- Assess retirement readiness across Malaysian states.
- Examine savings adequacy across different income groups.
- Apply actuarial and statistical methods to analyse retirement preparedness.
- Present key findings through data visualisations and an interactive data product.

3. Repository Structure
The project folder / submission package includes the following materials:
- app.py: Main Streamlit interactive dashboard application script.
- src/: Source code scripts for data inspection, preparation, quality checks, actuarial modelling, sensitivity analysis, and chart generation.
- data/: Raw and processed datasets (if included in the project/submission folder).
- outputs/: Generated charts, tables, or output files (if included).
- Data Product.pdf: Static documentation export of the dashboard layout and views.
- README.txt: Usage instructions, model assumptions, and project documentation.
- Written report (PDF): Full project report submitted separately as required by MDIT 2026.

4. Data Sources
Planned / referenced official Malaysian sources (verify exact final files and periods used in the run):
- Wages by State & Wages by Age: Department of Statistics Malaysia (DOSM) / OpenDOSM (https://open.dosm.gov.my/data-catalogue/wages_state ; https://open.dosm.gov.my/data-catalogue/wages_age) — Period: [Insert actual data period in dataset, e.g., up to 2025]
- Consumer Price Index (CPI) by State: Department of Statistics Malaysia (DOSM) / OpenDOSM (https://open.dosm.gov.my/data-catalogue/cpi_state) — Period: [Insert actual data period in dataset]
- Life Tables by State: Department of Statistics Malaysia (DOSM) / OpenDOSM (https://open.dosm.gov.my/data-catalogue/lifetables_state) — Period: [Insert actual data period in dataset, e.g., 2026 life expectancy reference]
- Household Income & Expenditure Survey (HIES) by State: Department of Statistics Malaysia (DOSM) / OpenDOSM (https://open.dosm.gov.my/data-catalogue/hies_state) — Period: [Insert actual data period in dataset]
- EPF / KWSP Contributions, Dividends & Retirement Adequacy Framework: Kumpulan Wang Simpanan Pekerja (KWSP) (https://www.kwsp.gov.my/) — Period: [Insert relevant dividend / benchmark period]

5. Methodology and Tools
- Programming & Environment: Python (64-bit) in Visual Studio Code, with a Streamlit interactive dashboard interface.
- Data & Analytical Libraries: Standard Python data manipulation, numerical, and visualisation libraries used in app.py and src/ (e.g., pandas, numpy, matplotlib, streamlit).
- Actuarial & Statistical Approach:
  * State and income-group wage/economic comparisons and scenario/sensitivity testing across assumptions (such as retirement age, EPF nominal dividend rate, inflation rate/shock, and income replacement rate).
  * Deterministic savings accumulation and retirement annuity present-value framework evaluated via the Retirement Readiness Ratio = (Projected Retirement Savings / Required Retirement Savings) x 100%.
  * Key assumptions and limitations: Model outputs depend on chosen parameters and deterministic assumptions; state-level and aggregate indicators do not directly represent individual household financial circumstances.

6. How to Run the Code
7. Download or extract the project / dashboard ZIP package.
8. Ensure Python and the required libraries are installed in your local environment.
9. Open the project folder in Visual Studio Code or a terminal/command prompt.
10. Run the main source code file: streamlit run app.py
11. Use the interactive sidebar controls in the browser to select a state/federal territory and adjust model assumptions to view outputs.

Main file: app.py
Dependencies: Python (64-bit), streamlit, and supporting data/plotting libraries used in app.py and src/ (no paid plugins required).

7. Results and Data Product
The project outputs include:
- State-level and scenario-based projections of projected retirement savings, required retirement savings, and the Retirement Readiness Ratio (for example, base-case dashboard view showing Projected Savings of RM1,433,368, Required Savings of RM771,250, Readiness Ratio of 185.85%, and Real Return Rate of 3.70% under the selected Selangor / base parameters — verify exact final values from your latest run).
- Comparison across Malaysian states and income groups, plus sensitivity exploration across retirement age, EPF dividend assumptions, inflation shocks, and income replacement rates.
- Interactive Streamlit dashboard (app.py) accompanied by static layout documentation (Data Product.pdf) and dashboard view captures.

How to access the interactive data product: Extract the submission package, open a terminal in the folder containing app.py, and run `streamlit run app.py` (or view the static export in `Data Product.pdf` for layout reference).

8. Project Deliverables
- Written report (PDF)
- Interactive data product
- Source code
- Supporting datasets
- Generated outputs

Team GRYFFINDOR — MDIT 2026
