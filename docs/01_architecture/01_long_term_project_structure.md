# Project Structure

## 1. Architectural Overview

The Capital Budget Monte Carlo Analysis project is organized as a modular engineering analytics and computational research framework for evaluating infrastructure project cost uncertainty, capital budget sufficiency, and contingency requirements.

The architecture separates the analytical framework into distinct functional components:

- Data acquisition and preparation
- Deterministic cost estimating
- Statistical analysis
- Probabilistic uncertainty modeling
- Construction and permitting risk modeling
- Schedule-driven cost analysis
- Monte Carlo simulation
- Capital budget analysis
- Visualization and reporting
- Computational verification and analytical validation

Each component maintains clearly defined responsibilities and interfaces, allowing individual analytical capabilities to be developed, tested, and extended independently.

The project follows the Python `src` layout and utilizes Python 3.12, uv for dependency management, and pytest for automated testing.

## 2. Repository Structure

```text
capital-budget-monte-carlo/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── config/
│   ├── uncertainty_assumptions.yaml
│   ├── schedule_assumptions.yaml
│   ├── risk_events.yaml
│   ├── simulation.yaml
│   └── scenarios.yaml
│
├── data/
│   ├── raw/
│   │   ├── bid_tabulations/
│   │   ├── cost_indices/
│   │   ├── permitting/
│   │   └── construction_records/
│   ├── interim/
│   ├── processed/
│   ├── reference/
│   ├── inputs/
│   │   └── baseline_estimate.csv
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
│   │
│   ├── 01_architecture/
│   │   ├── 00_project_structure.md
│   │   ├── 01_data_management.md
│   │   ├── 02_notebook_management.md
│   │   ├── 03_code_management.md
│   │   └── 04_configuration_management.md
│   │
│   ├── 02_data_management/
│   │   ├── 00_data_requirements.md
│   │   ├── 01_data_acquisition.md
│   │   ├── 02_data_workflow.md
│   │   ├── 03_data_quality.md
│   │   └── 04_data_normalization.md
│   │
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
│   │
│   ├── 04_verification_validation/
│   │   ├── 00_verification_plan.md
│   │   ├── 01_benchmark_calculations.md
│   │   ├── 02_statistical_validation.md
│   │   └── 03_simulation_convergence.md
│   │
│   ├── 05_case_study/
│   │   └── 00_case_study.md
│   │
│   ├── 06_publications/
│   │   └── 00_engineering_judgment_article.md
│   │
│   └── 07_project_management/
│       ├── 00_development_roadmap.md
│       ├── 01_deliverables.md
│       └── checklists/
│           └── 00_project_milestones_checklist.md
│
├── notebooks/
│   ├── 01_data_acquisition/
│   │   └── 01_data_ingestion.ipynb
│   ├── 02_data_preparation/
│   │   └── 01_data_cleaning.ipynb
│   ├── 03_exploratory_analysis/
│   │   └── 01_historical_cost_analysis.ipynb
│   ├── 04_deterministic_estimate/
│   │   └── 01_baseline_estimate.ipynb
│   ├── 05_uncertainty_modeling/
│   │   └── 01_distribution_analysis.ipynb
│   ├── 06_risk_modeling/
│   │   ├── 01_construction_risk.ipynb
│   │   └── 02_permitting_risk.ipynb
│   ├── 07_simulation/
│   │   ├── 01_baseline_simulation.ipynb
│   │   └── 02_scenario_simulation.ipynb
│   └── 08_results_analysis/
│       ├── 01_budget_sufficiency.ipynb
│       ├── 02_contingency_analysis.ipynb
│       └── 03_sensitivity_analysis.ipynb
│
├── scripts/
│   ├── prepare_data.py
│   ├── run_baseline_estimate.py
│   ├── run_simulation.py
│   └── generate_results.py
│
├── src/
│   └── capital_budget_mc/
│       ├── __init__.py
│       │
│       ├── core/
│       │   ├── __init__.py
│       │   ├── configuration.py
│       │   ├── exceptions.py
│       │   └── types.py
│       │
│       ├── data/
│       │   ├── __init__.py
│       │   ├── ingestion.py
│       │   ├── validation.py
│       │   ├── cleaning.py
│       │   ├── normalization.py
│       │   └── provenance.py
│       │
│       ├── estimation/
│       │   ├── __init__.py
│       │   ├── models.py
│       │   ├── construction.py
│       │   ├── soft_costs.py
│       │   └── baseline.py
│       │
│       ├── statistics/
│       │   ├── __init__.py
│       │   ├── descriptive.py
│       │   ├── distributions.py
│       │   ├── fitting.py
│       │   └── diagnostics.py
│       │
│       ├── uncertainty/
│       │   ├── __init__.py
│       │   ├── models.py
│       │   ├── calibration.py
│       │   ├── sampling.py
│       │   └── correlation.py
│       │
│       ├── risk/
│       │   ├── __init__.py
│       │   ├── models.py
│       │   ├── events.py
│       │   ├── construction.py
│       │   ├── permitting.py
│       │   └── mitigation.py
│       │
│       ├── schedule/
│       │   ├── __init__.py
│       │   ├── models.py
│       │   ├── milestones.py
│       │   ├── delays.py
│       │   ├── escalation.py
│       │   └── time_dependent_costs.py
│       │
│       ├── simulation/
│       │   ├── __init__.py
│       │   ├── engine.py
│       │   ├── scenarios.py
│       │   ├── convergence.py
│       │   └── results.py
│       │
│       ├── analysis/
│       │   ├── __init__.py
│       │   ├── budget.py
│       │   ├── percentiles.py
│       │   ├── contingency.py
│       │   ├── exceedance.py
│       │   └── sensitivity.py
│       │
│       └── reporting/
│           ├── __init__.py
│           ├── visualization.py
│           ├── tables.py
│           └── export.py
│
├── tests/
│   ├── conftest.py
│   ├── fixtures/
│   │   ├── estimates/
│   │   ├── datasets/
│   │   └── configurations/
│   ├── unit/
│   │   ├── test_core/
│   │   ├── test_data/
│   │   ├── test_estimation/
│   │   ├── test_statistics/
│   │   ├── test_uncertainty/
│   │   ├── test_risk/
│   │   ├── test_schedule/
│   │   ├── test_simulation/
│   │   ├── test_analysis/
│   │   └── test_reporting/
│   ├── integration/
│   ├── regression/
│   └── verification/
│
├── outputs/
│   ├── exploratory_analysis/
│   ├── baseline_estimates/
│   ├── calibration/
│   ├── simulations/
│   ├── verification/
│   ├── figures/
│   ├── tables/
│   └── reports/
│
├── .gitattributes
├── .gitignore
├── .python-version
├── LICENSE
├── README.md
├── pyproject.toml
└── uv.lock
```

