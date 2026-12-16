# Capital Budget Monte Carlo: Modeling Workflow Concept

**Project:** What Is the Probability Our Capital Budget Will Be Enough?  
**Status:** Initial model development; prior to historical data acquisition and model calibration  
**Case:** Hypothetical municipal 16-inch water transmission main, including an 800 LF HDD crossing beneath the Intracoastal Waterway (ICW)

## 1. Purpose

This document explains how the hypothetical project estimate, uncertainty assumptions, historical data, and Monte Carlo simulation fit together.

The primary objective is to estimate the probability that the total project cost will remain within the authorized capital budget and to quantify contingency requirements at selected confidence levels.

The project will be developed incrementally, beginning with a simplified Monte Carlo simulation using hypothetical construction costs and uncertainty assumptions.

Historical data, more advanced risk modeling, and additional analytical capabilities will be introduced as the project progresses.

## 2. Starting Point: Hypothetical Project and Budget

| Component | Preliminary Amount |
|---|---:|
| Base construction | $8,984,000 |
| Design and permitting | $1,050,000 |
| Construction engineering and inspection (CEI) | $700,000 |
| **Pre-contingency baseline estimate** | **$10,734,000** |
| Owner contingency (15% of baseline) | $1,610,100 |
| **Authorized hypothetical capital budget** | **$12,344,100** |

These figures are illustrative assumptions, not validated historical bid prices.

### 2.1 Baseline Estimate

The baseline estimate is maintained in:

`data/inputs/baseline_estimate.csv`

This file contains the detailed project cost estimate used as the starting point for the analysis.

### 2.2 Project Configuration

The project and simulation settings are maintained in:

`config/simulation.yaml`

The configuration contains:

- Project identification and description.
- Pre-contingency baseline estimate.
- Owner contingency.
- Authorized hypothetical capital budget.
- Number of simulation iterations.
- Random seed.
- Percentiles to calculate and report.

The detailed baseline estimate in the CSV file must agree with the baseline total recorded in the configuration file.

### 2.3 Treatment of Contingency

The owner contingency represents additional funds reserved for uncertainty and unforeseen costs.

Contingency is a funding allowance, not an additional construction expense added to each simulation result.

The authorized budget will remain fixed during the initial analysis. If subsequent historical evidence indicates that the baseline estimate should be revised, the original and revised estimates will be documented separately.

## 3. End-to-End Workflow

The overall project workflow will be developed in stages.

```text
Hypothetical project scope and baseline estimate
                     |
                     v
Establish initial uncertainty assumptions
                     |
                     v
Develop initial Monte Carlo simulation
                     |
                     v
Calculate and interpret statistical results
                     |
                     v
Verify computational accuracy
                     |
                     v
Acquire and evaluate historical evidence
                     |
                     v
Refine cost and uncertainty assumptions
                     |
                     v
Introduce advanced risk and schedule modeling
                     |
                     v
Develop dashboards and engineering applications
                     |
                     v
Document findings in technical case study
```

The initial objective is to understand and implement the fundamental Monte Carlo methodology before introducing more advanced analytical requirements.

## 4. Project Development Phases

### Phase 1 — Fundamental Monte Carlo Model

**Objective:** Develop a working understanding of Monte Carlo simulation using the hypothetical project estimate.

The primary research question is:

> What is the probability that the authorized $12,344,100 capital budget will be sufficient?

The initial model will:

1. Read the project configuration.
2. Read the baseline construction cost estimate.
3. Verify the baseline estimate total.
4. Establish simplified uncertainty assumptions.
5. Generate random cost samples.
6. Calculate the total project cost for each simulation.
7. Compare simulated project costs against the authorized budget.
8. Calculate descriptive statistics and selected percentiles.
9. Visualize the distribution of simulated project costs.

Design, permitting, and CEI costs may initially be treated as fixed values to simplify the model.

The initial uncertainty assumptions will be hypothetical and clearly documented.

Historical data acquisition, correlation modeling, discrete risk events, and schedule analysis are not required to complete Phase 1.

**Output:** A functional Python Monte Carlo model with basic statistical analysis and visualization.

### Phase 2 — Model Verification and Statistical Analysis

**Objective:** Establish confidence in the computational implementation.

Evaluate:

- Correctness of calculations.
- Reproducibility using a fixed random seed.
- Effects of changing the number of simulation iterations.
- Behavior of selected probability distributions.
- Stability of calculated percentiles.
- Sensitivity to changes in uncertainty assumptions.

Where practical, compare simulation results against known mathematical solutions or independently calculated results.

**Output:** A verified computational model with documented assumptions and numerical checks.

### Phase 3 — Historical Data Acquisition and Analysis

**Objective:** Develop an evidence-based understanding of construction cost uncertainty.

Collect, where accessible:

