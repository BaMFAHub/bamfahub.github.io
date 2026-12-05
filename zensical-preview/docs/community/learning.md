# Learning materials

## BaMFA methodology

[Wang et al. (2024)](https://doi.org/10.1111/jiec.13550) describes Bayesian material flow analysis for systems with multiple levels of disaggregation.

## Suggested learning sequence

1. Read the methodology paper to understand the process hierarchy, priors, observations and mass balance conditions.
2. Choose a case study from [Getting Started](../start/index.md) and inspect its input tables and notebook before sampling.
3. Use the [individual prior examples](../software/individual-priors.md) to practise specifying uncertainty without a full sampling run.
4. Examine the posterior summaries and predictive checks in the case study notebook.

## Worked examples

| Resource | Description |
| --- | --- |
| [Construction aggregates notebook](https://github.com/BaMFAHub/BaMFA-Construction-Aggregates/blob/main/runaggregatemodel.ipynb) | Reconstruction of the England aggregate cycle |
| [Global wood cycle notebook](https://github.com/BaMFAHub/BaMFA-Wood-Cycle/blob/main/BaMFA/global/run-wood-model-global.ipynb) | Global wood cycle analysis |
| [Regional wood cycle notebook](https://github.com/BaMFAHub/BaMFA-Wood-Cycle/blob/main/BaMFA/regions/run-wood-model-regions.ipynb) | Regional wood cycle analysis |
| [Aluminium notebook](https://github.com/BaMFAHub/BaMFA-Aluminium/blob/main/aluminiummodel/runaluminiummodel.ipynb) | Aluminium cycle analysis |
| [Individual prior examples](https://github.com/BaMFAHub/BaMFA-Individual-Priors/tree/main/examples) | Prior variance and standard deviation inputs |

The [interactive wood cycle Sankey diagrams](https://alperenyayla.github.io/globalwoodcycle/) illustrate the results of the global and regional wood cycle study. The corresponding [published datasets](https://doi.org/10.5281/zenodo.10828213) are available separately.

## Supporting resources

[PyMC documentation](https://www.pymc.io/projects/docs/en/stable/) · [ArviZ documentation](https://python.arviz.org/) · [Jupyter documentation](https://docs.jupyter.org/en/latest/)

Use the software versions listed in [Installation](../start/installation.md) when applying these resources to the published implementations.