## 3. Root-Level Files

| File | Description |
|---|---|
| `README.md` | Project introduction, research objectives, installation procedures, usage instructions, and development status. |
| `pyproject.toml` | Project metadata, Python requirements, dependencies, package configuration, and development tool settings. |
| `uv.lock` | Locked dependency versions supporting reproducible development environments. |
| `.python-version` | Python interpreter version used by uv. |
| `.gitignore` | Version control exclusions for environments, caches, locally stored datasets, and generated artifacts. |
| `.gitattributes` | Repository file handling and line-ending conventions. |
| `LICENSE` | Licensing terms applicable to the project source code. |

## 4. Continuous Integration

### 4.1 `.github/`

Contains GitHub repository automation and continuous integration workflows.

The continuous integration workflow supports dependency installation, automated testing, linting, static type checking, and computational verification.

Continuous integration shall utilize controlled test datasets rather than depend on locally stored historical research data.

## 5. Model Configuration

### 5.1 `config/`

Contains project-specific analytical assumptions and simulation execution parameters.

Configuration files allow the computational framework to evaluate alternative engineering and financial scenarios without modifying the underlying Python implementation.

| File | Description |
|---|---|
| `uncertainty_assumptions.yaml` | Uncertain cost variables, probability distributions, parameters, and dependence assumptions. |
| `schedule_assumptions.yaml` | Permitting durations, milestone assumptions, available float, escalation rates, and time-dependent costs. |
| `risk_events.yaml` | Discrete construction and permitting risk events, occurrence probabilities, and conditional consequences. |
| `simulation.yaml` | Iteration count, random seed, authorized capital budget, and execution settings. |
| `scenarios.yaml` | Alternative construction, market, permitting, mitigation, and funding scenarios. |

