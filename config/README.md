# Model Configuration

## 1. Overview

The `config/` directory contains the engineering, statistical, financial, and computational assumptions used by the Capital Budget Monte Carlo Analysis framework.

Configuration files separate project-specific assumptions from the underlying computational implementation. This allows alternative assumptions and simulation scenarios to be evaluated without modifying the Python source code.

During Phase 1, configuration parameters are based primarily on illustrative engineering judgment. Historical data acquisition, statistical calibration, and advanced probabilistic modeling will be introduced in subsequent development phases.

## 2. Directory Structure

```text
config/
├── README.md
├── uncertainty_assumptions.yaml
├── schedule_assumptions.yaml
└── simulation.yaml
```

| File | Description |
|---|---|
| `uncertainty_assumptions.yaml` | Probability distributions and uncertainty parameters associated with baseline cost items. |
| `schedule_assumptions.yaml` | Project durations, permitting uncertainty, available float, escalation rates, and incremental delay costs. |
| `simulation.yaml` | Monte Carlo execution parameters and capital budget assumptions. |

The deterministic baseline estimate is maintained separately in `data/inputs/baseline_estimate.csv`.

## 3. General Configuration Conventions

The following conventions apply throughout the configuration files.

| Parameter | Convention |
|---|---|
| Currency | United States dollars (USD) |
| Duration | Months |
| Percentage rates | Decimal representation |
| Probability | Decimal value between 0 and 1 |
| Cost multipliers | Dimensionless |
| Simulation iterations | Positive integer |
| Random seed | Nonnegative integer |
| Cost item identifiers | Consistent with the baseline estimate |

Percentage values shall be expressed as decimals. For example, an annual escalation rate of 4% is represented as `0.04`.

Configuration files shall contain input assumptions rather than calculated analytical results.

## 4. Cost Uncertainty Assumptions

### 4.1 Purpose

The `uncertainty_assumptions.yaml` file defines the uncertainty associated with individual construction and project-level cost items.

The deterministic baseline estimate establishes the reference cost for each item. Probability distributions represent potential variability relative to those reference costs.

### 4.2 Probability Distribution

Phase 1 utilizes triangular probability distributions.

The triangular distribution is a continuous probability distribution suitable for illustrative engineering models where limited empirical data are available but reasonable distribution bounds and a mode can be established through engineering judgment.

Each distribution is defined by three parameters.

| Parameter | Symbol | Description |
|---|---|---|
| `minimum` | a | Lower bound of the probability distribution. |
| `mode` | c | Value at which the probability density function reaches its maximum. |
| `maximum` | b | Upper bound of the probability distribution. |

Distribution parameters must satisfy the following conditions:

```text
a <= c <= b
a < b
```

The minimum and maximum values represent assumed distribution bounds, not statistically established confidence limits.

The mode represents the peak of the probability density function and is not necessarily equal to the expected value or median of the distribution.

### 4.3 Statistical Properties

#### Expected Value

The expected value of a triangular random variable is:

$$
\mathbb{E}[X] = \frac{a+b+c}{3}
$$

#### Variance

The variance of a triangular random variable is:

$$
\operatorname{Var}(X) =
\frac{a^2+b^2+c^2-ab-ac-bc}{18}
$$

#### Standard Deviation

The standard deviation is the square root of the variance:

$$
\sigma_X = \sqrt{\operatorname{Var}(X)}
$$

These analytical properties provide independent benchmarks for verifying the statistical characteristics of generated random samples.

### 4.4 Cost Multipliers

Cost uncertainty is represented using dimensionless multipliers applied to deterministic baseline costs.

| Multiplier | Interpretation |
|---:|---|
| 0.80 | 20% below baseline cost |
| 0.90 | 10% below baseline cost |
| 1.00 | Equal to baseline cost |
| 1.15 | 15% above baseline cost |
| 1.25 | 25% above baseline cost |
| 1.40 | 40% above baseline cost |

The simulated cost of an individual estimate item is calculated as:

