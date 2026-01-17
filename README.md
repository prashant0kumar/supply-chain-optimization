# Supply Chain Optimization

A Python project for optimizing supply chain logistics using linear programming.

## Overview

This project implements a supply chain optimization model that minimizes shipping costs while meeting warehouse supply constraints and customer demand requirements.

## Features

- Load and process supply chain logistics data
- Compute cost matrices based on fuel consumption, traffic congestion, and delay probability
- Optimize supply chain distribution using PuLP linear programming solver
- Generate optimization results and reports

## Project Structure

```
.
├── src/
│   ├── main.py                     # Main execution script
│   ├── data_loader.py              # Data loading utilities
│   ├── cost_model.py               # Cost matrix computation
│   └── optimization_model.py       # Linear programming optimization
├── data/
│   └── dynamic_supply_chain_logistics_dataset.csv
├── results/                        # Output results directory
├── requirement.txt                 # Project dependencies
├── README.md                       # This file
└── .gitignore                      # Git ignore rules
```

## Installation

1. Create a virtual environment:
```bash
python -m venv .venv
```

2. Activate the virtual environment:
   - On Windows: `.venv\Scripts\activate`
   - On macOS/Linux: `source .venv/bin/activate`

3. Install dependencies:
```bash
pip install -r requirement.txt
```

## Usage

Run the optimization model:
```bash
cd src
python main.py
```

Results will be saved to `results/output.txt`

## Dependencies

- pandas: Data manipulation and analysis
- numpy: Numerical computations
- pulp: Linear programming solver

## License

MIT License