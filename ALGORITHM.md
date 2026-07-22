# ClosureGap: Uncertainty-Gated Residual Featurization for JARVIS Bandgap Closure

        ## Core Algorithm

        formula $\rightarrow$ parsed composition $\rightarrow$ normalized descriptor vector $\rightarrow$ ridge-style regressor $\rightarrow$ uncertainty proxy $\rightarrow$ closure-priority ranking

        ## Procedure


\textbf{Algorithm 1: ClosureGap Training and Ranking
\begin{enumerate
  \item Parse each formula into element counts and fractions.
  \item Compute descriptor vector $x(F)=[1,\bar Z,\bar \chi,\bar r,H,\Delta\chi,k,N]$ containing mean atomic number, mean electronegativity, mean radius, composition entropy, electronegativity range, number of elements, and total stoichiometric count.
  \item Standardize each descriptor using the training centroid and scale.
  \item Train weights $w$ by stochastic ridge updates on bandgap targets.
  \item For a candidate formula, compute $\hat y=w^\top x$ and uncertainty $u$ as standardized distance from the training centroid.
  \item Rank candidates by the closure priority $\pi$.
\end{enumerate


        ## Scoring

        See `paper/main.tex` for the exact mathematical scoring rule and invariant.

        ## Evidence Boundary

        The included tests are local smoke tests. They prove only that the source artifact runs on toy fixtures after extraction. Official benchmark performance requires official data and official scoring.
