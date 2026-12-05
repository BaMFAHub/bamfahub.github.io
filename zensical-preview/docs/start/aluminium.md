# Aluminium

The implementation estimates material flows in the aluminium cycle with multiple levels of disaggregation.

[Repository](https://github.com/BaMFAHub/BaMFA-Aluminium) · [Paper](https://doi.org/10.1111/jiec.13550)

## Environment and inputs

The original notebook records Python 3.10.4 and uses PyMC3. Clone or download the repository. Follow its README for the dependencies; the original repository does not specify a complete pinned PyMC3 environment. The [data directory](https://github.com/BaMFAHub/BaMFA-Aluminium/tree/main/aluminiummodel/data) contains the input TXT files.

## Run the model

Open [runaluminiummodel.ipynb](https://github.com/BaMFAHub/BaMFA-Aluminium/blob/main/aluminiummodel/runaluminiummodel.ipynb) with `aluminiummodel/` as the working directory. Use `useratiodata = 0` for Scenario A and `useratiodata = 1` for Scenario B.

Generate the posterior samples and required saved outputs before running the plotting cells that read them. The notebook includes cells that expect previously saved posterior predictive samples and traces. The pickle loading cell can be skipped if `posterior_pred` has just been generated in memory; otherwise generate and save the required file first. Create the required output folders before saving plots.

For the code structure and input formats, see Sections 3.1 to 3.4 of the [BaMFA user guide](../user-guide.md).