$$
C_i = B_i M_i
$$

Where:

| Variable | Definition |
|---|---|
| $C_i$ | Simulated cost of estimate item i |
| $B_i$ | Deterministic baseline cost of estimate item i |
| $M_i$ | Randomly sampled cost multiplier for estimate item i |

The expected cost of an individual estimate item is:

$$
\mathbb{E}[C_i] = B_i \mathbb{E}[M_i]
$$

For a triangular cost multiplier:

$$
\mathbb{E}[C_i] = B_i \frac{a_i+b_i+c_i}{3}
$$

The expected cost is not necessarily equal to the modal cost, particularly when the probability distribution is asymmetric.

### 4.5 Phase 1 Uncertainty Parameters

| Item ID | Cost Item | Minimum | Mode | Maximum |
|---|---|---:|---:|---:|
| C01 | Open-cut water main | 0.85 | 1.00 | 1.25 |
| C02 | HDD installation | 0.80 | 1.00 | 1.40 |
| C03 | Isolation valves and appurtenances | 0.90 | 1.00 | 1.20 |
| C04 | Connections and tie-ins | 0.85 | 1.00 | 1.30 |
| C05 | Surface restoration | 0.85 | 1.00 | 1.25 |
| C06 | Maintenance of traffic | 0.90 | 1.00 | 1.25 |
| C07 | Testing and commissioning | 0.95 | 1.00 | 1.15 |
| C08 | Mobilization and general conditions | 0.90 | 1.00 | 1.20 |
| S01 | Design, permitting and engineering | 0.95 | 1.00 | 1.15 |
| S02 | Construction engineering and inspection | 0.90 | 1.00 | 1.25 |

These parameters are preliminary illustrative assumptions subject to engineering review.

A mode of 1.00 establishes the deterministic baseline cost as the modal value of the corresponding cost distribution. This does not imply that the baseline cost equals the expected value.

### 4.6 Engineering Basis

Different cost items are assigned different uncertainty ranges to reflect their relative exposure to construction, market, and project delivery uncertainty.

| Cost Item | Potential Sources of Uncertainty |
|---|---|
| Open-cut water main | Material pricing, labor productivity, excavation conditions, and installation costs. |
| HDD installation | Subsurface conditions, drilling productivity, specialized equipment, and contractor pricing. |
| Isolation valves | Equipment pricing, material availability, and installation requirements. |
| Connections and tie-ins | Existing utility conditions, shutdown requirements, and construction complexity. |
| Surface restoration | Restoration requirements, material costs, and construction conditions. |
| Maintenance of traffic | Traffic control requirements, equipment costs, and implementation complexity. |
| Testing and commissioning | Testing requirements, corrective work, and commissioning complexity. |
| Mobilization and general conditions | Contractor overhead, equipment mobilization, and project administration. |
| Design and permitting | Engineering effort, agency coordination, and design requirements. |
| Construction engineering and inspection | Inspection effort, staffing requirements, and construction administration. |

These factors provide a conceptual basis for assigning uncertainty ranges. They do not constitute empirical evidence supporting the selected numerical parameters.

### 4.7 Worked Example

The baseline estimate for open-cut water main installation is:

```text
Quantity:             14,200 LF
Unit Price:           $340/LF
Baseline Cost:        $4,828,000
```

Using the assumed triangular distribution:

```text
Minimum Multiplier:   0.85
Mode Multiplier:      1.00
Maximum Multiplier:   1.25
```

The corresponding cost distribution parameters are:

| Parameter | Calculation | Cost |
|---|---|---:|
| Minimum | $4,828,000 × 0.85 | $4,103,800 |
| Mode | $4,828,000 × 1.00 | $4,828,000 |
| Maximum | $4,828,000 × 1.25 | $6,035,000 |
| Expected value | $4,828,000 × (0.85 + 1.00 + 1.25) / 3 | $4,988,933.33 |

The expected cost multiplier is:

$$
\mathbb{E}[M] = \frac{0.85+1.00+1.25}{3}
= 1.033333
$$

