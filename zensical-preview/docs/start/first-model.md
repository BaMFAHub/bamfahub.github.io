# First BaMFA model

A small material system illustrates the physical model, Bayesian inference, and posterior predictive checks of [Wang et al. (2024)](https://doi.org/10.1111/jiec.13550). All quantities are synthetic and expressed in tonnes over one year.

[Download the Jupyter notebook](../assets/tutorials/first-model.ipynb) · [Python requirements](../assets/tutorials/first-model-requirements.txt)

## Physical model

The four child processes are Source ($P_0$), Processing ($P_1$), Product ($P_2$), and Residue ($P_3$). Three flows connect these processes. The change in stock and mass balance condition are assigned to Processing. The other processes represent the boundaries of the modelled operation.

Conservation of mass at process $P_i$ is expressed in Equation (1) of this example, which corresponds to Equation (1) of Wang et al. (2024):

$$
S_i=s_i(t)-s_i(t-\Delta t)=\sum_j U_{j,i}-\sum_k U_{i,k}.
\tag{1}
$$

For Processing, Equation (1) gives $S_1=U_{0,1}-U_{1,2}-U_{1,3}$ under exact mass conservation. The model represents the mass balance condition as $S_1-U_{0,1}+U_{1,2}+U_{1,3}$ with a zero target and a noise standard deviation of 1 t.

## Bayesian model and data

Table 1 lists the prior parameters and the two observed flow quantities. The noise standard deviations are fixed in this example. Unobserved variables have no observation likelihood (N/A).

<p class="table-caption" id="table-1"><strong>Table 1.</strong> Prior parameters and observed data.</p>

| Variable | Prior $\mu$ (t) | Prior $\sigma$ (t) | Observation (t) | Noise $\tau$ (t) |
| --- | ---: | ---: | ---: | ---: |
| Change in stock, $S_1$ | 0 | 10 | Not observed | N/A |
| Source to Processing, $U_{0,1}$ | 100 | 30 | 100 | 5 |
| Processing to Product, $U_{1,2}$ | 70 | 25 | 75 | 5 |
| Processing to Residue, $U_{1,3}$ | 20 | 15 | Not observed | N/A |

With no ratio data, Equation (4) of Wang et al. (2024) reduces to Equation (2) below:

$$
\boldsymbol{Y}=X\boldsymbol{\theta}+\boldsymbol{\epsilon},\qquad
\boldsymbol{\theta}=
\begin{bmatrix}S_1 & U_{0,1} & U_{1,2} & U_{1,3}\end{bmatrix}^{\top}.
\tag{2}
$$

The design matrix $X$ and data vector $\boldsymbol{Y}$ in Equation (3) represent the two observed flows and the mass balance condition. The last row follows the sign convention of the aluminium implementation.

$$
X=\begin{bmatrix}
0&1&0&0\\
0&0&1&0\\
1&-1&1&1
\end{bmatrix},\qquad
\boldsymbol{Y}=\begin{bmatrix}100\\75\\0\end{bmatrix}.
\tag{3}
$$

The independent prior distributions in Equation (4) follow Equation (6) of Wang et al. (2024), with $L=\infty$ for this example.

$$
S_i\sim\mathcal{N}(\mu_i,\sigma_i^2),\qquad
U_{j,k}\sim\mathcal{TN}(\mu_{j,k},\sigma_{j,k}^2,0,L).
\tag{4}
$$

For the truncated normal distributions, $\mu$ and $\sigma$ describe the underlying normal distribution. The likelihood uses truncated normal distributions for observed flows (Equation (9) of Wang et al., 2024) and a normal distribution for the mass balance condition (Equation (11)). An additional change in stock observation uses the normal likelihood in Equation (8). The zero target represents the conservation of mass condition rather than a measured quantity.

## Marginal posterior distributions

Figure 1 shows the prior and marginal posterior distributions, with posterior means and 95% highest density intervals (HDIs). Red vertical lines identify the available observations. Table 2 summarises the corresponding posterior estimates. The plotted reference samples were obtained by direct sampling of this small model's posterior; the notebook implements the same model using PyMC and NUTS.

![Prior and marginal posterior distributions for four variables, including observed flow values and 95% HDIs.](../assets/tutorials/first-model-results.png)

<p class="figure-caption" id="figure-1"><strong>Figure 1.</strong> Prior and marginal posterior distributions of flows and changes in stock. Black bars show the 95% HDIs; red lines indicate observed flow quantities.</p>

<p class="table-caption" id="table-2"><strong>Table 2.</strong> Posterior means and 95% HDIs.</p>

| Variable | Posterior mean (t) | 95% HDI (t) |
| --- | ---: | ---: |
| Change in stock: Processing ($S_1$) | 1.28 | −15.18 to 17.76 |
| Source to Processing ($U_{0,1}$) | 99.68 | 90.16 to 108.84 |
| Processing to Product ($U_{1,2}$) | 75.10 | 65.92 to 84.46 |
| Processing to Residue ($U_{1,3}$) | 23.28 | 5.26 to 41.20 |

## Posterior predictive checks

Following Equation (18) of Wang et al. (2024), the Bayesian posterior predictive *p*-value for datum or mass balance condition $i$ is defined in Equation (5):

$$
\mathit{pval}_i=P\bigl(Y_i^{\mathrm{rep}}\geq Y_i\mid\boldsymbol{Y}\bigr).
\tag{5}
$$

Here $Y_i^{\mathrm{rep}}$ is a replicated value from the posterior predictive distribution and $Y_i$ is the observed value or zero target. The probability is estimated as the proportion of replicated values at least as large as $Y_i$.

Figure 2 presents the 95% posterior predictive HDIs and Bayesian *p*-values for the two observed flows and the mass balance condition. All three targets lie within their respective predictive HDIs, and none of the Bayesian *p*-values is extreme in this example.

![Posterior predictive HDIs, observed values or zero target, and Bayesian p-values.](../assets/tutorials/first-model-predictive.png)

<p class="figure-caption" id="figure-2"><strong>Figure 2.</strong> Posterior predictive checks. Red bars show the 95% posterior predictive HDIs; blue points denote the observations or zero target. The italic <i>p</i> denotes the Bayesian posterior predictive probability in Equation (5).</p>

**Note:** The Bayesian *p*-value defined in Equation (18) of Wang et al. (2024) is a posterior predictive probability, rather than a frequentist *p*-value. Values below 0.05 or above 0.95 suggest potential inconsistencies between the model and the data or mass balance conditions. These thresholds are diagnostic guidelines, not significance levels for a hypothesis test.

The posterior distribution of the mass balance condition itself has mean −0.01 t and a 95% HDI of −1.94 to 2.00 t, distinct from the posterior predictive interval in Figure 2 (see Supporting Information S5 of Wang et al., 2024).

An additional change in stock observation of 5 t with noise standard deviation 3 t reduces the marginal 95% HDI width of the residue flow from 35.95 to 26.25 t in this example.

## Notebook

The notebook uses PyMC and NUTS in a separate Python 3.11 environment. Follow the [installation instructions](installation.md#first-model) to download the files, prepare the environment and open the notebook in JupyterLab.

The notebook includes posterior summaries, trace plots, and posterior predictive checks. For the full child and parent process framework and ratio data, see [Wang et al. (2024)](https://doi.org/10.1111/jiec.13550), Sections 2.1 to 2.5 and Supporting Information S1, and the [published case studies](index.md#work-with-a-published-implementation). For the operational workflow, including input tables and diagnostics, see Sections 3.4 to 3.5 of the [BaMFA user guide](../user-guide.md).
