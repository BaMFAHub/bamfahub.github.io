# Learning materials

## Learn the method

**[BaMFA user guide](../user-guide.md)**

The practical reference for running and adapting the codebase. Section 2 covers the Python environment, Section 3 explains the code and data inputs, and Section 4 guides users through a new application. The guide is in preparation.

**[First BaMFA model](../start/first-model.md)**

A worked example of prior distributions, observed data, mass balance conditions, and posterior predictive checks. The downloadable notebook accompanies the explanation.

**[Wang et al. (2024)](https://doi.org/10.1111/jiec.13550)**

The methodological foundation for BaMFA. Sections 2.1 to 2.5 explain the physical and Bayesian models; Supporting Information S1 illustrates child and parent processes, S2 to S3 cover sampling diagnostics and posterior dependence, and S4 to S5 describe prior parameters and posterior mass balance in the aluminium case.

**[Individual prior uncertainty](../software/individual-priors.md)**

Examples of specifying individual prior variance or standard deviation parameters in existing input tables.

## Published case studies

Explore the complete repositories for the code, input data instructions, and notebooks associated with each study.

<div class="resource-grid">
  <article class="resource-panel">
    <h3>Aluminium</h3>
    <p>Multiple levels of disaggregation in the aluminium cycle.</p>
    <p class="resource-meta"><a href="https://github.com/BaMFAHub/BaMFA-Aluminium">Repository</a> · <a href="https://doi.org/10.1111/jiec.13550">Wang et al. (2024)</a></p>
  </article>
  <article class="resource-panel">
    <h3>Construction aggregates</h3>
    <p>The construction aggregate cycle in England, 2019.</p>
    <p class="resource-meta"><a href="https://github.com/BaMFAHub/BaMFA-Construction-Aggregates">Repository</a> · <a href="https://doi.org/10.1016/j.resconrec.2025.108135">Mason et al. (2025)</a></p>
  </article>
  <article class="resource-panel">
    <h3>Global wood cycle</h3>
    <p>Global and regional material flow analyses of wood.</p>
    <p class="resource-meta"><a href="https://github.com/BaMFAHub/BaMFA-Wood-Cycle">Repository</a> · <a href="https://doi.org/10.1038/s41893-025-01605-w">Yayla et al. (2025)</a></p>
  </article>
</div>

The wood cycle study also provides [interactive Sankey diagrams](https://alperenyayla.github.io/globalwoodcycle/) and [input and output datasets](https://doi.org/10.5281/zenodo.10828213). For help running any of the models, see [Getting Started](../start/index.md).

## Software resources

| Resource | Topics |
| --- | --- |
| [Python tutorial](https://docs.python.org/3/tutorial/) | Python syntax and data structures |
| [Jupyter documentation](https://docs.jupyter.org/en/latest/) | Notebooks and kernels |
| [PyMC examples](https://www.pymc.io/projects/examples/en/latest/) | Bayesian models and inference |
| [ArviZ documentation](https://python.arviz.org/) | Posterior summaries and diagnostics |

The published implementations require the software versions described in [Installation](../start/installation.md). Current PyMC examples may use interfaces that differ from PyMC3.

## Share learning resources

Have a BaMFA example or teaching resource to share? Join [GitHub Discussions](https://github.com/orgs/BaMFAHub/discussions) or see [Contributing](contributing.md).
