# Project Structure

## 1. Architectural Overview

The Capital Budget Monte Carlo Analysis project is a modular applied engineering research project evaluating infrastructure cost uncertainty, capital budget sufficiency, and contingency requirements.

The project uses Python 3.12, uv, Spyder, NumPy, pandas, Matplotlib, PyYAML and pytest. SciPy may be introduced when justified. Development emphasizes independently written functions, explicit inputs and outputs, and engineering verification rather than generalized software frameworks.

The architecture establishes permanent domain boundaries. Modules are implemented progressively; future capabilities are not prerequisites for the first working model.

## 2. Repository Structure

```text
capital-budget-monte-carlo-analysis/
├── .github/
│   └── workflows/
│       └── ci.yml
├── config/
│   ├── simulation.yaml
│   ├── uncertainty_assumptions.yaml
│   ├── schedule_assumptions.yaml
│   ├── risk_events.yaml
│   └── scenarios.yaml
│
├── data/
│   ├── inputs/
│   │   └── baseline_estimate.csv
│   ├── raw/
│   │   ├── bid_tabulations/
│   │   ├── cost_indices/
│   │   ├── permitting/
│   │   └── construction_records/
│   ├── interim/
│   ├── processed/
│   ├── reference/
│   ├── source_register.csv
│   ├── data_dictionary.csv
│   └── README.md
│
├── docs/
│   ├── 00_project_overview/
│   │   ├── 00_project_overview.md
│   │   ├── 01_project_scope.md
│   │   ├── 02_project_scenario_and_cost_estimate.md
│   │   ├── 03_model_workflow_concept.md
│   │   └── 04_assumptions_register.md
│   ├── 01_architecture/
│   │   ├── 00_project_structure_phase_01.md
│   │   └── 01_long_term_project_structure.md
│   ├── 02_data_management/
│   │   └── 00_data_workflow.md
│   ├── 03_analytical_methodology/
│   │   ├── 00_deterministic_estimate.md
│   │   ├── 01_statistical_analysis.md
│   │   ├── 02_probability_distributions.md
│   │   ├── 03_uncertainty_modeling.md
│   │   ├── 04_construction_risk.md
│   │   ├── 05_schedule_risk.md
│   │   ├── 06_monte_carlo_simulation.md
│   │   ├── 07_capital_budget_analysis.md
│   │   └── 08_sensitivity_analysis.md
│   ├── 04_verification_validation/
│   │   └── 00_verification_plan.md
│   ├── 05_case_study/
│   │   └── 00_case_study.md
│   ├── 06_publications/
│   │   └── 00_engineering_judgment_article.md
│   └── 07_project_management/
│       └── checklists/
│           └── 00_project_milestones_checklist.md
├── scripts/
│   ├── 01_baseline_estimate.py
│   ├── 02_distribution_experiment.py
│   ├── 03_baseline_simulation.py
│   ├── 04_budget_analysis.py
│   ├── 05_historical_cost_analysis.py
│   ├── 06_construction_risk.py
│   ├── 07_schedule_risk.py
│   └── 08_scenario_analysis.py
├── src/
│   └── capital_budget_mc/
│       ├── __init__.py
│       ├── analysis/
│       │   ├── __init__.py
│       │   ├── budget.py
│       │   └── sensitivity.py
│       ├── core/
│       │   ├── __init__.py
│       │   └── configuration.py
│       ├── data/
│       │   ├── __init__.py
│       │   ├── ingestion.py
│       │   └── cleaning.py
│       ├── estimation/
│       │   ├── __init__.py
│       │   └── baseline.py
│       ├── reporting/
│       │   ├── __init__.py
│       │   └── visualization.py
│       ├── risk/
│       │   ├── __init__.py
│       │   └── events.py
│       ├── schedule/
│       │   ├── __init__.py
│       │   ├── delays.py
│       │   └── escalation.py
│       ├── simulation/
│       │   ├── __init__.py
│       │   └── engine.py
│       ├── statistics/
│       │   ├── __init__.py
│       │   └── descriptive.py
│       └── uncertainty/
│           ├── __init__.py
│           └── sampling.py
│
├── tests/
│   ├── test_baseline.py
│   ├── test_sampling.py
│   ├── test_engine.py
│   ├── test_budget.py
│   ├── test_data.py
│   ├── test_events.py
│   ├── test_schedule.py
│   └── test_sensitivity.py
├── outputs/
│   ├── baseline_estimates/
│   ├── exploratory_analysis/
│   ├── simulations/
│   ├── verification/
│   ├── figures/
│   └── tables/
├── .gitattributes
├── .gitignore
├── .python-version
├── LICENSE
├── README.md
├── pyproject.toml
└── uv.lock
```

This is the planned structure, not a requirement to create every file immediately. Existing useful documentation and working modules may remain in place.