Configuration files shall distinguish observed evidence from assumptions derived through engineering judgment.

## 6. Data Architecture

### 6.1 `data/`

Contains historical research records, prepared analytical datasets, deterministic model inputs, reference information, and source documentation.

Historical observations shall remain separate from project-specific assumptions and generated simulation results.

### 6.2 `data/raw/`

Contains original, unmodified source records.

| Directory | Description |
|---|---|
| `bid_tabulations/` | Historical construction bids, engineer's estimates, awarded unit prices, and bid quantities. |
| `cost_indices/` | Construction cost indices, material price indices, and escalation-related economic data. |
| `permitting/` | Permit application records, agency review durations, authorization dates, and associated documentation. |
| `construction_records/` | Change orders, actual construction costs, differing site conditions, HDD complications, and other project delivery records. |

Raw data shall not be manually modified. All transformations shall be performed through documented and reproducible procedures.

### 6.3 `data/interim/`

Contains intermediate datasets generated during extraction, parsing, cleaning, and normalization.

Intermediate datasets may contain incomplete or partially validated records and shall not automatically be considered suitable for statistical analysis.

### 6.4 `data/processed/`

Contains validated and normalized datasets suitable for exploratory analysis, statistical evaluation, and uncertainty model calibration.

Processed datasets shall retain traceability to their original sources and associated transformation procedures.

### 6.5 `data/reference/`

Contains controlled reference datasets supporting consistent data preparation and analysis.

Potential reference datasets include standardized construction cost categories, unit mappings, material classifications, and geographic classifications.

### 6.6 `data/inputs/`

Contains deterministic project-specific model inputs.

The `baseline_estimate.csv` file defines the hypothetical infrastructure project's construction quantities, unit prices, allowances, and project-level soft costs.

Owner-held contingency shall remain separate from the baseline cost estimate. The authorized capital budget represents a funding threshold rather than a simulated project cost.

### 6.7 Data Documentation

| File | Description |
|---|---|
| `source_register.csv` | Source locations, acquisition dates, descriptions, evidence classifications, and known limitations. |
| `data_dictionary.csv` | Dataset field definitions, data types, units, and validation requirements. |
| `README.md` | Data storage policies, directory organization, acquisition procedures, and dataset reproduction instructions. |

## 7. Technical Documentation

### 7.1 `docs/00_project_overview/`

Establishes the engineering context, project objectives, analytical scope, hypothetical infrastructure scenario, and assumptions.

These documents define the problem being investigated and establish the boundaries of the research.

### 7.2 `docs/01_architecture/`

Defines the software architecture, repository organization, development standards, configuration management, and relationships between analytical components.

Architecture documentation governs how the analytical framework is implemented and maintained.

### 7.3 `docs/02_data_management/`

Documents data requirements, acquisition procedures, preparation workflows, quality assessment, and normalization methods.

Particular attention shall be given to historical cost comparability, geographic differences, construction methods, project characteristics, price reference dates, and evidence limitations.

### 7.4 `docs/03_analytical_methodology/`

Contains the mathematical, statistical, and engineering methodology supporting the computational framework.

| Document | Description |
|---|---|
| `00_deterministic_estimate.md` | Construction cost formulation, quantity extensions, project-level costs, and estimate reconciliation. |
| `01_statistical_analysis.md` | Descriptive statistics, historical cost variability, exploratory analysis, and statistical interpretation. |
| `02_probability_distributions.md` | Probability distribution properties, parameter definitions, applicability, and selection criteria. |
| `03_uncertainty_modeling.md` | Translation of historical evidence and engineering judgment into probabilistic model inputs. |
| `04_construction_risk.md` | Discrete construction risk events, occurrence probabilities, and financial consequences. |
| `05_schedule_risk.md` | Simplified milestone delays, permitting uncertainty, escalation, and schedule-driven costs. |
| `06_monte_carlo_simulation.md` | Simulation formulation, random sampling, iteration requirements, scenario execution, and reproducibility. |
| `07_capital_budget_analysis.md` | Budget sufficiency, cost percentiles, contingency requirements, and overrun exposure. |
| `08_sensitivity_analysis.md` | Evaluation of influential uncertain inputs, risk mechanisms, and model assumptions. |

