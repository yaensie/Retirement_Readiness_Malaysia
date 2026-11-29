RETIREMENT READINESS MALAYSIA: AN ACTUARIAL ASSESSMENT OF RETIREMENT READINESS
AND SAVINGS ADEQUACY ACROSS MALAYSIAN STATES AND INCOME GROUPS
================================================================================

Competition : Malaysia Data Innovation Talent Datathon (MDIT) 2026
Team        : GRYFFINDOR
Live App    : https://gryffindor-retirement-readiness.streamlit.app/

--------------------------------------------------------------------------------
1. ABOUT THE PROJECT
--------------------------------------------------------------------------------
This project aims to assess retirement readiness and savings adequacy across
Malaysian states and income groups using an actuarial and data-driven approach.
The project analyses relevant Malaysian economic, demographic, and retirement
data to identify differences in retirement preparedness and provide insights into
the financial adequacy of retirement savings among Malaysians, aligned with
SDG 8 (Decent Work and Economic Growth).

--------------------------------------------------------------------------------
2. PROJECT OBJECTIVES
--------------------------------------------------------------------------------
- Assess retirement readiness across Malaysian states.
- Examine savings adequacy across different income groups.
- Apply actuarial and statistical methods to analyse retirement preparedness.
- Present key findings through data visualisations and an interactive data
  product.

--------------------------------------------------------------------------------
3. REPOSITORY STRUCTURE
--------------------------------------------------------------------------------
The project folder / submission package includes the following materials:
- app.py             : Main Streamlit interactive dashboard application script.
- src/               : Source code scripts for data inspection, preparation,
                       quality checks, actuarial modelling, sensitivity
                       analysis, and chart generation.
- data/              : Raw and processed datasets (if included in the
                       project/submission folder).
- outputs/           : Generated charts, tables, or output files (if included).
- Data Product.pdf   : Static documentation export of the dashboard layout and
                       views.
- README.txt         : Usage instructions, model assumptions, and project
                       documentation.
- Written report.pdf : Full project report submitted separately as required by
                       MDIT 2026.

--------------------------------------------------------------------------------
4. DATA SOURCES
--------------------------------------------------------------------------------
Planned / referenced official Malaysian sources (verify exact final files and
periods used in the run):

- Wages by State & Wages by Age:
  Department of Statistics Malaysia (DOSM) / OpenDOSM
  URL    : https://open.dosm.gov.my/data-catalogue/wages_state
           https://open.dosm.gov.my/data-catalogue/wages_age

- Consumer Price Index (CPI) by State:
  Department of Statistics Malaysia (DOSM) / OpenDOSM
  URL    : https://open.dosm.gov.my/data-catalogue/cpi_state

- Life Tables by State:
  Department of Statistics Malaysia (DOSM) / OpenDOSM
  URL    : https://open.dosm.gov.my/data-catalogue/lifetables_state

- Household Income & Expenditure Survey (HIES) by State:
  Department of Statistics Malaysia (DOSM) / OpenDOSM
  URL    : https://open.dosm.gov.my/data-catalogue/hies_state

- EPF / KWSP Contributions, Dividends & Retirement Adequacy Framework:
  Kumpulan Wang Simpanan Pekerja (KWSP)
  URL    : https://www.kwsp.gov.my/

--------------------------------------------------------------------------------
5. METHODOLOGY AND TOOLS
--------------------------------------------------------------------------------
- Programming & Environment:
  Python (64-bit) in Visual Studio Code, with a Streamlit interactive dashboard
  interface deployed online at:
  https://gryffindor-retirement-readiness.streamlit.app/

- Data & Analytical Libraries:
  Standard Python data manipulation, numerical, and visualisation libraries used
  in app.py and src/ (e.g., pandas, numpy, matplotlib, streamlit).

- Actuarial & Statistical Approach:
  * State and income-group wage/economic comparisons and scenario/sensitivity
    testing across assumptions (such as retirement age, EPF nominal dividend
    rate, inflation rate/shock, and income replacement rate).
  * Deterministic savings accumulation and retirement annuity present-value
    framework evaluated via:
    Retirement Readiness Ratio = (Projected Retirement Savings / Required Retirement Savings) x 100%
  * Key assumptions and limitations: Model outputs depend on chosen parameters
    and deterministic assumptions; state-level and aggregate indicators do not
    directly represent individual household financial circumstances.

--------------------------------------------------------------------------------
6. HOW TO RUN AND ACCESS THE APPLICATION
--------------------------------------------------------------------------------
Option A: Access the Hosted Interactive Dashboard (Recommended)
1. Open the live Streamlit dashboard directly in your web browser:
   https://gryffindor-retirement-readiness.streamlit.app/
2. Use the interactive sidebar controls on the webpage to select a state or
   federal territory and adjust model assumptions to view real-time outputs.

Option B: Run Locally from Source Code
1. Download or extract the project / dashboard ZIP package.
2. Ensure Python and the required libraries are installed in your local
   environment.
3. Open the project folder in Visual Studio Code or a terminal/command prompt.
4. Run the main source code file:
   streamlit run app.py
5. Use the interactive sidebar controls in the browser to select a state or
   federal territory and adjust model assumptions to view outputs.

Live Dashboard URL : https://gryffindor-retirement-readiness.streamlit.app/
Main File          : app.py
Dependencies       : Python (64-bit), streamlit, and supporting data/plotting
                     libraries used in app.py and src/ (no paid plugins required).

--------------------------------------------------------------------------------
7. RESULTS AND DATA PRODUCT
--------------------------------------------------------------------------------
The project outputs include:
- State-level and scenario-based projections of projected retirement savings,
  required retirement savings, and the Retirement Readiness Ratio (for example,
  base-case dashboard view showing Projected Savings of RM1,433,368, Required
  Savings of RM771,250, Readiness Ratio of 185.85%, and Real Return Rate of
  3.70% under the selected Selangor / base parameters — verify exact final
  values from your latest run).
- Comparison across Malaysian states and income groups, plus sensitivity
  exploration across retirement age, EPF dividend assumptions, inflation shocks,
  and income replacement rates.
- Interactive Streamlit dashboard (app.py, hosted at
  https://gryffindor-retirement-readiness.streamlit.app/) accompanied by static
  layout documentation (Data Product.pdf) and dashboard view captures.

How to access the interactive data product:
Visit the live interactive dashboard directly at:
https://gryffindor-retirement-readiness.streamlit.app/
Alternatively, extract the submission package, open a terminal in the folder
containing app.py, and run `streamlit run app.py` (or view the static export in
Data Product.pdf for layout reference).

--------------------------------------------------------------------------------
8. PROJECT DELIVERABLES
--------------------------------------------------------------------------------
- Written report (PDF)
- Interactive data product (https://gryffindor-retirement-readiness.streamlit.app/)
- Source code
- Supporting datasets
- Generated outputs

Team GRYFFINDOR — MDIT 2026