## 3. Root Files and Environment

Retain the existing project metadata, lockfile, license, Git settings and README. Configure the project as an installable package using its existing build backend; if none exists, configure one before relying on editable installation. Use `uv sync` and verify `uv run python -c "import capital_budget_mc"` succeeds. Do not add `src` to import statements or manually modify `sys.path`.

## 4. Continuous Integration

Initially run pytest in a clean uv environment. Add linting or type checking only when useful. Tests must not require private historical data.

## 5. Configuration

| File | Responsibility |
|---|---|
| `config/simulation.yaml` | Authorized budget, iteration count and random seed |
| `data/inputs/baseline_estimate.csv` | Item ID, description, category, quantity, unit and unit price |
| `data/inputs/uncertainty_assumptions.csv` | Item ID, low/mode/high unit prices, rationale and evidence source |
| `data/inputs/risk_events.csv` | Event ID, occurrence probability, conditional cost and rationale |
| `data/inputs/schedule_assumptions.csv` | Permit timing, float, escalation and applicable delay costs |

Use a single YAML configuration and tabular inputs instead of a generalized configuration framework. Unused assumptions remain unimplemented; missing parameters must not silently become zero. Preserve existing configuration files until their contents are reconciled with the revised inputs.

## 6. Data Architecture

Retain raw, interim, processed, reference and input directories. Manually acquire a small number of comparable public bid tabulations before attempting automated acquisition. Preserve original records, document sources and normalize only where justified. Keep large or private raw and derived datasets outside Git; track synthetic inputs and metadata. Historical variation is not automatically a probability distribution for the hypothetical project.

## 7. Technical Documentation

Retain the existing project overview, architecture, methodology, verification, case study, publications and project management directories. Write methodology notes alongside each implemented capability, recording equations, units, assumptions, a worked example and limitations. Existing documents need not be rewritten merely to match the reduced implementation scope.

## 8. Spyder Development Workflow

Use Spyder as the primary IDE. Open the repository as a Spyder project and select the uv environment interpreter (`.venv/bin/python` on Linux or `.venv/Scripts/python.exe` on Windows). Install a compatible `spyder-kernels` version in that environment if required by the installed Spyder release; do not install the entire Spyder application into the research environment solely for this purpose.

Use `# %%` cells in the numbered scripts for imports, inputs, calculations, verification and visualization. Run cells interactively and inspect arrays and DataFrames in Variable Explorer. Restart the kernel and run the complete script before accepting results. Use repository-relative paths resolved from the script location, rather than relying on the current working directory.

The scripts coordinate research and call reusable package functions. Experiment in scripts, then place established reusable functions in their designated modules. No Jupyter notebook workflow is required. Existing notebooks may be retained as reference material.

## 9. Execution Scripts

| Script | Purpose |
|---|---|
| 01 | Reconcile the deterministic estimate |
| 02 | Explore triangular sampling for one cost item |
| 03 | Simulate the complete baseline estimate |
| 04 | Calculate budget probabilities, percentiles and plots |
| 05 | Examine historical bid prices and review assumptions |
| 06 | Evaluate discrete construction risks |
| 07 | Evaluate permitting delay and escalation |
| 08 | Compare funding, risk and sensitivity scenarios |

Scripts may call several modules. Package modules must not import execution scripts.

## 10. Python Package Architecture

| Module | Responsibility | Initial implementation |
|---|---|---|
| `core/configuration.py` | Load simulation settings | Read YAML into a dictionary and validate required values |
| `data/ingestion.py` | Read input tables | Load CSV with pandas |
| `data/cleaning.py` | Prepare historical observations | Check units, missing values and comparable records |
| `estimation/baseline.py` | Deterministic estimate | Calculate quantity × unit price and subtotals |
| `statistics/descriptive.py` | Summarize historical observations | Count, mean, median, standard deviation and quantiles |
| `uncertainty/sampling.py` | Generate uncertain inputs | Sample triangular unit prices with NumPy |
| `risk/events.py` | Discrete risk costs | Sample event occurrence and conditional cost |
| `schedule/delays.py` | Calculate effective delay | Apply available float to permit delay |
| `schedule/escalation.py` | Calculate delay-driven cost | Compound escalation over effective delay |
| `simulation/engine.py` | Combine cost components | Produce one total cost per iteration |
| `analysis/budget.py` | Interpret simulated costs | Probabilities, percentiles, contingency and overrun exposure |
| `analysis/sensitivity.py` | Compare assumptions | Change one assumption or scenario at a time |
| `reporting/visualization.py` | Present results | Histogram and empirical cumulative probability curve |

Use functions, NumPy arrays, pandas DataFrames and dictionaries. Do not introduce custom classes, custom exceptions, distribution registries or abstract interfaces without a demonstrated need. Standard library exceptions are sufficient initially.

### Data contracts