Methodology documents should include mathematical formulations, variable definitions, units, worked examples, computational procedures, engineering interpretation, and limitations.

### 7.5 `docs/04_verification_validation/`

Establishes the procedures for evaluating computational correctness and analytical credibility.

Verification addresses whether the computational implementation correctly represents the specified mathematical model.

Validation addresses whether the mathematical model, supporting evidence, and engineering assumptions are appropriate for the intended application.

The documentation shall address independent benchmark calculations, statistical diagnostics, simulation convergence, reproducibility, and known limitations.

### 7.6 `docs/05_case_study/`

Contains the formal technical case study evaluating the hypothetical municipal water transmission main.

The case study documents the engineering scenario, research evidence, deterministic estimate, uncertainty assumptions, simulation methodology, findings, limitations, and capital funding implications.

### 7.7 `docs/06_publications/`

Contains derivative technical publications and professional articles developed from the completed research.

The initial publication is the Engineering Judgment article titled *What Is the Probability Our Capital Budget Will Be Enough?*

Publication findings shall remain consistent with the completed and verified technical case study.

### 7.8 `docs/07_project_management/`

Contains the development roadmap, deliverable definitions, project milestones, and completion checklists.

Project management documentation establishes development priorities, dependencies, and measurable completion criteria.

## 8. Notebook Architecture

### 8.1 `notebooks/`

Contains exploratory research, statistical investigations, engineering calculations, computational experiments, and analytical demonstrations.

Notebooks are grouped by analytical phase to accommodate additional investigations without creating an excessively large flat directory.

| Directory | Description |
|---|---|
| `01_data_acquisition/` | Source record inspection, data ingestion experiments, and initial dataset profiling. |
| `02_data_preparation/` | Cleaning, normalization, transformation, and data-quality investigations. |
| `03_exploratory_analysis/` | Historical construction cost analysis, statistical summaries, trends, relationships, and outlier evaluation. |
| `04_deterministic_estimate/` | Baseline estimate development, reconciliation, and engineering verification. |
| `05_uncertainty_modeling/` | Distribution selection, parameter estimation, uncertainty calibration, and correlation analysis. |
| `06_risk_modeling/` | Construction risk, HDD complications, permitting uncertainty, and mitigation investigations. |
| `07_simulation/` | Monte Carlo execution, scenario evaluation, convergence, and reproducibility experiments. |
| `08_results_analysis/` | Budget sufficiency, contingency requirements, cost drivers, and sensitivity analysis. |

Individual notebooks shall be numbered sequentially within their respective analytical directories.

Reusable computational functionality shall be implemented in the source package and imported into notebooks. Notebooks shall not become the sole implementation of established analytical methods.

## 9. Execution Scripts

### 9.1 `scripts/`

Contains lightweight execution scripts supporting repeatable analytical workflows outside the notebook environment.

| Script | Description |
|---|---|
| `prepare_data.py` | Executes established data ingestion, cleaning, normalization, and validation procedures. |
| `run_baseline_estimate.py` | Loads deterministic model inputs and generates the baseline project estimate. |
| `run_simulation.py` | Loads model configuration and executes selected Monte Carlo scenarios. |
| `generate_results.py` | Processes simulation results and generates analytical tables, figures, and report-ready exhibits. |

Execution scripts shall coordinate functionality provided by the source package rather than implement independent computational logic.

## 10. Python Package Architecture

### 10.1 `src/capital_budget_mc/`

The `capital_budget_mc` package is the primary importable Python package containing the reusable computational framework.

