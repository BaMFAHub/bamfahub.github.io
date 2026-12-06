# Installation

BaMFA models use Python and Jupyter notebooks. Each implementation has its own dependencies; a separate environment avoids conflicts between PyMC and PyMC3.

## First model

Install Python 3.11 and download both files into the same local folder:

- [first-model.ipynb](../assets/tutorials/first-model.ipynb)
- [first-model-requirements.txt](../assets/tutorials/first-model-requirements.txt)

Open a terminal in that folder and create a virtual environment:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r first-model-requirements.txt
python -m jupyterlab
```

On Windows, use `py -3.11 -m venv .venv` and `.venv\Scripts\activate` in Command Prompt instead of the first two commands.

In JupyterLab, open `first-model.ipynb` and select the Python kernel from the environment. Run the cells in order. The [tutorial](first-model.md) explains the expected model outputs.

## Published implementations

The versions below describe the original research environments and the separate individual prior examples.

| Implementation | Python | Probabilistic programming library |
| --- | --- | --- |
| Aluminium | 3.10.4 recorded in original notebook | PyMC3 (version not specified) |
| Construction aggregates | 3.11.7 | PyMC 5.10.3 |
| Global wood cycle | 3.9.16 | PyMC3 3.11.2 |
| Individual priors: aluminium | 3.9 | PyMC3 3.11.5 |
| Individual priors: global wood | 3.11 | PyMC 5.6.1 |

Use the repository instructions for [aluminium](aluminium.md), [construction aggregates](aggregates.md), or [global wood](wood.md). The construction aggregate repository provides its original Conda environment file. The individual prior repository provides separate Conda environments for its two examples. The original aluminium and wood repositories do not provide a complete pinned environment file.

For the detailed environment setup in Anaconda Navigator, see Section 2 of the [BaMFA user guide](../user-guide.md).

## Check your environment

Before starting a published model, confirm that Jupyter uses the intended Python environment. In a notebook cell, run:

```python
import sys
print(sys.executable)
print(sys.version)
```

Use `import pymc as pm` or `import pymc3 as pm` according to the original notebook, then check `pm.__version__`. Check that the input files are available from the notebook's working directory. For installation problems, see the [Conda guide](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html) or [Community](../community/index.md).