- Estimate: DataFrame with one row per cost item and a unique item ID.
- Uncertainty: DataFrame keyed by cost item ID; explicitly identify fixed versus uncertain items.
- Samples: one-dimensional NumPy arrays of equal length, with each index representing the same simulation iteration.
- Simulation results: DataFrame with one row per iteration, component costs and total cost.
- Budget analysis: dictionary or summary DataFrame derived from total-cost results and the fixed funding threshold.
- Randomness: create one seeded NumPy Generator per run and pass it to sampling functions.

## 11. Testing Architecture

Use simple pytest functions in a flat tests directory. Tests cover arithmetic, valid input bounds, deterministic cases, seeded reproducibility, known probability examples and convergence checks. Add tests as each module is implemented. Use small synthetic datasets and ordinary assertions; introduce fixtures only when repeated setup warrants them.

## 12. Analytical Outputs

Save reconciled estimates, descriptive statistics, simulation summaries, verification results and figures in the designated output directories. Record seed, iteration count, input version and assumptions. Large simulation outputs remain outside Git. Selected final exhibits may be tracked.

## 13. Analytical Dependency Structure

```mermaid
flowchart TD
    INPUT[Estimate and assumptions] --> EST[Deterministic estimation]
    INPUT --> UNC[Uncertainty sampling]
    EST --> SIM[Simulation]
    UNC --> SIM
    HIST[Historical data - later] --> STATS[Descriptive statistics]
    STATS --> UNC
    RISK[Discrete risks - later] --> SIM
    SCH[Schedule effects - later] --> SIM
    SIM --> ANA[Budget analysis]
    ANA --> REP[Reporting]
```

Historical statistics inform documented assumptions; they need not be imported directly by the simulation engine. Risk and schedule modules are optional extensions until implemented. Reporting does not calculate independent budget metrics.

## 14. Progressive Implementation and Acceptance Criteria

| Stage | Modules or capability | Completion criterion |
|---|---|---|
| 1 | Ingestion and baseline | Ten items reconcile to $10,734,000; construction subtotal $8,984,000 |
| 2 | Sampling | One uncertain item produces reproducible samples within specified bounds; compare sample mean with triangular analytical mean |
| 3 | Simulation | Extend to all ten items; fixed inputs reproduce baseline; explicitly document independent sampling |
| 4 | Budget and visualization | Compare against $12,344,100; report P50/P80/P90, probability and contingency; verify convergence |
| 5 | Historical data and statistics | Examine a small comparable bid dataset; revise assumptions only where supported |
| 6 | Discrete risk | Add one HDD risk event; verify zero and certain occurrence cases |
| 7 | Schedule | Add ICW permitting delay, float and escalation; verify no-delay and known-delay cases |
| 8 | Sensitivity and case study | Compare scenarios, document limitations and publish reproducible findings |

Stages 1–4 constitute the first complete illustrative model. Use explicitly hypothetical triangular ranges, fixed quantities and fixed soft costs. Start with one uncertain item, then add selected uncertain construction unit prices. Independence is a disclosed simplifying assumption, not an empirical finding. Do not add owner contingency to simulated costs.

Stages 5–8 extend the same architecture. Do not implement a full scheduling engine, correlated sampling framework, automated web scraping, distribution fitting framework, dashboard or Excel integration as prerequisites. Add these only after the core model is understood and verified. A real-world application requires stronger evidence and validation than the illustrative model.

### Independent development rule

Before writing each function, define its purpose, inputs, outputs, governing equation and a small hand-calculated verification example. Implement it independently using library documentation and textbooks. A stage is complete when the developer can explain and reproduce the calculations, not merely when the script executes.

## 15. Scope Boundaries

The project retains the hypothetical 15,000 LF, 16-inch municipal transmission main, including the 800 LF ICW HDD crossing. The baseline is $10,734,000, owner contingency is $1,610,100, and the funding threshold is $12,344,100. These are illustrative, uncalibrated assumptions.

The first release addresses ordinary cost uncertainty. Historical calibration, discrete risk, schedule effects and sensitivity are subsequent increments, not prerequisites. Avoid double counting risk, escalation and contingency. Do not claim that model probabilities are real-world guarantees.

Asset deterioration, lifecycle investment appraisal, asset portfolio optimization and multi-year CIP optimization remain outside this project. Streamlit and Excel implementations are optional downstream applications of the verified analytical model.

## 16. Transition Notes

This document supersedes the proposed architecture, not the existing repository contents. No files should be deleted solely because they are absent from the reduced tree. Verify the actual location of `baseline_estimate.csv` before moving it: prior documents reference both `config/` and `data/inputs/`. The intended canonical location is `data/inputs/`; retain one authoritative copy and update references if a move is necessary. Update the scope, workflow and milestone documents to reflect the new stage gates before treating them as current requirements.