The package is divided into functional subpackages representing distinct analytical responsibilities.

Domain-specific data models are maintained within their respective subpackages rather than consolidated into a single project-wide models module.

### 10.2 `core/`

Provides shared infrastructure required by multiple analytical components.

| Module | Description |
|---|---|
| `configuration.py` | Configuration loading, parsing, and shared configuration interfaces. |
| `exceptions.py` | Shared project-specific exception definitions. |
| `types.py` | Common type aliases and shared interface definitions. |

The core subpackage shall remain independent of higher-level analytical components.

Domain-specific assumptions and computational methods shall not be placed in the core subpackage.

### 10.3 `data/`

Provides reusable data ingestion, preparation, validation, and provenance functionality.

| Module | Description |
|---|---|
| `ingestion.py` | Imports historical construction cost records and other supported data sources. |
| `validation.py` | Validates dataset schemas, required fields, units, numerical ranges, and missing values. |
| `cleaning.py` | Resolves formatting inconsistencies, incomplete records, and documented data-quality issues. |
| `normalization.py` | Standardizes units, cost classifications, price reference dates, and comparable project attributes. |
| `provenance.py` | Maintains source metadata and traceability between original and transformed datasets. |

The data subpackage shall operate independently of the simulation and reporting components.

### 10.4 `estimation/`

Provides deterministic construction and total project cost estimating functionality.

| Module | Description |
|---|---|
| `models.py` | Defines estimate items, quantities, unit costs, cost categories, and structured estimate results. |
| `construction.py` | Calculates direct construction costs, quantity extensions, and construction allowances. |
| `soft_costs.py` | Calculates engineering, permitting, construction inspection, and other project-level costs. |
| `baseline.py` | Assembles and reconciles the complete deterministic project estimate. |

The estimation subpackage shall be independently executable and shall not require probabilistic simulation.

### 10.5 `statistics/`

Provides mathematical and statistical functionality supporting the evaluation of historical research data.

| Module | Description |
|---|---|
| `descriptive.py` | Calculates measures of central tendency, variability, quantiles, and other descriptive statistics. |
| `distributions.py` | Provides supported probability distribution definitions, parameter validation, and distribution properties. |
| `fitting.py` | Estimates probability distribution parameters from appropriate historical observations. |
| `diagnostics.py` | Evaluates distribution fit, statistical assumptions, sample characteristics, and model diagnostics. |

The statistics subpackage shall provide general-purpose statistical methods without embedding project-specific engineering assumptions.

### 10.6 `uncertainty/`

Provides functionality for representing and sampling uncertain project inputs.

| Module | Description |
|---|---|
| `models.py` | Defines uncertain variables, distribution parameters, and associated model metadata. |
| `calibration.py` | Translates historical evidence and engineering judgment into project-specific uncertainty parameters. |
| `sampling.py` | Generates reproducible random samples from configured uncertainty models. |
| `correlation.py` | Represents dependence between uncertain variables and implements correlated sampling where justified. |

The uncertainty subpackage differs from the statistics subpackage in its application of statistical methods to project-specific engineering inputs.

Historical variability shall not automatically be treated as equivalent to future project cost uncertainty.

### 10.7 `risk/`

Provides functionality for modeling discrete project delivery events and associated consequences.

| Module | Description |
|---|---|
| `models.py` | Defines risk events, occurrence probabilities, conditional consequences, and mitigation assumptions. |
| `events.py` | Implements general discrete risk-event evaluation and occurrence sampling. |
| `construction.py` | Models utility conflicts, adverse subsurface conditions, HDD complications, and other construction risks. |
| `permitting.py` | Models permitting-related events, additional agency requirements, redesign, and direct incremental costs. |
| `mitigation.py` | Represents risk mitigation measures, implementation costs, and changes in modeled risk exposure. |

Discrete risk events shall remain distinguishable from ordinary quantity and unit-price uncertainty.

Risk consequences shall be coordinated with the schedule component to prevent duplicate accounting of delay-related costs.

### 10.8 `schedule/`

Provides simplified project schedule modeling and evaluation of schedule-driven financial consequences.

