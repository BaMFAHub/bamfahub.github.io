# Getting started

New to BaMFA? Start with a small example before working with the published research models. If you already have a material system in mind, choose a case study with a suitable data structure.

## Run your first model

The [First BaMFA model](first-model.md) starts with two synthetic flow observations of 100 t and 75 t. It estimates the unobserved residue flow and change in stock alongside the observed flows. Compare marginal posterior distributions with the priors, examine posterior predictive checks, and see how an additional observation affects the 95% HDI of the residue flow. No external dataset is required.

Download the notebook and its requirements from the tutorial, set up a Python 3.11 environment, and open it in JupyterLab. The tutorial explains the model and shows the reference results, so you can also read it without installing Python.

**[Open the tutorial](first-model.md)** · [Installation instructions](installation.md#first-model)

## Work with a published implementation

Each repository contains the original code and instructions for its own software environment. The associated run guide explains where the input data belong and which notebook to open.

| Material system | Repository | Run guide |
| --- | --- | --- |
| Aluminium: multiple levels of disaggregation | [Source code](https://github.com/BaMFAHub/BaMFA-Aluminium) | [Aluminium](aluminium.md) |
| Construction aggregates: England, 2019 | [Source code](https://github.com/BaMFAHub/BaMFA-Construction-Aggregates) | [Construction aggregates](aggregates.md) |
| Global and regional wood cycles | [Source code](https://github.com/BaMFAHub/BaMFA-Wood-Cycle) | [Global wood cycle](wood.md) |

The published notebooks use different PyMC and PyMC3 environments. Keep them separate. Full sampling can take considerably longer than the introductory example; the original repositories report approximately 40 minutes for the construction aggregate model and 75 minutes for a regional wood cycle analysis, on their respective systems.

## Adapt a model to your material system

The [BaMFA user guide](../user-guide.md) provides a practical workflow for applying BaMFA to a new material system. Section 4 covers system definition, data preparation, model configuration, execution, and diagnostics. Sections 3.1 to 3.6 explain the codebase and input requirements in detail.

For questions about new applications, join [GitHub Discussions](https://github.com/orgs/BaMFAHub/discussions).