- Comparable water-main bid tabulations.
- Open-cut and HDD construction unit prices.
- Engineer's estimates and awarded bid prices.
- Construction and material price indices.
- Change orders and differing-site-condition records.
- Historical permitting durations.
- Estimate-to-actual project costs.

Record source information in `data/source_register.csv`.

Evaluate historical data for:

- Bid year.
- Geographic location.
- Pipe diameter.
- Installation method.
- Project size.
- Included construction scope.
- Subsurface conditions.
- Data completeness and comparability.

Normalize historical prices where appropriate and document any adjustments.

Historical bid-price variation should not automatically be interpreted as the uncertainty associated with the hypothetical project.

**Output:** Historical datasets, exploratory analysis, and documented data limitations.

### Phase 4 — Model Calibration and Advanced Risk Modeling

**Objective:** Refine the initial model using historical evidence and engineering judgment.

Potential model enhancements include:

| Uncertainty Component | Description |
|---|---|
| Bid-price uncertainty | Variation in future construction unit prices. |
| Quantity uncertainty | Variation in installed construction quantities. |
| Construction risk events | Utility conflicts, differing site conditions, and HDD complications. |
| Schedule uncertainty | Permitting durations, approval delays, and construction schedule impacts. |
| Escalation | Changes in construction costs associated with future procurement dates. |
| Extended services | Additional engineering, permitting, or CEI costs. |
| Correlation | Relationships between uncertain construction cost variables. |

Classify supporting evidence as:

- **A:** Directly relevant historical observations.
- **B:** Related or proxy evidence.
- **C:** Documented engineering judgment.

Use sensitivity or scenario analysis where sufficient historical observations are unavailable.

Avoid counting the same cost or risk more than once.

**Output:** A refined probabilistic capital budget model with documented uncertainty assumptions.

### Phase 5 — Streamlit Dashboard

**Objective:** Develop an interactive demonstration of the completed computational model.

Potential dashboard features include:

- Baseline project estimate.
- Authorized capital budget.
- Simulated project cost distribution.
- Probability of budget sufficiency.
- Probability of budget exceedance.
- Construction cost percentiles.
- Required contingency.
- Additional funding requirements.
- Sensitivity analysis.
- Scenario comparisons.

The dashboard will use hypothetical or authorized public data.

The computational model will remain independent of the Streamlit interface.

**Output:** An interactive capital budget analysis application.

### Phase 6 — Excel Implementation

**Objective:** Evaluate how the computational methodology can be integrated into conventional engineering cost estimating workflows.

The Excel implementation will investigate using Boardflare or another approved Python interface to:

- Read construction cost estimate data from Excel.
- Read simulation settings and uncertainty assumptions.
- Execute the Monte Carlo model.
- Return statistical results to Excel.
- Present results through conventional engineering worksheets and charts.

Results will be verified against the independent Python implementation.

The objective is to make probabilistic cost estimating accessible to practicing engineers without requiring a separate local Python installation.

**Output:** A prototype Excel-based probabilistic construction cost estimating workbook.

### Phase 7 — Technical Case Study and Publication

**Objective:** Document and communicate the completed research.

The personal website will emphasize:

- Mathematical methodology.
- Computational implementation.
- Model verification.
- Engineering applications.
- Research findings and limitations.
- Streamlit dashboard.

LinkedIn publications will emphasize:

- Practical engineering applications.
- Limitations of deterministic cost estimates.
- Risk-based contingency.
- Capital budget uncertainty.
- Implementation within familiar Excel workflows.

Publications will be based on completed and verified research.

**Output:** Technical case study, professional articles, and interactive demonstrations.

## 5. Monte Carlo Simulation Methodology

### 5.1 Initial Model

The initial model will generate possible construction costs by sampling from defined probability distributions.

For an individual construction item:

$$
C_i = Q_i \times U_i
$$

Where:

- $C_i$ = Construction item cost.
- $Q_i$ = Construction item quantity.
- $U_i$ = Sampled unit cost.

The initial model may hold quantities fixed while allowing unit costs to vary.

The total construction cost for each iteration is:

$$
C_{\mathrm{construction}} = \sum_{i=1}^{n} C_i
$$

The total project cost is:

$$
C_{\mathrm{total}} =
C_{\mathrm{construction}}
+ C_{\mathrm{design/permit}}
+ C_{\mathrm{CEI}}
$$

Each iteration produces one possible total project cost.

The initial simulation settings are:

| Parameter | Value |
|---|---:|
| Number of iterations | 100,000 |
| Random seed | 42 |

The number of iterations and random seed are maintained in `config/simulation.yaml`.

### 5.2 Future Model Expansion

As the model progresses, additional cost components may be introduced:

$$
C_{\mathrm{total}} =
C_{\mathrm{construction}}
+ C_{\mathrm{design/permit}}
+ C_{\mathrm{CEI}}
+ C_{\mathrm{risk}}
+ C_{\mathrm{delay}}
$$

