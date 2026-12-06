# Construction aggregates

The implementation estimates material flows in the construction aggregate cycle in England for 2019.

[Repository](https://github.com/BaMFAHub/BaMFA-Construction-Aggregates) · [Paper](https://doi.org/10.1016/j.resconrec.2025.108135)

## Environment

To clone the repository and create its original environment:

```bash
git clone https://github.com/BaMFAHub/BaMFA-Construction-Aggregates.git
cd BaMFA-Construction-Aggregates
conda env create -f BaMFA_Eng19_aggs.yml
conda activate pymc_env
```

The supplied environment contains dependencies specific to the original Windows system. Follow the repository README if the configuration requires adjustment for another operating system.

## Run the model

Open Jupyter in the activated environment and select [runaggregatemodel.ipynb](https://github.com/BaMFAHub/BaMFA-Construction-Aggregates/blob/main/runaggregatemodel.ipynb) in the environment. The repository contains the stock and flow input files and the model components. Run the notebook from the repository root so it can find the five TXT input files, including `Aggregate_Flow_Simple_V8.txt` and `Aggregate_Flow_Ratio.txt`. Check the input tables and output paths before sampling.

[PPPlots.ipynb](https://github.com/BaMFAHub/BaMFA-Construction-Aggregates/blob/main/PPPlots.ipynb) contains the posterior predictive plotting workflow. It reads the supplied `ppplots.csv` file. The main notebook also saves posterior samples as NetCDF files.

For model settings, sampling diagnostics, and posterior predictive plots, see Sections 3.3 and 3.5 of the [BaMFA user guide](../user-guide.md).