| Module | Description |
|---|---|
| `models.py` | Defines project milestones, durations, dependencies, float, and schedule assumptions. |
| `milestones.py` | Represents the sequence of relevant design, permitting, procurement, and construction milestones. |
| `delays.py` | Evaluates schedule changes, available float, and delays affecting relevant project milestones. |
| `escalation.py` | Calculates cost escalation associated with changes in procurement and construction timing. |
| `time_dependent_costs.py` | Calculates incremental engineering, owner, inspection, and construction costs associated with schedule changes. |

The schedule component is intended to evaluate financial consequences of simplified project timing uncertainty. It is not intended to replace a comprehensive construction scheduling application.

### 10.9 `simulation/`

Provides orchestration of the Monte Carlo computational framework.

| Module | Description |
|---|---|
| `engine.py` | Coordinates sampled inputs, deterministic cost calculations, discrete risk events, schedule effects, and total project cost calculations. |
| `scenarios.py` | Coordinates alternative model configurations and simulation scenarios. |
| `convergence.py` | Evaluates numerical stability across simulation sizes and random seeds. |
| `results.py` | Defines structured simulation outputs, component-level cost results, and execution metadata. |

The simulation engine shall coordinate established analytical components rather than duplicate estimating, statistical, risk, or schedule calculations.

Each simulation run shall retain sufficient metadata to support reproduction of the results.

### 10.10 `analysis/`

Provides decision-support functionality for interpreting probabilistic project cost results.

| Module | Description |
|---|---|
| `budget.py` | Evaluates the probability that total project costs remain within the authorized capital budget. |
| `percentiles.py` | Calculates project cost percentiles, including P50, P80, P90, and other specified confidence levels. |
| `contingency.py` | Calculates contingency requirements and additional funding requirements at selected confidence levels. |
| `exceedance.py` | Calculates budget exceedance probabilities, overrun severity, and expected budget overrun exposure. |
| `sensitivity.py` | Evaluates influential uncertain variables, model assumptions, and scenario-dependent cost drivers. |

The analysis subpackage shall consume simulation results without modifying the underlying simulation model.

### 10.11 `reporting/`

Provides reusable analytical presentation and export functionality.

| Module | Description |
|---|---|
| `visualization.py` | Generates histograms, cumulative probability curves, sensitivity charts, convergence plots, and scenario comparisons. |
| `tables.py` | Produces structured estimate summaries, statistical summaries, and capital budget decision-support tables. |
| `export.py` | Exports analytical results and exhibits to supported file formats. |

Reporting functionality shall present established analytical results rather than independently calculate decision-support metrics.

## 11. Testing Architecture

### 11.1 `tests/`

Contains automated software tests, controlled test datasets, independent engineering benchmarks, and model regression tests.

Testing is organized according to the type of verification being performed.

### 11.2 `tests/unit/`

Contains unit tests organized to mirror the functional subpackages within `src/capital_budget_mc/`.

Individual tests should evaluate expected behavior, invalid inputs, boundary conditions, numerical accuracy, and reproducibility.

### 11.3 `tests/integration/`

Contains tests evaluating interactions between multiple analytical components.

Integration tests should address complete workflows such as:

- Historical data ingestion through normalized dataset generation.
- Deterministic estimate loading and calculation.
- Uncertainty sampling through total project cost calculation.
- Construction and permitting risk events through schedule-driven cost evaluation.
- Monte Carlo execution through capital budget analysis.

### 11.4 `tests/regression/`

Contains tests identifying unintended changes in previously established model behavior.

Regression tests should utilize controlled configurations, fixed random seeds, and documented numerical tolerances.

### 11.5 `tests/verification/`

Contains computational verification tests based on independently established mathematical and engineering benchmark problems.

Verification problems may include analytical probability calculations, deterministic limiting cases, independently calculated escalation costs, and spreadsheet-based estimate reconciliation.

### 11.6 `tests/fixtures/`

Contains small, controlled datasets and model configurations used during automated testing.

| Directory | Description |
|---|---|
| `estimates/` | Controlled construction and total project cost estimates. |
| `datasets/` | Synthetic historical cost records and data-quality test cases. |
| `configurations/` | Controlled uncertainty, risk, schedule, and simulation configurations. |

