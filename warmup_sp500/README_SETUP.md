# Environment setup for `warmup_sp500_comparative.ipynb` (Anaconda)

These instructions show how to set up a conda environment for the notebook on Windows using PowerShell. Run commands from the project directory:
`c:\\Users\\arias\\OneDrive\\Escritorio\\Proyectos personales`

1) Create the conda environment from the included `environment.yml`:

```powershell
# Create the environment (this reads environment.yml)
conda env create -f environment.yml

# Or create the environment and install later:
# conda create -n warmup-sp500-env python=3.10
```

2) Activate the environment:

```powershell
conda activate warmup-sp500-env
```

3) (Optional but recommended) Register a Jupyter kernel for this environment so you can select it from the notebook UI or VS Code:

```powershell
python -m ipykernel install --user --name warmup-sp500-env --display-name "Warmup SP500 Env"
```

4) Launch Jupyter Notebook or Lab and select the kernel `Warmup SP500 Env`:

```powershell
jupyter notebook
# or
jupyter lab
```

5) Verify imports in a small test cell inside the notebook:

```python
import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print('yfinance', getattr(yf, '__version__', 'n/a'))
print('pandas', pd.__version__)
print('numpy', np.__version__)
```

Notes and tips
- If you prefer `conda-forge` channel packages, the provided `environment.yml` already uses `conda-forge`.
- In VS Code: install the Python extension and pick the conda interpreter `warmup-sp500-env` from the interpreter selector.
- To add more packages later: `conda install -n warmup-sp500-env <package>` or `conda activate warmup-sp500-env` then `pip install <package>` if not available in conda.

If you want, I can also provide a short PowerShell script to automate creation + kernel registration.
