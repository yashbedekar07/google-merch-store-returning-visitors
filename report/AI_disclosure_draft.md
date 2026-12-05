# AI disclosure (draft — edit before including in the report)

**Tool used:** Claude (Anthropic), via Claude Code.

**What it was used for:**
- Extending `Capstone_Proposal_Notebook.ipynb` into `Capstone_Final_Notebook.ipynb`: writing the pandas/matplotlib/scikit-learn/statsmodels code for the new sections (A–I), keeping the existing notebook's style (colour constants, `save()` helper, decision log, figure-check pattern).
- Drafting the explanatory markdown text in those new sections (in the team's voice, written to match the existing notebook).
- Running the notebook end to end (`nbconvert`/`nbclient`) and fixing the errors that came up until it executed cleanly top to bottom.
- Organizing the project folder (moving the data files into a `capstone_data/` subfolder with an `outputs/` folder, matching the structure the rest of the notebook expects).

**What it was *not* used for:** choosing the team's focus, business goal, or north-star metric (set by the team before this session); deciding what the professor's feedback meant beyond what is written in the feedback PDF; any number in the notebook, which all come from the data pack via code, not from the AI tool.

**Main prompts (paraphrased):**
1. "Build on our existing proposal notebook and add every section the professor's feedback and our own plan call for: the never-bought-returner metric fix, the Session 11 check-in funnel (counted in people), time-to-purchase and weekday analysis, RFM/k-means segments and funnel-depth segments, channel mix and a budget/ROI model with one stated assumptions dictionary, a measurement plan with power-analysis sample sizes, a data-protection/ethics table, an extended decision log, and a final numbers table with an extended figure check."
2. "Use these definitions consistently: conversion = share of visits with a purchase; returning visit ≠ repeat buyer; never-bought returner for the metric = no purchase in any earlier visit; never-bought returner for the abandoner funnel = not in customers.csv."
3. "Stop and tell us if anything contradicts the proposal or the professor's numbers (4,848 purchase visits, 1.35% conversion, 63% on return visits, 93% of returners never bought) instead of hiding it."
4. "Don't mention Claude/Anthropic/AI anywhere in the notebook itself; write a separate AI disclosure draft file instead, and remove the old AI disclosure paragraph from the proposal's Section 8."

**Team responsibility:** every number in the notebook was produced by the notebook's own code, cross-checked against the original proposal's figure-check table and a new extended figure-check table in Section I. The team reviewed this draft and is responsible for every number submitted in the final report.

---
*Replace this draft with your own wording before submitting — the course requires this disclosure to be in your own voice, not copied verbatim.*
