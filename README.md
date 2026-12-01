# HomeSense — Smart Home Energy Monitor

**A Python program that monitors energy use in a smart home, flags readings that need attention, and works out what they cost.**

[![Live demo](https://img.shields.io/badge/▶_Live_demo-Explore_it-2ea44f?style=for-the-badge)](https://hafezkhan.github.io/homesense-energy/)

[![Tests](https://github.com/hafezkhan/homesense-energy/actions/workflows/tests.yml/badge.svg)](https://github.com/hafezkhan/homesense-energy/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![pytest](https://img.shields.io/badge/tested_with-pytest-0A9EDC?logo=pytest&logoColor=white)

[![HomeSense preview](og-image.png)](https://hafezkhan.github.io/homesense-energy/)

## Overview

HomeSense checks readings from five household devices (LED light, television, refrigerator, washing machine and air conditioner) and decides whether each reading is **Normal**, **High** or **Critical**, based on that device's normal range.

## What it does

- Classifies each reading and flags the ones that need attention
- Works out the cost of each reading from a rate per kWh (AED)
- Gives a recommendation for each device depending on its status
- Produces a summary report with totals, a count for each status, estimated cost and the device using the most energy
- Rejects bad input, such as unknown devices and negative readings

## How a status is decided

| Status | Rule |
|---|---|
| ✅ Normal | 0 up to the device's maximum (zero counts — the device may be off) |
| ⚠️ High | Above the maximum, up to double it |
| 🔴 Critical | More than double the maximum |
| ❌ Invalid | A negative reading, or a device HomeSense doesn't know |

## Testing

- **Boundary tests** built into the program check the edge cases (exactly at the normal limits, just above the range, far above it, zero, negative readings and unknown devices)
- A **pytest suite** of 9 tests covers every core function
- **GitHub Actions** runs the suite on every push — see the badge above

## Project structure

```
├── index.html               # interactive web demo (GitHub Pages)
├── python/
│   ├── homesense.py         # the monitor: classification, cost, report, boundary tests
│   └── test_homesense.py    # pytest suite (9 tests)
├── requirements.txt
└── .github/workflows/tests.yml
```

## Run it

```bash
git clone https://github.com/hafezkhan/homesense-energy.git
cd homesense-energy
pip install -r requirements.txt

cd python
python homesense.py          # prints the readings, summary report and boundary tests
python -m pytest -v          # run the test suite
```

Or explore [the live demo](https://hafezkhan.github.io/homesense-energy/): click each device, play a 24-hour day and watch the costs in AED.

## Skills demonstrated

Python · modular function design · input validation · string parsing · cost calculation and reporting · boundary testing · unit testing with pytest · CI with GitHub Actions · turning a command-line program into an interactive web demo

## Author

Built by **Mohammed Hafez Khan**.
