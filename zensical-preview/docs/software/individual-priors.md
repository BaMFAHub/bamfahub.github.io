# Individual prior uncertainty

The optional extension allows users to specify individual prior variances (`priorvar`) or standard deviations (`prior_sd`) for material flows and changes in stock. The original prior rules apply when no individual uncertainty is supplied. For truncated normal flow priors, these inputs specify the variance or standard deviation parameter of the underlying normal distribution.

[Repository and instructions](https://github.com/BaMFAHub/BaMFA-Individual-Priors)

## First example

Download or clone the repository. From its root, in a separate Python environment, install the dependencies and construct the example priors:

```bash
python -m pip install -r requirements.txt
python run_example.py aluminium
python run_example.py global-wood
```

These commands construct and display prior parameters without sampling. The example input files and notebooks are available in [examples/aluminium](https://github.com/BaMFAHub/BaMFA-Individual-Priors/tree/main/examples/aluminium) and [examples/global-wood](https://github.com/BaMFAHub/BaMFA-Individual-Priors/tree/main/examples/global-wood).

The repository README also describes an optional short sampling test in the corresponding Conda environment. Individual ratio uncertainty in the wood example requires a separate model call; see the repository code and example documentation.

Section 3.4.6 of the [BaMFA user guide](../user-guide.md) explains the optional input fields and their use in the aluminium and global wood examples.