The variance of the cost multiplier is:

$$
\operatorname{Var}(M) \approx 0.006806
$$

The standard deviation of the cost multiplier is:

$$
\sigma_M \approx 0.082496
$$

These values provide independent analytical benchmarks for verifying the uncertainty sampling implementation.

The empirical mean and standard deviation obtained from random samples should approximate their theoretical counterparts as the sample size increases.

### 4.8 NumPy Parameter Mapping

The configuration parameter names correspond to the arguments used by NumPy's triangular random sampling method.

| Configuration Parameter | NumPy Parameter |
|---|---|
| `minimum` | `left` |
| `mode` | `mode` |
| `maximum` | `right` |
| Simulation iterations | `size` |

This mapping allows configuration parameters to be passed directly to the applicable numerical sampling method.

### 4.9 Phase 1 Limitations

- Cost quantities remain fixed.
- Cost multipliers are sampled independently.
- All uncertain cost items utilize triangular distributions.
- Distribution parameters have not been calibrated against historical observations.
- Correlation between construction cost items is not explicitly modeled.
- Extraordinary discrete risk events shall be distinguished from ordinary cost variability when introduced.

## 5. Schedule Assumptions

### 5.1 Purpose

The `schedule_assumptions.yaml` file defines project timing assumptions and the potential financial consequences of permitting-related delays.

The Phase 1 schedule model is intended to quantify incremental financial exposure rather than reproduce a detailed critical path construction schedule.

### 5.2 Baseline Project Schedule

| Parameter | Duration |
|---|---:|
| `design_duration` | 12 months |
| `permitting_duration` | 9 months |
| `procurement_duration` | 3 months |
| `construction_duration` | 18 months |

These durations establish the general project delivery context.

Design, permitting, and procurement activities may overlap. Therefore, individual activity durations shall not be automatically summed to establish the total project duration.

### 5.3 Permitting Uncertainty

Permitting uncertainty is represented using a triangular probability distribution.

| Parameter | Description | Assumed Value |
|---|---|---:|
| `minimum_duration` | Lower bound of permitting duration | 6 months |
| `mode_duration` | Mode of permitting duration | 9 months |
| `maximum_duration` | Upper bound of permitting duration | 18 months |
| `permitting_duration` | Deterministic baseline permitting duration | 9 months |
| `available_float` | Available schedule float | 3 months |

The hypothetical project includes an HDD crossing beneath the Intracoastal Waterway. Potential permitting uncertainty may arise from regulatory coordination, agency review durations, requests for additional information, and environmental requirements.

The assumed durations are illustrative and are not based on verified agency processing records.

The expected permitting duration is:

$$
\mathbb{E}[T_p] = \frac{6+9+18}{3}
= 11 \text{ months}
$$

Although the modal permitting duration is nine months, the asymmetric distribution produces an expected duration of eleven months.

The expected permitting duration shall not be interpreted directly as the expected project delay. Project delay depends on the baseline permitting duration, available float, and the nonlinear delay calculation.

### 5.4 Permitting Delay

Permitting delay represents the amount by which the simulated permitting duration exceeds the baseline permitting duration.

$$
D_p = \max(0,T_s-T_b)
$$

Where:

| Variable | Definition |
|---|---|
| $D_p$ | Permitting delay, months |
| $T_s$ | Simulated permitting duration, months |
| $T_b$ | Baseline permitting duration, months |

Effective project delay represents the portion of permitting delay that cannot be absorbed by available schedule float.

$$
D_e = \max(0,D_p-F)
$$

Where:

| Variable | Definition |
|---|---|
| $D_e$ | Effective project delay, months |
| $D_p$ | Permitting delay, months |
| $F$ | Available schedule float, months |

Early permit issuance does not generate a negative delay or an assumed financial benefit during Phase 1.

### 5.5 Construction Cost Escalation

Construction cost escalation represents the incremental increase in construction costs resulting from an effective project delay.