These additional components are not required for Phase 1.

Each additional cost component must represent a distinct cost effect to avoid double-counting uncertainty.

## 6. Statistical Analysis and Capital Budget Evaluation

### 6.1 Descriptive Statistics

Calculate basic statistics from the simulated total project costs:

- Minimum.
- Maximum.
- Mean.
- Median.
- Standard deviation.

### 6.2 Percentiles

The percentiles to calculate are defined in `config/simulation.yaml`.

| Percentile | Interpretation |
|---|---|
| P10 | 10% modeled probability that project cost will be at or below this amount. |
| P50 | 50% modeled probability that project cost will be at or below this amount. |
| P80 | 80% modeled probability that project cost will be at or below this amount. |
| P90 | 90% modeled probability that project cost will be at or below this amount. |
| P95 | 95% modeled probability that project cost will be at or below this amount. |

The percentiles summarize simulation results. They do not control how random costs are generated.

### 6.3 Probability of Budget Sufficiency

Calculate the percentage of simulated project costs that are less than or equal to the authorized budget.

$$
P_{\mathrm{sufficiency}} =
\frac{N_{\mathrm{within\ budget}}}{N_{\mathrm{total}}}
$$

### 6.4 Probability of Budget Exceedance

Calculate the percentage of simulated project costs that exceed the authorized budget.

$$
P_{\mathrm{exceedance}} =
\frac{N_{\mathrm{over\ budget}}}{N_{\mathrm{total}}}
$$

### 6.5 Required Contingency

Calculate the contingency required to achieve a selected confidence level.

$$
C_{\mathrm{required}} =
\max(0, C_{P_p} - C_{\mathrm{baseline}})
$$

For example, the required P80 contingency is the difference between the P80 project cost and the pre-contingency baseline estimate, with a minimum value of zero.

### 6.6 Additional Funding Requirements

Calculate the additional funding required to achieve a selected confidence level.

$$
F_{\mathrm{additional}} =
\max(0, C_{P_p} - B_{\mathrm{authorized}})
$$

The calculated probabilities and confidence levels depend on the assumptions used in the model. They are not guarantees of actual project costs.

## 7. Example: How Construction Cost Data Enters the Model

Suppose the preliminary estimate assumes $340/LF for an open-cut water-main installation item.

During Phase 1, hypothetical minimum, most likely, and maximum unit costs may be established using engineering judgment.

A probability distribution can then be used to generate possible unit costs.

Each sampled unit cost is multiplied by the estimated construction quantity to calculate a possible construction item cost.

During later phases, historical bid data will be used to evaluate and refine the initial assumptions.

Historical bid data primarily informs procurement-price uncertainty. It does not independently establish the probability or magnitude of construction change orders.

## 8. Special Treatment of the ICW HDD Crossing

The ICW crossing introduces two related but distinct exposures.

### 8.1 Direct Construction Exposure

- HDD bid prices.
- Geotechnical conditions.
- Drilling conditions.
- Construction complications.
- Differing site conditions.

### 8.2 Schedule Exposure

- Permitting duration.
- Requests for additional information.
- Approval restrictions.
- Potential critical-path delays.

Schedule delays create additional costs only through identifiable mechanisms, such as delayed procurement escalation, extended engineering services, remobilization, or contractor delay costs.

A long permit review does not automatically result in an equivalent construction delay or cost overrun.

Detailed ICW risk and schedule modeling will be introduced during later development phases.

## 9. What This Project Is and Is Not

**This project is:**

A computational research and decision-support analysis investigating the probability that an authorized capital budget will cover a hypothetical infrastructure project's eventual costs.

**This project is not:**

- A prediction of the exact final construction cost.
- Proof that the preliminary estimate is accurate.
- A guarantee that historical prices will recur.
- A replacement for professional engineering judgment.

The baseline estimate and uncertainty assumptions may be refined as additional evidence becomes available.

Changes to the authorized budget must be documented as separate funding scenarios.

## 10. Immediate Next Steps

The following activities are limited to the initial development phase:

1. Confirm the location of `data/inputs/baseline_estimate.csv`.
2. Verify that the baseline estimate totals $10,734,000.
3. Confirm the settings in `config/simulation.yaml`.
4. Read the baseline estimate and configuration into Python.
5. Develop a simple random sampling exercise.
6. Apply random sampling to construction unit costs.
7. Calculate simulated total project costs.
8. Calculate and interpret the resulting statistics.

Historical data acquisition, advanced risk modeling, dashboards, Excel implementation, and publication will follow as the project progresses.

## 11. Working Principle

Develop the computational model incrementally, prioritizing mathematical understanding, independent implementation, and verification before introducing additional complexity.

```text
Understand → Implement → Verify → Refine → Apply → Communicate
```
