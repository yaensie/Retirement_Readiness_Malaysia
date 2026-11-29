# An Actuarial Assessment of Retirement Readiness and Savings Adequacy Across Malaysian States and Income Groups
**Alignment:** SDG 8 (Decent Work and Economic Growth) | **Institution:** Universiti Kebangsaan Malaysia (UKM)

---

## 1. Executive Summary & Methodology
This study evaluates retirement savings adequacy across all 16 Malaysian states and Federal Territories using official OpenDOSM datasets (`wages_state`, `cpi_2d_state`, `lifetables_state`, `hies_state`) and EPF historical dividend rates (2017–2024).

* **Retirement Readiness Ratio:**
  $$\text{Readiness Ratio} = \frac{\text{Projected Retirement Savings}}{\text{Required Retirement Savings}} \times 100\%$$
* **Accumulation Phase (Ages 25–60, $n = 35$ years):** Future value of annual EPF contributions (11% employee + 13% employer for monthly wages $\le \text{RM}5,000$; 12% employer above $\text{RM}5,000$), assuming nominal wage growth $g$ tracks state-level annual CPI inflation $\pi$ ($g = \pi$) and nominal EPF dividend $i = 5.87\%$ (2017–2024 Conventional mean).
* **Decumulation Phase (From Age 60):** Present value of a real annuity-immediate funding an assumed **60% income replacement rate** (explicitly treated as a modelling benchmark rather than a statutory standard) over each state's remaining life expectancy at age 60–64 ($e_{60-64}$), discounted at the real interest rate $r = \frac{1 + i}{1 + \pi} - 1$.

---

## 2. Key Findings by Research Question

### RQ1: State-Level Retirement Readiness Gaps
* Under the **Base Case** (5.87% dividend, 60% replacement rate, retirement at age 60), **W.P. Putrajaya (185.62% median; 177.89% mean)** and **Selangor (185.85%)** exhibit the lowest Retirement Readiness Ratios, followed by **Johor (219.32%)** and **Pulau Pinang (220.05%)**.
* Lower ratios in urban/high-income jurisdictions are driven by higher state inflation (W.P. Putrajaya 2.61%, Selangor 2.10%) compressing the real interest rate $r$, coupled with longer post-retirement longevity in Selangor ($e_{60-64} = 22.1$ years) and higher final pre-retirement salaries requiring larger annuity reserves.

### RQ2: Influence of Income Level (Median vs. Mean Wage)
* When nominal wages grow at the inflation rate with a positive real return ($r > 0$), baseline readiness ratios remain identical across proportional wage levels within the same contribution tier (e.g., Selangor at 185.85% for both median RM3,547 and mean RM4,258).
* However, **W.P. Putrajaya** drops from **185.62%** (median RM4,828) to **177.89%** (mean RM5,417) because salaries exceeding RM5,000 trigger a 1-percentage-point reduction in statutory employer EPF contribution (from 13% to 12%).

### RQ3: Sensitivity to Inflation and EPF Dividend Assumptions
* Replacing the Conventional dividend (5.87%) with the **Simpanan Shariah historical mean (5.54%)** reduces readiness ratios by roughly **16 to 24 percentage points** across focus states (e.g., Selangor: 185.85% $\rightarrow$ 168.91%).
* Under an adverse **Macroeconomic Stress Scenario** (4.50% dividend and +1.50 percentage points inflation shock), readiness ratios fall below the **100% adequacy threshold** in **Selangor (81.39%)**, **W.P. Putrajaya (86.44%)**, and **Johor (98.26%)**, with **W.P. Kuala Lumpur (100.07%)** borderline adequate.

### RQ4: Impact of Retirement Age (55 vs. 60 vs. 65)
* Retiring early at **age 55** sharply lowers readiness due to 5 fewer contribution years and a longer payout horizon (e.g., W.P. Putrajaya drops to **121.74%**, Selangor to **125.97%**).
* Deferring retirement to **age 65** boosts readiness substantially across all states (e.g., Selangor rises from **185.85%** to **283.05%**, W.P. Putrajaya from **185.62%** to **300.68%**).

---

## 3. Limitations & SDG 8 Policy Recommendations
* **Methodological Limitations:** Assumes uninterrupted formal employment from age 25 to 60 without pre-retirement withdrawals (e.g., Akaun Fleksibel/housing withdrawals), uses separate state and age wage series, and evaluates individual wage replacement rather than household expenditure (`HIES`).
* **Policy Recommendations (SDG 8):**
  1. **Inflation-Indexed Adequacy Benchmarks:** Align EPF basic savings targets with regional cost-of-living and state CPI differentials rather than a single nationwide nominal threshold.
  2. **Incentivized Voluntary Top-Ups & Phased Retirement:** Encourage voluntary contributions (i-Saraan / i-Topup) and flexible post-60 employment pathways to harness compounding and shorten annuity drawdown duration.
  3. **Wage Growth & Formalization:** Promote productivity-linked real wage growth ($g > \pi$) and formal social protection coverage for informal/gig workers under SDG 8.3 and 8.5.