| Parameter | Assumed Value |
|---|---:|
| `annual_rate` | 0.04 |
| Escalation method | Compound escalation |
| Escalation basis | Eligible construction costs |

The incremental escalation cost is calculated as:

$$
C_e = B_c \left[(1+r)^{D_e/12}-1\right]
$$

Where:

| Variable | Definition |
|---|---|
| $C_e$ | Incremental construction escalation cost, USD |
| $B_c$ | Construction cost subject to escalation, USD |
| $r$ | Annual escalation rate |
| $D_e$ | Effective project delay, months |

The escalation calculation represents additional escalation beyond the planned project schedule. Escalation already incorporated into baseline costs shall not be counted again.

For Phase 1, the eligible construction cost may be approximated using the entire construction subtotal. More detailed expenditure timing and procurement assumptions may be introduced in later phases.

### 5.6 Incremental Delay Costs

Effective project delays may generate additional engineering and owner administrative expenses.

| Parameter | Assumed Value |
|---|---:|
| `additional_engineering_per_month` | $15,000/month |
| `additional_owner_cost_per_month` | $5,000/month |
| Total incremental monthly cost | $20,000/month |

Incremental delay costs are calculated as:

$$
C_d = D_e(R_e+R_o)
$$

Where:

| Variable | Definition |
|---|---|
| $C_d$ | Incremental delay cost, USD |
| $D_e$ | Effective project delay, months |
| $R_e$ | Incremental monthly engineering cost, USD/month |
| $R_o$ | Incremental monthly owner cost, USD/month |

These costs represent incremental expenses beyond the baseline project estimate.

### 5.7 Worked Example

Assume the following permitting scenario:

| Parameter | Value |
|---|---:|
| Simulated permitting duration | 15 months |
| Baseline permitting duration | 9 months |
| Available float | 3 months |
| Construction subtotal | $8,984,000 |
| Annual escalation rate | 4.00% |

The resulting schedule impacts are:

```text
Permitting Delay = max(0, 15 - 9)
                 = 6 months

Effective Delay  = max(0, 6 - 3)
                 = 3 months
```

The incremental engineering and owner costs are:

```text
Engineering Cost = 3 × $15,000
                 = $45,000

Owner Cost       = 3 × $5,000
                 = $15,000

Total Delay Cost = $60,000
```

The incremental construction escalation cost is calculated using:

$$
C_e = 8{,}984{,}000
\left[(1.04)^{3/12}-1\right]
$$

The total incremental project cost is:

$$
C_{\text{incremental}} = C_e+C_d
$$

This example provides an independent benchmark for verifying the schedule and escalation modules.

### 5.8 Phase 1 Limitations

- A detailed critical path schedule is not modeled.
- Permitting uncertainty is represented by a single aggregate duration.
- Available float remains fixed.
- The annual escalation rate remains fixed.
- Construction expenditure timing is simplified.
- Early completion savings are excluded.
- Incremental monthly delay costs remain constant.
- Schedule-related costs must not duplicate costs already represented by uncertainty multipliers or discrete risk events.

## 6. Simulation Assumptions

### 6.1 Purpose

The `simulation.yaml` file defines the computational execution parameters and financial thresholds used during Monte Carlo simulation and subsequent capital budget analysis.

### 6.2 Proposed Simulation Parameters

| Parameter | Proposed Value | Description |
|---|---:|---|
| `iterations` | 20,000 | Number of simulated project cost realizations. |
| `random_seed` | 42 | Initial seed supporting reproducible random sampling. |
| `authorized_budget` | 12,344,100 | Fixed capital funding threshold in USD. |
| `confidence_levels` | 0.50, 0.80, 0.90 | Selected cumulative cost probability levels. |

The parameter names shall be maintained consistently with the implemented simulation configuration file.

### 6.3 Simulation Iterations

Each Monte Carlo iteration represents one possible realization of the hypothetical project's total cost.

During each iteration, uncertain cost inputs are sampled from their respective probability distributions and combined to calculate a simulated total project cost.

The number of iterations affects the numerical stability of estimated probabilities and cost quantiles.

