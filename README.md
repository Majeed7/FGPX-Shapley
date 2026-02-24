# Exact Shapley Attributions in Quadratic-time for FANOVA Gaussian Processes

This repository contains code accompanying the AAAI 2026 paper "Exact Shapley Attributions in Quadratic-time for FANOVA Gaussian Processes" (arXiv: https://arxiv.org/abs/2508.14499).

Contents
- `demo.py`, `demo.ipynb`, `demo_energy.ipynb`: small example scripts/notebooks that run a demo using the code in this repo.
- `SHOGP.py`: main implementation used for experiments and as an example entry point for the methods in the paper.
- `oak/`: local package used by `SHOGP.py` (kept in the repository as a dependency).

What I kept at the repository root
- The demo scripts and `SHOGP.py` (these are the recommended entry points to reproduce basic examples).

Quick setup
1. Create and activate a Python virtual environment (recommended):
```bash
python3 -m venv .venv
source .venv/bin/activate
```
2. Install the minimal dependencies:
```bash
pip install -r requirements.txt
```

Notes
- The full development environment used for experiments contained many additional packages and local paths; `requirements.txt` here lists a minimal set to run the demos. If you need the original, full environment, consult the original development machine or contact the authors.
- Large folders such as `backup/`, `bashfiles/`, `lib/`, `trained_models/`, and local virtual environments are excluded from the repository via `.gitignore` to keep the public repo small and focused.

Running the demo
1. Activate your virtual environment.
2. Run the demo script: `python demo.py` (or open and run the notebooks).

License and citations
Please cite the AAAI 2026 paper if you use the code in research:

M. Mohammadi et al., "Exact Shapley Attributions in Quadratic-time for FANOVA Gaussian Processes", AAAI 2026. https://arxiv.org/abs/2508.14499