Test fixtures shall remain independent of externally acquired research datasets.

### 11.7 `tests/conftest.py`

Defines shared pytest fixtures and test configuration applicable across multiple testing components.

## 12. Analytical Outputs

### 12.1 `outputs/`

Contains generated analytical results organized according to their purpose within the research workflow.

| Directory | Description |
|---|---|
| `exploratory_analysis/` | Historical cost summaries, descriptive statistics, and data-quality exhibits. |
| `baseline_estimates/` | Deterministic construction estimates and reconciliation results. |
| `calibration/` | Distribution fitting results, calibrated uncertainty parameters, and statistical diagnostics. |
| `simulations/` | Scenario-specific simulation datasets, execution metadata, and component-level cost results. |
| `verification/` | Independent benchmark comparisons, convergence results, and computational verification exhibits. |
| `figures/` | Final analytical visualizations suitable for technical reporting and publication. |
| `tables/` | Final statistical summaries, budget risk metrics, and scenario comparison tables. |
| `reports/` | Generated technical reports and supporting analytical deliverables. |

Generated results shall remain traceable to the applicable model configuration, input datasets, random seed, and source code version.

Large generated datasets should remain outside version control. Selected final exhibits may be retained when necessary for technical documentation and reproducibility.

## 13. Architectural Dependency Structure

The computational framework shall maintain a controlled dependency structure.

```mermaid
flowchart TD
    DATA[Data Preparation]
    STATS[Statistical Analysis]
    CONFIG[Model Configuration]
    INPUTS[Project Inputs]
    EST[Deterministic Estimation]
    UNC[Uncertainty Modeling]
    RISK[Risk Modeling]
    SCH[Schedule Modeling]
    SIM[Monte Carlo Simulation]
    ANA[Capital Budget Analysis]
    REP[Reporting]

    DATA --> STATS
    STATS --> UNC
    CONFIG --> UNC
    CONFIG --> RISK
    CONFIG --> SCH
    CONFIG --> SIM
    INPUTS --> EST
    EST --> SIM
    UNC --> SIM
    UNC --> RISK
    UNC --> SCH
    RISK --> SIM
    RISK --> SCH
    SCH --> SIM
    SIM --> ANA
    ANA --> REP
```

The dependency structure represents analytical information flow and does not necessarily represent direct Python imports.

The simulation component coordinates the execution of the analytical framework. Individual computational components shall not depend on the simulation engine.

The reporting component represents the final downstream consumer of analytical results.

Circular dependencies between analytical components shall be avoided.

## 14. Development and Expansion Principles

The repository structure represents the intended architecture of the completed research framework.

Modules shall be implemented progressively as required by the development roadmap.

The following principles govern expansion of the source package:

- Introduce subpackages when a distinct analytical responsibility exists.
- Maintain domain-specific models within the subpackage responsible for their behavior.
- Avoid combining unrelated computational methods into general-purpose modules.
- Avoid creating empty abstractions solely to satisfy the proposed architecture.
- Maintain separation between statistical methodology and engineering application.
- Maintain separation between deterministic estimating and probabilistic simulation.
- Maintain separation between simulation execution and analytical interpretation.
- Mirror source package responsibilities within the automated testing structure.
- Preserve independent execution and testing of individual analytical components.

The architecture shall support future infrastructure project scenarios without requiring duplication of the underlying computational framework.

## 15. Scope Boundaries

The Capital Budget Monte Carlo Analysis project is specifically concerned with probabilistic project cost estimation, capital budget sufficiency, and financial exposure associated with infrastructure project delivery.

The framework does not include infrastructure asset deterioration, remaining useful life modeling, lifecycle investment appraisal, asset portfolio optimization, or multi-year capital improvement program optimization.

These capabilities belong to the separate Infrastructure Lifecycle & Capital Planning project.

Future integration may allow probabilistic project cost results to serve as inputs to broader infrastructure lifecycle and capital investment decisions. Such integration shall not create a mandatory dependency between the two projects.