An initial production run of 20,000 iterations is proposed for Phase 1. Smaller simulation sizes may be used during development and debugging.

The selected iteration count does not guarantee statistical convergence. Numerical stability should be evaluated before final results are reported.

### 6.4 Random Seed

The random seed initializes the pseudorandom number generator.

Maintaining a fixed random seed supports reproducibility when the model inputs, sampling sequence, implementation, and computational environment remain unchanged.

The seed does not affect the underlying probability distributions.

A single random number generator should be initialized for each simulation run and reused throughout that run. Reinitializing the generator for every cost item using the same seed may introduce unintended statistical dependence.

### 6.5 Capital Budget Basis

The hypothetical project capital budget is established as follows:

| Cost Component | Amount |
|---|---:|
| Construction subtotal | $8,984,000 |
| Design, permitting and engineering | $1,050,000 |
| Construction engineering and inspection | $700,000 |
| Deterministic baseline estimate | $10,734,000 |
| Owner contingency (15%) | $1,610,100 |
| Authorized capital budget | $12,344,100 |

Owner contingency represents available funding for uncertainty and risk rather than an additional simulated project expense.

The authorized capital budget remains fixed throughout each simulation run unless an alternative funding scenario is explicitly evaluated.

### 6.6 Total Simulated Project Cost

The initial simulation model calculates total project cost by summing the sampled construction and soft-cost items.

$$
C_{\text{total}} =
\sum_{i=1}^{n} B_i M_i
$$

Where:

| Variable | Definition |
|---|---|
| $C_{\text{total}}$ | Total simulated project cost |
| $n$ | Number of baseline estimate items |
| $B_i$ | Deterministic baseline cost of item i |
| $M_i$ | Sampled cost multiplier for item i |

As additional Phase 1 capabilities are implemented, the model may incorporate incremental risk and schedule-related costs.

$$
C_{\text{total}} =
\sum_{i=1}^{n} B_i M_i+C_r+C_e+C_d
$$

Where:

| Variable | Definition |
|---|---|
| $C_r$ | Incremental discrete risk costs |
| $C_e$ | Incremental escalation costs |
| $C_d$ | Incremental delay costs |

Incremental cost components shall only be included where they represent distinct financial consequences.

### 6.7 Budget Sufficiency

Budget sufficiency represents the estimated probability that total project cost will remain within the authorized capital budget.

$$
P(C_{\text{total}} \leq B_{\text{auth}})
$$

The Monte Carlo estimate of budget sufficiency is:

$$
\hat{p} = \frac{N_{\text{within}}}{N}
$$

Where:

| Variable | Definition |
|---|---|
| $\hat{p}$ | Estimated probability of budget sufficiency |
| $N_{\text{within}}$ | Number of simulations within the authorized budget |
| $N$ | Total number of simulations |
| $B_{\text{auth}}$ | Authorized capital budget |

Budget exceedance represents the complementary probability:

$$
P_{\text{exceedance}} = 1-\hat{p}
$$

A simulated project cost equal to the authorized budget is considered within budget.

### 6.8 Cost Quantiles and Percentiles

Cost quantiles represent estimated funding thresholds associated with selected cumulative probabilities.

For a continuous project cost distribution, the cumulative distribution function is defined as:

$$
F_C(x) = P(C_{\text{total}} \leq x)
$$

The cost quantile associated with cumulative probability p is:

$$
Q(p) = F_C^{-1}(p)
$$

| Percentile | Quantile | Interpretation |
|---|---|---|
| P50 | Q(0.50) | Approximately 50% of simulated project costs are at or below this value. |
| P80 | Q(0.80) | Approximately 80% of simulated project costs are at or below this value. |
| P90 | Q(0.90) | Approximately 90% of simulated project costs are at or below this value. |

These percentiles are conditional on the model assumptions. They are not guarantees of actual project outcomes or statistical confidence intervals for estimated parameters.

### 6.9 Contingency Requirements

