# Construction aggregates

The implementation estimates material flows in the construction aggregate cycle in England for 2019.

[Repository](https://github.com/BaMFAHub/BaMFA-Construction-Aggregates) · [Paper](https://doi.org/10.1016/j.resconrec.2025.108135)

## Environment

From the repository root:

```bash
conda env create -f BaMFA_Eng19_aggs.yml
conda activate pymc_env
```

The supplied environment contains dependencies specific to the original Windows system. Follow the repository README if the configuration requires adjustment for another operating system.

## Run the model

Open [runaggregatemodel.ipynb](https://github.com/BaMFAHub/BaMFA-Construction-Aggregates/blob/main/runaggregatemodel.ipynb) in the environment. The repository contains the stock and flow input files and the model components. Follow the notebook instructions and check the input and output paths before sampling.

[PPPlots.ipynb](https://github.com/BaMFAHub/BaMFA-Construction-Aggregates/blob/main/PPPlots.ipynb) contains the posterior predictive plotting workflow. It uses results from the model run.
