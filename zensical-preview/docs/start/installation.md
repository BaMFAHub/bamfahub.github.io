# Installation

The published implementations use Python, Jupyter notebooks and either PyMC or PyMC3. Install dependencies in a separate environment for each implementation.

| Implementation | Python | Probabilistic programming library |
| --- | --- | --- |
| Construction aggregates | 3.11.7 | PyMC 5.10.3 |
| Global wood cycle | 3.9.16 | PyMC3 3.11.2 |
| Aluminium | 3.10.4 recorded in original notebook | PyMC3 (version not specified) |
| Individual priors: aluminium | 3.9 | PyMC3 3.11.5 |
| Individual priors: global wood | 3.11 | PyMC 5.6.1 |

The construction aggregate repository provides the original Conda environment. The individual prior repository provides separate Conda environments for its two examples. Follow the relevant repository README for details.

For wood and aluminium, use the environment and dependencies specified by the original implementation. Do not assume that the latest PyMC release is compatible with a PyMC3 notebook.

## General resources

[Conda environments](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html) · [Jupyter documentation](https://docs.jupyter.org/en/latest/) · [Python documentation](https://docs.python.org/3/)