The modeled contingency requirement at a selected quantile is calculated relative to the deterministic baseline estimate.

$$
C_{\text{contingency}}(p) =
\max(0,Q(p)-B_{\text{base}})
$$

Additional funding requirements are calculated relative to the authorized capital budget.

$$
C_{\text{additional}}(p) =
\max(0,Q(p)-B_{\text{auth}})
$$

Where:

| Variable | Definition |
|---|---|
| $Q(p)$ | Project cost quantile at cumulative probability p |
| $B_{\text{base}}$ | Deterministic baseline estimate |
| $B_{\text{auth}}$ | Authorized capital budget |

These calculations distinguish total contingency requirements from additional funding requirements.

## 7. Configuration Validation

Configuration parameters should be checked before executing the applicable analytical calculations.

| Parameter | Validation Requirement |
|---|---|
| Cost item identifiers | Must correspond to baseline estimate items. |
| Distribution parameters | Minimum ≤ mode ≤ maximum, with minimum strictly less than maximum. |
| Cost multipliers | Must be nonnegative. |
| Project durations | Must be nonnegative. |
| Available float | Must be nonnegative. |
| Escalation rate | Must be nonnegative under Phase 1 assumptions. |
| Monthly delay costs | Must be nonnegative. |
| Simulation iterations | Must be a positive integer. |
| Random seed | Must be a nonnegative integer. |
| Authorized budget | Must be positive. |
| Confidence levels | Must be greater than zero and less than one. |

Phase 1 validation may be implemented using basic Python conditional statements and standard exceptions. Advanced configuration validation frameworks are not required.

## 8. Relationship to the Source Package

| Configuration File | Primary Source Modules |
|---|---|
| All YAML files | `core/configuration.py` |
| `uncertainty_assumptions.yaml` | `uncertainty/sampling.py` |
| `schedule_assumptions.yaml` | `schedule/delays.py` |
| `schedule_assumptions.yaml` | `schedule/escalation.py` |
| `simulation.yaml` | `simulation/engine.py` |
| `simulation.yaml` | `analysis/budget.py` |

Configuration files shall be loaded into Python dictionaries using PyYAML.

Analytical functions should receive the relevant parameters as function arguments rather than independently loading configuration files.

This separation supports independent development, testing, and reuse of computational functions.

## 9. Assumption Classification

Configuration assumptions shall be distinguished according to their supporting basis.

| Classification | Description |
|---|---|
| Engineering judgment | Assumptions established using engineering knowledge and professional experience. |
| Empirical evidence | Assumptions supported by historical observations or documented research. |
| Computational setting | Parameters controlling numerical execution rather than engineering behavior. |
| Scenario definition | Values defining the hypothetical project or funding scenario. |

Phase 1 cost uncertainty and schedule parameters are illustrative engineering assumptions pending review and future empirical calibration.

Simulation iterations and random seeds are computational settings.

The baseline estimate and authorized capital budget are hypothetical scenario definitions.

## 10. Future Development

Configuration capabilities will expand progressively throughout the project.

| Phase | Planned Expansion |
|---|---|
| Phase 1 | Foundational uncertainty, schedule, and simulation assumptions. |
| Phase 2 | Historical data calibration and alternative probability distributions. |
| Phase 3 | Correlated variables, conditional risk events, probabilistic escalation, and advanced schedule uncertainty. |
| Phase 4 | Formal configuration validation, reusable scenario definitions, and execution metadata. |
| Phase 5 | User-configurable engineering decision-support applications. |

Additional configuration files shall be introduced only when required by implemented analytical capabilities.

## 11. Configuration Management

Configuration files shall be maintained under version control.

Changes to assumptions should be documented through meaningful Git commits and, where appropriate, the project assumptions register.

The YAML files represent the authoritative machine-readable configuration inputs. This README documents their interpretation and analytical basis.

When configuration parameters are revised, the corresponding documentation and verification benchmarks should be reviewed for consistency.

The objective is to maintain a transparent, reproducible, and progressively extensible computational research framework.