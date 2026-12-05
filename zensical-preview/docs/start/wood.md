# Global wood cycle

The implementation estimates global and regional wood cycles.

[Repository](https://github.com/BaMFAHub/BaMFA-Wood-Cycle) · [Paper](https://doi.org/10.1038/s41893-025-01605-w) · [Published input datasets](https://doi.org/10.5281/zenodo.10828213)

## Environment and inputs

The original implementation uses Python 3.9.16 and PyMC3 3.11.2. Consult the repository README for the dependencies.

Download the input datasets from Zenodo. Both notebooks read files named `data/input-<countrylabel>.xlsx`, relative to their working directory. Use the value of `countrylabel` in the notebook to identify the required workbook.

## Run the model

For the global analysis, open [run-wood-model-global.ipynb](https://github.com/BaMFAHub/BaMFA-Wood-Cycle/blob/main/BaMFA/global/run-wood-model-global.ipynb). For the regional analysis, open [run-wood-model-regions.ipynb](https://github.com/BaMFAHub/BaMFA-Wood-Cycle/blob/main/BaMFA/regions/run-wood-model-regions.ipynb).

Follow the notebook cells for preprocessing, prior construction, sampling and output preparation. The original implementation includes posterior predictive checks and Sankey export procedures.
