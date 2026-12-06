# Global wood cycle

The implementation estimates global and regional wood cycles.

[Repository](https://github.com/BaMFAHub/BaMFA-Wood-Cycle) · [Paper](https://doi.org/10.1038/s41893-025-01605-w) · [Published input datasets](https://doi.org/10.5281/zenodo.10828213)

## Environment and inputs

The original implementation uses Python 3.9.16 and PyMC3 3.11.2. Consult the repository README for the dependencies.

Clone or download the repository and obtain the input datasets from Zenodo. The global notebook expects `BaMFA/global/data/input-global.xlsx`. The regional notebook expects `BaMFA/regions/data/input-<countrylabel>.xlsx`, where `countrylabel` is the lower-case value of `code` in `information_inputs`. Create the `data/` folder if necessary, and place the corresponding workbooks there. The published datasets are sufficient for running the corresponding model inputs; the optional workbook for preparing new inputs is a separate resource.

## Run the model

For the global analysis, open [run-wood-model-global.ipynb](https://github.com/BaMFAHub/BaMFA-Wood-Cycle/blob/main/BaMFA/global/run-wood-model-global.ipynb). For the regional analysis, open [run-wood-model-regions.ipynb](https://github.com/BaMFAHub/BaMFA-Wood-Cycle/blob/main/BaMFA/regions/run-wood-model-regions.ipynb).

Follow the notebook cells for preprocessing, prior construction, sampling, and output preparation. The original implementation includes posterior predictive checks and Sankey export procedures.

The [BaMFA user guide](../user-guide.md) uses the global wood cycle as its principal worked example. Section 3.4 describes the Excel input structure, including the optional macro workflow in Section 3.4.7. Sections 3.5 to 3.6 cover model execution, diagnostics, and outputs.
